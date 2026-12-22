import sys,shutil,statistics as st,collections
from dataclasses import replace
from pathlib import Path
R=Path.cwd(); sys.path[:0]=[str(R/'analysis'),str(R/'analysis/lib'),str(R/'paper/npj-Digital-Medicine')]
from lib import dataset as D, selection as S
import emit_rq_numbers as Q
live=D.RECONCILED_DIR; old,_=D.load_reconciled()
tmp=Path(sys.argv[1])/'dry2'; shutil.rmtree(tmp,ignore_errors=True); shutil.copytree(live,tmp)
st_=sorted((R/'extraction/v2/reconciled_pending').glob('ST*.csv'))
for f in st_: assert not (live/f.name).exists(),f; shutil.copy(f,tmp)
D.RECONCILED_DIR=tmp; new,p=D.load_reconciled(); ns={f.stem for f in st_}
add=[r for r in new if r.study in ns]
print('staged',len(st_),'rows added',len(add),'problems',[x for x in p if 'not yet' not in x['problem']][:5])
print('arith',D.check_arithmetic(add)[:5],'scale',D.check_proportion_scale(add)[:5]); print('dup',[k for k,v in collections.Counter(r.cond_id for r in new).items() if v>1 and k[:5].upper() in ns][:5])
pub=lambda r: replace(r,pub_status='peer_reviewed')
def summ(rows):
    by=collections.defaultdict(list)
    for r in rows: by[r.study].append(r.delta_acc)
    m=[st.median(v) for v in by.values()]
    q=st.quantiles(m,n=4) if len(m)>1 else [m[0]]*3 if m else ''
    return (len(by),len(rows),round(st.median(m),2),'IQR',round(q[0],2),round(q[2],2),'studies>0',sum(x>0 for x in m)) if m else None
g={'main':S.primary_spec,'S8':S.primary_spec_ignoring_pubstatus,'S9':S.primary_spec_all_tiers,
 'RQ2 agents':lambda r:r.comparison_type=='B' and r.ablated_factor=='n_agents' and Q.secondary_gate(r),
 'RQ4':lambda r:r.comparison_type=='B' and Q.secondary_gate(r) and r.ablated_factor not in Q.MECH_FACTORS_EXCLUDED,
 'RQ2 agents +preprints':lambda r:r.comparison_type=='B' and r.ablated_factor=='n_agents' and Q.secondary_gate(pub(r)),
 'RQ2 rounds +preprints':lambda r:r.comparison_type=='B' and r.ablated_factor=='n_rounds' and Q.secondary_gate(pub(r)),
 'RQ4 +preprints':lambda r:r.comparison_type=='B' and Q.secondary_gate(pub(r)) and r.ablated_factor not in Q.MECH_FACTORS_EXCLUDED}
for k,fn in g.items(): print(f'{k:24}',summ([r for r in old if fn(r)]),'->',summ([r for r in new if fn(r)]))
pre=[r for r in new if g['S8'](r) and not r.peer_reviewed]; print('S8 preprints only',summ(pre)); print('S8 non-preprint',summ([r for r in new if g['S8'](r) and r.peer_reviewed]))
by=collections.defaultdict(list)
for r in pre: by[r.study].append(r.delta_acc)
print({s:(len(v),round(st.median(v),2)) for s,v in sorted(by.items())}); print('eligible but no S8 row:',sorted(ns-set(by)))
d=collections.defaultdict(lambda:collections.defaultdict(list))
for r in new:
    if r.study in ns and r.comparison_type=='B' and Q.secondary_gate(pub(r)): d[r.ablated_factor][r.study].append(r.delta_acc)
print({f:{s:(len(v),round(st.median(v),2)) for s,v in m.items()} for f,m in d.items()})
def without(s): return summ([r for r in new if g['S8'](r) and r.study not in s])
print('S8 w/o ST112 (hard items)',without({'ST112'}),'| w/o ST031,ST126',without({'ST031','ST126'}),'| w/o ST047',without({'ST047'}))
print(collections.Counter(r.raw['recon_source'] for r in add),collections.Counter(r.raw['recon_disagreement'] for r in add))
