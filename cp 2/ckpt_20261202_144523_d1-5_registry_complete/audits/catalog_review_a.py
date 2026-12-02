#!/usr/bin/env python3
import json
REG='/home/z/my-project/download/500idea_program/registry/500_IDEA_REGISTRY.jsonl'
entries=[json.loads(l) for l in open(REG)]
out=open('/home/z/my-project/download/500idea_program/audits/compact_catalog.txt','w')
bycat={}
for e in entries: bycat.setdefault(e['primary_category'],[]).append(e)
for c in sorted(bycat):
    out.write(f"\n########## CATEGORY {c} ({len(bycat[c])}) ##########\n")
    for e in sorted(bycat[c], key=lambda x:x['id']):
        tags=','.join(e['secondary_tags'][:4])
        out.write(f"{e['id']} {e['prov_id']:12s} {e['idea_type']} | {e['name'][:46]:46s} | {tags[:44]:44s} | {e['core_insight'][:150]}\n")
out.close()
print("catalog written")
