import json, sys, re, os
BASE = '/home/z/my-project/download/500idea_program/ckpt_20261202_213658_ist_wu3_full_audit_screening'
SLICE = BASE + '/data/slice_team_A.jsonl'
OUT = BASE + '/data/audit_team_A.jsonl'

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

def load_slice():
    idx = {}
    for l in open(SLICE):
        e = json.loads(l)
        idx[e['idea_id']] = e
    return idx

def build(chunk_file, slice_idx, append=True):
    recs = []
    ns = {}
    exec(open(chunk_file).read(), ns)
    for r in ns['RECORDS']:
        recs.append(r)
    errors = []
    for r in recs:
        iid = r['idea_id']
        if iid not in slice_idx:
            errors.append(f"{iid}: not in slice"); continue
        ci = norm(slice_idx[iid]['entry']['core_insight'])
        q = norm(r['mechanism_quote'])
        if q not in ci:
            errors.append(f"{iid}: quote NOT verbatim in core_insight: '{q[:60]}...'")
        nw = len(q.split())
        if not (10 <= nw <= 25):
            errors.append(f"{iid}: quote word count {nw} outside 10-25")
        for f in ('is_learning_mechanism','retention','generalization','math_coherence','prior_art_label','exclusion_verdict','decision'):
            if not isinstance(r.get(f), str) or not r.get(f):
                errors.append(f"{iid}: field {f} missing/not str")
        if not isinstance(r.get('gates'), dict) or len(r['gates']) != 8:
            errors.append(f"{iid}: gates malformed")
        if not isinstance(r.get('scores'), dict) or len(r['scores']) != 7:
            errors.append(f"{iid}: scores malformed")
        full = {
            'idea_id': r['idea_id'],
            'prov_id': slice_idx[iid]['prov_id'],
            'reviewer': 'TEAM-A',
            'mechanism_quote': r['mechanism_quote'],
            'is_learning_mechanism': r['is_learning_mechanism'],
            'learning_signal': r['learning_signal'],
            'what_changes': r['what_changes'],
            'retention': r['retention'],
            'generalization': r['generalization'],
            'math_coherence': r['math_coherence'],
            'math_issues': r['math_issues'],
            'hidden_ops': r['hidden_ops'],
            'prior_art_label': r['prior_art_label'],
            'prior_art_closest': r['prior_art_closest'],
            'exclusion_verdict': r['exclusion_verdict'],
            'exclusion_notes': r['exclusion_notes'],
            'cost_note': r['cost_note'],
            'gates': r['gates'],
            'scores': r['scores'],
            'decision': r['decision'],
            'decision_reason': r['decision_reason'],
        }
        r['_full'] = full
    if errors:
        print('ERRORS:')
        for e in errors: print(' -', e)
        sys.exit(1)
    mode = 'a' if append else 'w'
    with open(OUT, mode) as f:
        for r in recs:
            f.write(json.dumps(r['_full'], ensure_ascii=False) + '\n')
    print(f"WROTE {len(recs)} records from {os.path.basename(chunk_file)} (mode={mode})")

if __name__ == '__main__':
    slice_idx = load_slice()
    for cf in sys.argv[1:]:
        build(cf, slice_idx, append=True)
