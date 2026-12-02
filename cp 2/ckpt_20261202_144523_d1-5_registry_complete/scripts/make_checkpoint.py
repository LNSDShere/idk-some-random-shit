#!/usr/bin/env python3
"""Checkpoint tool for the 500-Idea Program (directive section 11).

Creates a unique checkpoint directory + ZIP with SHA-256 manifest,
performs a full integrity test (fresh extraction + per-entry verification),
and writes a machine + human readable report next to the ZIP.
Previous checkpoints are never modified.
"""
import argparse, hashlib, json, os, shutil, subprocess, time, zipfile
from pathlib import Path


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def collect_files(src: Path, ckpt_dir: Path):
    """Copy program tree (excluding checkpoints/, .git/, *.zip) into ckpt_dir; return rel paths."""
    out = []
    for root, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if d not in ("checkpoints", ".git", "__pycache__")]
        for fn in files:
            if fn.endswith(".zip"):
                continue
            s = Path(root) / fn
            rel = s.relative_to(src)
            d = ckpt_dir / rel
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(s, d)
            out.append(str(rel))
    return sorted(out)


def git_head(src: Path):
    try:
        return subprocess.run(["git", "-C", str(src), "rev-parse", "HEAD"],
                              capture_output=True, text=True, timeout=10).stdout.strip() or None
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", required=True)
    ap.add_argument("--src", default="/home/z/my-project/download/500idea_program")
    ap.add_argument("--scripts", default="/home/z/my-project/scripts")
    args = ap.parse_args()

    src = Path(args.src).resolve()
    ts = time.strftime("%Y%m%d_%H%M%S")
    name = f"ckpt_{ts}_{args.label}"
    ckpt_dir = src / "checkpoints" / name
    ckpt_dir.mkdir(parents=True, exist_ok=True)

    # 1-2. unique directory + preserved extracted copy
    rel_files = collect_files(src, ckpt_dir)
    scripts_dir = Path(args.scripts)
    if scripts_dir.is_dir():
        for f in sorted(scripts_dir.glob("*.py")):
            d = ckpt_dir / "scripts" / f.name
            d.parent.mkdir(exist_ok=True)
            shutil.copy2(f, d)
            rel_files.append(f"scripts/{f.name}")
    rel_files = sorted(set(rel_files))

    # 3. SHA-256 manifest (pure checksum lines, sha256sum -c compatible)
    manifest_path = ckpt_dir / "MANIFEST.sha256"
    lines = []
    for rel in rel_files:
        lines.append(f"{sha256_file(ckpt_dir / rel)}  {rel}")
    manifest_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    # 4. manifest metadata + documented self-exclusion
    total_bytes = sum((ckpt_dir / r).stat().st_size for r in rel_files)
    meta = {
        "checkpoint_name": name,
        "label": args.label,
        "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "created_ist": time.strftime("%Y-%m-%d %H:%M:%S IST", time.gmtime()),
        "file_count": len(rel_files),
        "total_bytes": total_bytes,
        "manifest_count": len(rel_files),
        "manifest_self_exclusion": [
            "MANIFEST.sha256 (a manifest cannot hash itself)",
            "MANIFEST_META.json (metadata written after manifest)",
            "*.zip (the checkpoint archive itself)",
            ".git/ (git internals; HEAD recorded separately)",
            "CHECKPOINT_REPORT files (written outside the ZIP to avoid self-reference)",
        ],
        "git_head": git_head(src),
        "push_status": "LOCAL ONLY — NOT PUSHED",
    }
    (ckpt_dir / "MANIFEST_META.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")

    # 5. ZIP
    zip_path = src / "checkpoints" / f"{name}.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(ckpt_dir):
            dirs[:] = [d for d in dirs if d != "__pycache__"]
            for fn in sorted(files):
                full = Path(root) / fn
                zf.write(full, Path(name) / full.relative_to(ckpt_dir))

    # 6-8. integrity test: fresh extraction + verify every manifest entry
    verify_dir = Path(f"/tmp/ckpt_verify_{ts}")
    verify_dir.mkdir(parents=True)
    with zipfile.ZipFile(zip_path) as zf:
        bad = zf.testzip()
        if bad:
            raise SystemExit(f"CORRUPT ZIP ENTRY: {bad}")
        zf.extractall(verify_dir)
    extracted = verify_dir / name
    rc = subprocess.run(["sha256sum", "-c", "MANIFEST.sha256"], cwd=extracted,
                        capture_output=True, text=True, timeout=120)
    ok_lines = sum(1 for ln in rc.stdout.splitlines() if ln.endswith(": OK"))
    verification = "PASS" if (rc.returncode == 0 and ok_lines == len(rel_files)) else "FAIL"

    zip_sha = sha256_file(zip_path)
    zip_size = zip_path.stat().st_size

    # 9-10. report (outside the ZIP) + print
    report = {
        "checkpoint_name": name,
        "zip_filename": zip_path.name,
        "zip_size_bytes": zip_size,
        "zip_sha256": zip_sha,
        "file_count": len(rel_files),
        "total_bytes": total_bytes,
        "manifest_count": len(rel_files),
        "verification": verification,
        "verified_ok_lines": ok_lines,
        "integrity_test_location": str(extracted),
        "exclusions": meta["manifest_self_exclusion"],
        "repository_head": meta["git_head"],
        "repository_head_note": "local workspace git (500idea_program); GitHub repos untouched, see REPO_STATUS.md",
        "push_status": "LOCAL ONLY — NOT PUSHED",
    }
    (src / "checkpoints" / f"{name}_REPORT.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    md = "\n".join([
        f"# Checkpoint report — {name}",
        f"- Created (IST): {meta['created_ist']}",
        f"- ZIP filename: {report['zip_filename']}",
        f"- File count (manifest): {report['file_count']}",
        f"- Total bytes: {report['total_bytes']}",
        f"- ZIP size: {report['zip_size_bytes']} bytes",
        f"- ZIP SHA-256: {report['zip_sha256']}",
        f"- Manifest count: {report['manifest_count']}",
        f"- Integrity verification: {report['verification']} ({ok_lines}/{len(rel_files)} entries OK in fresh extraction)",
        f"- Exclusions: {', '.join(report['exclusions'])}",
        f"- Repository HEAD: {report['repository_head']} (local workspace git)",
        f"- Push status: {report['push_status']}",
        "",
    ])
    (src / "checkpoints" / f"{name}_REPORT.md").write_text(md, encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
