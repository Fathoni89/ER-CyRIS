"""Constructed regression fixtures using existing supplied-state reference router."""
import sys,json,hashlib
from pathlib import Path
root=Path(__file__).resolve().parent;sys.path.insert(0,str(root/'fixtures_31'))
import rules
cases=[
 {'id':'R1-POLICY-CONFLICT-01','fn':'handoff','input':{'m4_status':'accept','policy':'conflict','missing':[],'matches':None,'m4_reason':None},'expected':{'status':'ESCALATE_FOR_REVIEW','reasons':['RISK_POLICY_CONFLICT'],'actionable':False}},
 {'id':'R1-POLICY-CONFLICT-02','fn':'handoff','input':{'m4_status':'accept','policy':'conflict','missing':['MISSING_ASSET'],'matches':None,'m4_reason':None},'expected':{'status':'ESCALATE_FOR_REVIEW','reasons':['RISK_POLICY_CONFLICT','MISSING_ASSET'],'actionable':False}},
 {'id':'R1-DENIAL-UNKNOWN-EXISTING','fn':'authorize','input':{'actionable':True,'permission':'denied','approval':'unknown','prior_reason':None},'expected':{'status':'AUTHORIZATION_BLOCKED','reasons':['ROLE_OR_ACTION_NOT_PERMITTED','APPROVAL_UNAVAILABLE'],'actual_action':None}},
 {'id':'R1-ALLOWED-UNKNOWN-EXISTING','fn':'authorize','input':{'actionable':True,'permission':'allowed','approval':'unknown','prior_reason':None},'expected':{'status':'AUTHORIZATION_UNAVAILABLE','reasons':['APPROVAL_UNAVAILABLE'],'actual_action':None}}
]
for c in cases:
 c['actual']=getattr(rules,c['fn'])(**c['input']);c['match']=c['actual']==c['expected']
assert all(c['match'] for c in cases)
result={'rules_sha256':hashlib.sha256((root/'fixtures_31/rules.py').read_bytes()).hexdigest(),'n':len(cases),'matched':sum(c['match'] for c in cases),'cases':cases,'limitations':['Constructed expected outcomes and code based on same written specification, not independent validation.','Two authorization cases repeat existing T6-02 and T6-06; not additional unique cases.','Input policy conflict is supplied as a state; actual organization policy records are not parsed or verified.','No M5 risk calculation or action execution; no full M1-M6 claim.']}
(root/'hasil/fixtures_konflik_hasil.json').write_text(json.dumps(result,indent=2)+'\n')
print('4/4 match; 2 new conflict inputs, 2 existing authorization inputs rerun')
