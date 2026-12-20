"""Replay the entire C29 lower-bound computational case split.
Standard library only; numerical separation is not needed for checking.
Run from this directory: python verify_all_c29.py
"""
import json
from pathlib import Path
import cover29_unified_screen as screen
import cover29_anchor_independent as anchor
P=Path(__file__).resolve().parent
def key(B):return tuple(sorted(B))
def main():
    screen.main()
    a=json.loads((P/'receipts/c29_unified_screen.json').read_text())
    j=json.loads((P/'receipts/c29_unified_joint.json').read_text())
    assert a['population']==847 and a['determinant_excluded']==423
    assert a['counts']==dict(excluded_no_column=172,excluded_component_moments=246,not_excluded=6)
    cases={key(B) for B in a['remaining']};assert len(cases)==6
    done=set();cert=[]
    for r in j['rows']:
        if 'record' not in r:continue
        x=r['record'];B=key(x['cycles']);assert B in cases and B not in done
        cert.append(screen.v.farkas_min(B,x));done.add(B)
    assert len(done)==4
    z=anchor.verify()
    for r in z['profiles']:
        B=key(r['cycles']);assert B in cases and B not in done;done.add(B)
    assert cases==done
    result=dict(status='complete',profiles=847,determinant=423,no_columns=172,component_moments=246,exact_farkas=cert,anchored_profiles=z['profiles'],positive_controls=z['controls'],unresolved=0,scope='Computational lower-bound proof candidate; mathematical reductions and priority require external review')
    (P/'receipts/c29_unified_full.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result),flush=True)
if __name__=='__main__':main()
