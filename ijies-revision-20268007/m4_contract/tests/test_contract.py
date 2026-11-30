from pathlib import Path
import sys,json,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from m4_contract import qualify
ROOT=Path(__file__).resolve().parents[1]
def decode(v):return {k:(float(x['nonfinite']) if isinstance(x,dict) and 'nonfinite' in x else x) for k,x in v.items()}
class ContractTests(unittest.TestCase):
 def test_explicit_cases(self):
  for c in json.loads((ROOT/'cases.json').read_text()):
   with self.subTest(case=c['id']):
    r=qualify(**decode(c['input']))
    for k,v in c['expected'].items():self.assertEqual(r[k],v)
    if r['downstream_skipped']:
     self.assertTrue(all(v is None for v in r['predicates'].values()))
     self.assertTrue(all(v=='not_evaluated' for v in r['comparisons'].values()))
    elif c['input']['explanation'] is None:
     self.assertIsNone(r['explanation_value']);self.assertFalse(r['predicates']['X'])
     self.assertEqual(r['comparisons']['explanation'],'not_evaluated')
 def test_invalid_configuration_is_not_an_alert_decision(self):
  c=json.loads((ROOT/'cases.json').read_text())[7]['input']
  for bad in [None,True,-1,2,float('nan'),float('inf')]:
   with self.subTest(value=str(bad)):
    with self.assertRaises(ValueError):qualify(**(c|{'tau_x':bad}))
if __name__=='__main__':unittest.main()
