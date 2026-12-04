import json, sys, textwrap
SLICE = '/home/z/my-project/download/500idea_program/ckpt_20261202_213658_ist_wu3_full_audit_screening/data/slice_team_A.jsonl'
start = int(sys.argv[1]); end = int(sys.argv[2])  # 1-based inclusive indices into slice
lines = [json.loads(l) for l in open(SLICE)]
FIELDMAP = ['prov_id','name','idea_type','primary_category','secondary_tags','core_insight','assumption_challenged','knowledge_acquisition','representation','adaptation','retention','generalization','mathematical_sketch','training_process','inference_process','computational_hypothesis','memory_hypothesis','closest_prior_art','potential_distinction','failure_modes','cheapest_falsification_test','exclusion_flags','confidence','status','notes']
for i in range(start-1, min(end, len(lines))):
    e = lines[i]
    print('='*100)
    print(f"IDX {i+1} | {e['idea_id']} | source={e['source']} | domain={e['domain']} {e['domain_name']} | idea_type={e['idea_type']} | prior_flags={json.dumps(e['prior_flags'])}")
    ent = e['entry']
    for k in FIELDMAP:
        v = ent.get(k)
        if v in (None, '', [], {}): continue
        s = json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v
        if k in ('core_insight','mathematical_sketch','training_process','knowledge_acquisition','adaptation','generalization','retention','computational_hypothesis','memory_hypothesis','inference_process','potential_distinction','failure_modes','cheapest_falsification_test'):
            print(f"  [{k}]:")
            for para in s.split('\n'):
                print(textwrap.fill(para, 96, initial_indent='    ', subsequent_indent='    '))
        else:
            print(f"  [{k}]: {textwrap.fill(s, 96, subsequent_indent='       ')}")
