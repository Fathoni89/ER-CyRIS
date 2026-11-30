"""Supplied-evidence reference qualifier, not log provenance validation or model inference."""
import math
VERSION='m4-contract-20261130-1'
def _unit(v):
 return type(v) in (int,float) and math.isfinite(v) and 0<=v<=1

def qualify(*,p,theta,source_ok,critical_missing,completeness,explanation,tau_d=.5,tau_x=.7,tau_q=.95):
 for name,value in [('tau_d',tau_d),('tau_x',tau_x),('tau_q',tau_q)]:
  if not _unit(value):raise ValueError(name+' must be a finite number in [0,1]')
 result={'status':None,'priority':None,'reasons':[],'downstream_skipped':True,'candidate':None,'margin':None,'explanation_value':None,'completeness_value':None,'predicates':{'H':None,'D':None,'X':None,'Q':None},'comparisons':{'margin':'not_evaluated','explanation':'not_evaluated','completeness':'not_evaluated','source':'not_evaluated','critical_input':'not_evaluated'}}
 reasons=result['reasons']
 if p is None:reasons.append('DETECTOR_OUTPUT_UNAVAILABLE')
 elif not _unit(p):reasons.append('DETECTOR_OUTPUT_INVALID')
 if theta is None:reasons.append('DETECTOR_THRESHOLD_UNAVAILABLE')
 elif not _unit(theta) or theta==1:reasons.append('DETECTOR_THRESHOLD_INVALID')
 if reasons:
  result['status']='DETECTION_UNAVAILABLE';return result
 result['candidate']=p>=theta
 if not result['candidate']:
  result.update(status='no_alert',priority=1);reasons.append('BELOW_DETECTOR_THRESHOLD');return result
 result['downstream_skipped']=False
 source_valid=source_ok is True
 result['comparisons']['source']='pass' if source_valid else 'fail_or_unavailable'
 if not source_valid:reasons.append('SOURCE_UNVERIFIED')
 if critical_missing is True:
  reasons.append('CRITICAL_FIELD_MISSING');critical=True
 elif critical_missing is False:critical=False
 else:
  reasons.append('CRITICAL_INPUT_UNAVAILABLE');critical=True
 result['comparisons']['critical_input']='fail_or_unavailable' if critical else 'pass'
 qvalid=_unit(completeness)
 if completeness is None:reasons.append('COMPLETENESS_UNAVAILABLE')
 elif not qvalid:reasons.append('COMPLETENESS_INVALID')
 elif completeness<tau_q:reasons.append('COMPLETENESS_BELOW_THRESHOLD')
 if qvalid:
  result['completeness_value']=completeness
  result['comparisons']['completeness']='pass' if completeness>=tau_q else 'fail'
 d=max(0,min(1,(p-theta)/(1-theta)));D=d>=tau_d
 result['margin']=d;result['comparisons']['margin']='pass' if D else 'fail'
 if not D:reasons.append('MARGIN_BELOW_THRESHOLD')
 xvalid=_unit(explanation)
 if explanation is None:reasons.append('EXPLANATION_UNAVAILABLE')
 elif not xvalid:reasons.append('EXPLANATION_INVALID')
 if xvalid:
  result['explanation_value']=explanation
  result['comparisons']['explanation']='pass' if explanation>=tau_x else 'fail'
  if explanation<tau_x:reasons.append('EXPLANATION_BELOW_THRESHOLD')
 H=not source_valid or critical or not qvalid
 X=xvalid and explanation>=tau_x
 Q=source_valid and qvalid and completeness>=tau_q
 result['predicates']={'H':H,'D':D,'X':X,'Q':Q}
 if H:result.update(status='abstain',priority=2)
 elif not D and not X:result.update(status='abstain',priority=3)
 elif D and X and Q:result.update(status='accept',priority=4)
 else:result.update(status='warn',priority=5)
 return result
