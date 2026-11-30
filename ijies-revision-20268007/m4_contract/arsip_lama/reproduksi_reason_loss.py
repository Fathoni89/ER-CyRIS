import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'arsip_lama'))
from rules import m4
class OldContractGap(unittest.TestCase):
 def test_simultaneous_failures_retain_explanation_reason(self):
  r=m4(candidate=True,source_ok=False,critical_missing=False,margin=.8,explanation=None,completeness=None)
  self.assertEqual(r['status'],'abstain')
  self.assertEqual(set(r['reasons']),{'SOURCE_UNVERIFIED','COMPLETENESS_UNAVAILABLE','EXPLANATION_UNAVAILABLE'})
if __name__=='__main__':unittest.main()
