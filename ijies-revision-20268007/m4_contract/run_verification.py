from pathlib import Path
import json,hashlib,itertools,importlib.util,platform
from m4_contract import qualify,VERSION
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'hasil';OUT.mkdir(exist_ok=True)
def decode(d):return {k:float(v['nonfinite']) if isinstance(v,dict) and 'nonfinite' in v else v for k,v in d.items()}
explicit=json.loads((ROOT/'cases.json').read_text());rows=[]
for c in explicit:
 r=qualify(**decode(c['input']));checks={k:r[k]==v for k,v in c['expected'].items()}
 rows.append({'id':c['id'],'cohort':'explicit','basis':c['basis'],'input':c['input'],'expected':c['expected'],'actual':r,'checks':checks,'match':all(checks.values())})
# Independent table-oriented oracle uses fixed category memberships, not the implementation function.
grid=[]
for idx,(s,c,q,x,d) in enumerate(itertools.product([True,False],[False,True],['high','low','unavailable'],['high','low','unavailable'],['high','low']),1):
 H=not s or c or q=='unavailable';D=d=='high';X=x=='high';Q=s and q=='high'
 table=[(2,H,'abstain'),(3,not H and not D and not X,'abstain'),(4,not H and D and X and Q,'accept'),(5,True,'warn')]
 priority,_,status=next(t for t in table if t[1]);reasons=[]
 if not s:reasons.append('SOURCE_UNVERIFIED')
 if c:reasons.append('CRITICAL_FIELD_MISSING')
 if q=='unavailable':reasons.append('COMPLETENESS_UNAVAILABLE')
 elif q=='low':reasons.append('COMPLETENESS_BELOW_THRESHOLD')
 if not D:reasons.append('MARGIN_BELOW_THRESHOLD')
 if x=='unavailable':reasons.append('EXPLANATION_UNAVAILABLE')
 elif x=='low':reasons.append('EXPLANATION_BELOW_THRESHOLD')
 v=dict(p=.9 if D else .6,theta=.5,source_ok=s,critical_missing=c,completeness={'high':1.,'low':.94,'unavailable':None}[q],explanation={'high':.9,'low':.69,'unavailable':None}[x],tau_d=.5,tau_x=.7,tau_q=.95)
 e={'status':status,'priority':priority,'reasons':reasons,'downstream_skipped':False};a=qualify(**v)
 grid.append(dict(id=f'G{idx:02}',cohort='grid',basis='source2 × critical2 × q3 × x3 × margin2',input=v,expected=e,actual=a,checks={k:a[k]==e[k] for k in e},match=all(a[k]==e[k] for k in e)))
# Archived comparison is intentionally kept to the common valid-input grid.
spec=importlib.util.spec_from_file_location('archived_rules',ROOT/'arsip_lama/rules.py');old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
comparison=[]
for row in grid:
 v=row['input'];margin=(v['p']-v['theta'])/(1-v['theta'])
 before=old.m4(candidate=True,source_ok=v['source_ok'],critical_missing=v['critical_missing'],margin=margin,explanation=v['explanation'],completeness=v['completeness'],tau_d=v['tau_d'],tau_x=v['tau_x'],tau_q=v['tau_q'])
 comparison.append({'id':row['id'],'old':before,'new':row['actual'],'status_changed':before['status']!=row['actual']['status'],'reason_set_changed':set(before['reasons'])!=set(row['actual']['reasons'])})
allrows=rows+grid
fp=lambda v:json.dumps(v,sort_keys=True)
A={fp(x['input']) for x in rows};G={fp(x['input']) for x in grid}
summary={'version':VERSION,'python':platform.python_version(),'explicit':{'records':len(rows),'matching':sum(x['match'] for x in rows)},'grid':{'records':len(grid),'matching':sum(x['match'] for x in grid),'generation':'2 source × 2 critical × 3 completeness × 3 explanation × 2 margin = 72'},'overlap_between_cohorts':len(A&G),'combined_unique_inputs':len(A|G),'old_new_common_grid':{'status_changes':sum(x['status_changed'] for x in comparison),'reason_set_changes':sum(x['reason_set_changed'] for x in comparison)},'hashes':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['m4_contract.py','cases.json','run_verification.py','SPESIFIKASI_DAN_RENCANA.txt','arsip_lama/rules.py']},'limits':['supplied evidence only; no model, SHAP, source verification or risk calculation','expected results and implementation derive from same written specification','numeric invalidity and configuration rejection include declared implementation conventions','bounded grid is not all numeric combinations or all M1-M6 conditions','no independent event truth, decision benefit or statistical generalization']}
(OUT/'actual_cases.json').write_text(json.dumps(allrows,indent=2,allow_nan=False))
(OUT/'old_vs_new_grid.json').write_text(json.dumps(comparison,indent=2,allow_nan=False))
(OUT/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False))
print(json.dumps(summary,indent=2));assert all(x['match'] for x in allrows)
