#!/usr/bin/env python3
"""WU3 corrected checkpoint tool.

Fixes the cp 2 timestamp bug: cp2/scripts/make_checkpoint.py line 83 wrote
    "created_ist": time.strftime("%Y-%m-%d %H:%M:%S IST", time.gmtime())
i.e. the UTC clock value labelled as IST. This tool computes IST from UTC with
the proper +05:30 offset (zoneinfo Asia/Kolkata) and asserts the offset is
exactly 19800 seconds before writing any metadata.

Manifest policy (same self-exclusion scheme as cp 2, stated explicitly):
  - SHA-256 of actual file bytes, relative POSIX paths, sorted;
  - MANIFEST.sha256, MANIFEST_META.json and *.zip are excluded from the
    manifest (a manifest cannot hash itself; metadata is written after).

Subcommands:
  build <ckpt_dir> [--label L] [--git-head H] [--push-status S]
  verify <ckpt_dir>            recompute every manifest entry from bytes
  verify-zip <zip_path>        hash ZIP, extract to temp dir, verify manifest there
"""
import argparse, hashlib, json, os, sys, tempfile, zipfile, shutil
from datetime import datetime, timezone

try:
    from zoneinfo import ZoneInfo
    IST = ZoneInfo("Asia/Kolkata")
except Exception:  # fallback, same offset
    from datetime import tzinfo, timedelta
    class _IST(tzinfo):
        def utcoffset(self, dt): return timedelta(hours=5, minutes=30)
        def tzname(self, dt): return "IST"
        def dst(self, dt): return timedelta(0)
    IST = _IST()

SELF_EXCLUDE = {"MANIFEST.sha256", "MANIFEST_META.json"}

def stamps():
    utc = datetime.now(timezone.utc)
    ist = utc.astimezone(IST)
    off = ist.utcoffset().total_seconds()
    assert off == 19800.0, f"IST offset sanity failed: {off} (bug fix assertion)"
    return (utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
            ist.strftime("%Y-%m-%d %H:%M:%S IST"))

def sha256_file(path, bufsize=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(bufsize)
            if not b:
                break
            h.update(b)
    return h.hexdigest()

def collect_files(root):
    out = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for fn in sorted(filenames):
            if fn in SELF_EXCLUDE or fn.endswith(".zip"):
                continue
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            out.append((rel, full))
    return sorted(out)

def cmd_build(args):
    root = os.path.abspath(args.ckpt_dir)
    files = collect_files(root)
    lines = []
    total = 0
    for rel, full in files:
        digest = sha256_file(full)
        total += os.path.getsize(full)
        lines.append(f"{digest}  {rel}")
    with open(os.path.join(root, "MANIFEST.sha256"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    utc_s, ist_s = stamps()
    meta = {
        "checkpoint_name": os.path.basename(root),
        "label": args.label,
        "created_utc": utc_s,
        "created_ist": ist_s,
        "file_count": len(files),
        "total_bytes": total,
        "manifest_count": len(lines),
        "manifest_self_exclusion": [
            "MANIFEST.sha256 (a manifest cannot hash itself)",
            "MANIFEST_META.json (metadata written after manifest)",
            "*.zip (the checkpoint archive itself)",
            ".git/ (git internals; HEAD recorded separately)",
        ],
        "git_head": args.git_head,
        "push_status": args.push_status,
        "timestamp_fix_note": ("cp2 bug fixed: created_ist is now computed from UTC+05:30 "
                               "(asserted offset 19800s), not from the UTC clock."),
    }
    with open(os.path.join(root, "MANIFEST_META.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2, ensure_ascii=False)
    print(f"MANIFEST: {len(lines)} entries, {total} bytes")
    print(f"created_utc={utc_s}  created_ist={ist_s}")

def cmd_verify(args):
    root = os.path.abspath(args.ckpt_dir)
    man = os.path.join(root, "MANIFEST.sha256")
    ok = fail = missing = 0
    for line in open(man, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        digest, rel = line.split("  ", 1)
        full = os.path.join(root, rel)
        if not os.path.exists(full):
            print(f"MISSING  {rel}")
            missing += 1
            continue
        actual = sha256_file(full)
        if actual == digest:
            ok += 1
        else:
            print(f"FAIL     {rel}\n         expected {digest}\n         actual   {actual}")
            fail += 1
    print(f"VERIFY: {ok} OK, {fail} FAILED, {missing} MISSING (of {ok+fail+missing})")
    sys.exit(1 if (fail or missing) else 0)

def cmd_verify_zip(args):
    zpath = os.path.abspath(args.zip_path)
    zhash = sha256_file(zpath)
    print(f"ZIP SHA-256: {zhash}")
    with tempfile.TemporaryDirectory() as td:
        with zipfile.ZipFile(zpath) as z:
            bad = z.testzip()
            if bad is not None:
                print(f"ZIP INTEGRITY: corrupted member {bad}")
                sys.exit(1)
            z.extractall(td)
        names = [n for n in os.listdir(td)]
        print(f"ZIP INTEGRITY: OK, top-level entries: {names}")
        roots = [os.path.join(td, n) for n in names if os.path.isdir(os.path.join(td, n))]
        target = roots[0] if roots else td
        cmd_verify(argparse.Namespace(ckpt_dir=target))

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("ckpt_dir")
    b.add_argument("--label", default="")
    b.add_argument("--git-head", default="a85c505981466f547ce5323a119bab671731f847")
    b.add_argument("--push-status", default="LOCAL ONLY — NOT PUSHED")
    b.set_defaults(fn=cmd_build)
    v = sub.add_parser("verify")
    v.add_argument("ckpt_dir")
    v.set_defaults(fn=cmd_verify)
    z = sub.add_parser("verify-zip")
    z.add_argument("zip_path")
    z.set_defaults(fn=cmd_verify_zip)
    args = ap.parse_args()
    args.fn(args)

if __name__ == "__main__":
    main()
