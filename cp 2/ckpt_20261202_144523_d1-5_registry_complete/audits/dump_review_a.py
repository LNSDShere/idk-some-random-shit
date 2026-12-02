import json, sys
reg = [json.loads(l) for l in open('/home/z/my-project/download/500idea_program/registry/500_IDEA_REGISTRY.jsonl')]
sur = [json.loads(l) for l in open('/home/z/my-project/download/500idea_program/registry/SURPLUS_DISTINCT_IDEAS.jsonl')]
all_e = {e['prov_id']: e for e in reg+sur}
FIELDS = ['prov_id','id','name','idea_type','primary_category','core_insight','assumption_challenged',
          'knowledge_acquisition','adaptation','mathematical_sketch','potential_distinction','notes']
def dump(pids):
    for p in pids:
        e = all_e.get(p)
        if not e:
            print(f"!!! {p} NOT FOUND"); continue
        print("="*110)
        for f in FIELDS:
            v = e.get(f,'')
            print(f"{f.upper():22s}| {v}")
        print()
if __name__ == '__main__':
    dump(sys.argv[1:])
