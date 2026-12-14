import unittest
from src.core import PatientFeatures,baseline_score,brier_score
class Tests(unittest.TestCase):
    def test_brier(self): self.assertAlmostEqual(brier_score([0,1],[.1,.9]),.01)
    def test_validation(self):
        with self.assertRaises(ValueError): baseline_score(PatientFeatures(2,25,110))
    def test_probability(self): self.assertTrue(0 <= baseline_score(PatientFeatures(40,25,110)) <= 1)
if __name__=="__main__": unittest.main()
