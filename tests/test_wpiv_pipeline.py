import math
import unittest
import numpy as np
import pandas as pd
from scripts.run_wpiv import entropy, six_bins, weighted_quantile

class ProtocolTests(unittest.TestCase):
    def test_entropy_uniform_six_bins(self):
        self.assertAlmostEqual(float(entropy(np.array([[1/6]*6]))[0]),1.0)
    def test_entropy_degenerate(self):
        p=np.array([[1,0,0,0,0,0]],dtype=float)
        self.assertAlmostEqual(float(entropy(p)[0]),0.0)
    def test_c1152_six_bin_mapping(self):
        row={f"c1152_{i}":0.0 for i in range(1,11)}
        row.update({"c1152_1":10,"c1152_2":10,"c1152_3":10,
                    "c1152_4":10,"c1152_5":10,"c1152_6":10,
                    "c1152_7":10,"c1152_8":10,"c1152_9":10,"c1152_10":10})
        df=pd.DataFrame([row])
        q=six_bins(df,pd.Series([31]))
        self.assertTrue(np.allclose(q,[[.3,.1,.1,.1,.1,.3]]))
    def test_c1150_six_bin_mapping(self):
        row={f"c1150_{i}":10.0 for i in range(1,9)}
        row.update({"c1150_1":20.0,"c1150_2":20.0})
        df=pd.DataFrame([row])
        q=six_bins(df,pd.Series([30]))
        self.assertTrue(np.allclose(q,[[.2,.1,.1,.1,.1,.4]]))
    def test_weighted_quantile(self):
        self.assertAlmostEqual(weighted_quantile([0,10],[1,1],.5),5.0)

if __name__=="__main__": unittest.main()
