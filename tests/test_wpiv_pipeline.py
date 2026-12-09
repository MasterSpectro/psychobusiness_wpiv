import math
import unittest
import numpy as np
import pandas as pd
from scripts.run_wpiv import (entropy, six_bins, weighted_quantile, loo_weighted_quantiles,\n                              quarterly_target_mask, quarterly_panel_diagnostics)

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


    def test_quarterly_job_finding_probability_only_for_unemployed(self):
        df=pd.DataFrame({"emp_status_q":[1,2,2,3],"q2302":[50,60,-999,20]})
        mask=quarterly_target_mask(df,"q2302")
        self.assertEqual(mask.tolist(),[False,True,False,False])

    def test_quarterly_job_loss_probability_only_for_employed(self):
        df=pd.DataFrame({"emp_status_q":[1,2,1,4],"q2352":[25,30,101,10]})
        mask=quarterly_target_mask(df,"q2352")
        self.assertEqual(mask.tolist(),[True,False,False,False])

    def test_quarterly_target_rejects_unknown_outcome(self):
        df=pd.DataFrame({"emp_status_q":[1],"q2302":[50],"q2352":[20]})
        with self.assertRaises(ValueError):
            quarterly_target_mask(df,"q2393")

    def test_quarterly_panel_diagnostics_identify_repeated_and_varying_respondents(self):
        df=pd.DataFrame({
            "a0010":["a","a","a","b","b","c"],
            "wave":[10,11,12,10,11,10],
            "q2302":[10,10,12,30,30,50],
            "u_it":[.1,.2,.2,.3,.3,.1],
            "d_loo":[1,1,2,1,1,2]
        })
        out=quarterly_panel_diagnostics(df,"q2302")
        self.assertEqual(out["respondents"],3)
        self.assertEqual(out["respondents_with_2plus_waves"],2)
        self.assertEqual(out["singleton_respondents"],1)
        self.assertEqual(out["respondents_with_within_outcome_variation"],1)
        self.assertEqual(out["respondents_with_within_U_variation"],1)
        self.assertEqual(out["respondents_with_within_D_variation"],1)

    def test_quarterly_panel_diagnostics_empty_sample(self):
        df=pd.DataFrame(columns=["a0010","wave","q2352","u_it","d_loo"])
        out=quarterly_panel_diagnostics(df,"q2352")
        self.assertEqual(out["respondents"],0)
        self.assertEqual(out["respondents_with_2plus_waves"],0)

    def test_loo_weighted_quantiles_exclude_each_observation(self):
        x=np.array([1.0,2.0,3.0])
        w=np.array([1.0,1.0,1.0])
        q=loo_weighted_quantiles(x,w,[0.25,0.75])
        self.assertTrue(np.allclose(q,[[2.0,3.0],[1.0,3.0],[1.0,2.0]]))
    def test_loo_weighted_quantiles_respect_weights(self):
        x=np.array([1.0,2.0,3.0])
        w=np.array([1.0,2.0,1.0])
        q=loo_weighted_quantiles(x,w,[0.5])
        self.assertTrue(np.allclose(q[:,0],[2.0,1.0,2.0]))
    def test_loo_weighted_quantiles_reject_invalid_weights(self):
        with self.assertRaises(ValueError):
            loo_weighted_quantiles([1,2],[1,0],[0.5])

if __name__=="__main__": unittest.main()
