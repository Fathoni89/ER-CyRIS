import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from m4_contract import qualify
BASE=dict(p=.9,theta=.5,source_ok=True,critical_missing=False,completeness=1.,explanation=.9)
class NumericBoundaryTests(unittest.TestCase):
 def test_boolean_score_is_invalid_not_a_probability(self):
  self.assertEqual(qualify(**(BASE|{'p':True}))['status'],'DETECTION_UNAVAILABLE')
 def test_nonfinite_explanation_does_not_become_a_numeric_zero(self):
  r=qualify(**(BASE|{'explanation':float('inf')}))
  self.assertEqual(r['status'],'warn');self.assertIsNone(r['explanation_value']);self.assertEqual(r['reasons'],['EXPLANATION_INVALID'])
 def test_boolean_completeness_is_invalid(self):
  r=qualify(**(BASE|{'completeness':True}))
  self.assertEqual(r['priority'],2);self.assertIn('COMPLETENESS_INVALID',r['reasons'])
 def test_zero_threshold_boundaries_are_inclusive(self):
  r=qualify(**(BASE|{'p':0.,'theta':0.,'explanation':0.,'completeness':0.,'tau_d':0.,'tau_x':0.,'tau_q':0.}))
  self.assertEqual(r['status'],'accept');self.assertEqual(r['margin'],0.)
 def test_valid_threshold_close_to_one(self):
  r=qualify(**(BASE|{'p':1.,'theta':.9999999999999999}))
  self.assertEqual(r['status'],'accept');self.assertEqual(r['margin'],1.)
