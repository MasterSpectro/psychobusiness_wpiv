import math
import unittest
import numpy as np
from scripts.run_wpiv import entropy_rows, entropy_one, wave_month

class PipelineScientificTests(unittest.TestCase):
    def test_uniform_entropy_is_one(self):
        self.assertAlmostEqual(entropy_one(np.repeat(0.1,10)),1.0)
    def test_degenerate_entropy_is_zero(self):
        p=np.zeros(10); p[0]=1.0
        self.assertAlmostEqual(entropy_one(p),0.0)
    def test_row_entropy(self):
        p=np.array([[0.5,0.5]+[0.0]*8])
        self.assertAlmostEqual(float(entropy_rows(p)[0]),math.log(2)/math.log(10))
    def test_wave_month_anchor(self):
        self.assertEqual(wave_month(31),"2022-07")
        self.assertEqual(wave_month(43),"2023-07")
    def test_jsd_nonnegative(self):
        p=np.zeros(10); q=np.zeros(10); p[0]=1.0; q[1]=1.0
        self.assertGreaterEqual(entropy_one((p+q)/2)-(entropy_one(p)+entropy_one(q))/2,0.0)

if __name__=="__main__":
    unittest.main()
