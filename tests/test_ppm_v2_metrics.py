import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from wpiv.ppm_v2_metrics import score_mase, score_wis

class MASETests(unittest.TestCase):
    def test_origin_specific_training_scale(self):
        r=score_mase({"a":14,"b":16},{"A":{"a":13,"b":14},"B":{"a":12,"b":15}},
                     {"a":[10,12,11,13],"b":[10,12,11,13,15]})
        self.assertAlmostEqual(r["training_only_scale_by_origin"]["a"],4/3)
        self.assertAlmostEqual(r["training_only_scale_by_origin"]["b"],1.25)
        self.assertAlmostEqual(r["models"]["A"]["mase"],((1/(4/3))+(2/1.25))/2)
    def test_seasonal_lag(self):
        r=score_mase({"o":12},{"A":{"o":11},"B":{"o":10}},
                     {"o":[1,2,3,4,2,3]},seasonal_period=4)
        self.assertEqual(r["training_only_scale_by_origin"]["o"],1)
    def test_zero_scale_rejected(self):
        with self.assertRaisesRegex(ValueError,"zero_or_invalid_naive_scale"):
            score_mase({"o":2},{"A":{"o":2},"B":{"o":3}},{"o":[5,5,5]})
    def test_short_history_rejected(self):
        with self.assertRaisesRegex(ValueError,"insufficient_training_history"):
            score_mase({"o":2},{"A":{"o":2},"B":{"o":3}},{"o":[5]})
    def test_missing_training_history_not_silently_dropped(self):
        with self.assertRaisesRegex(ValueError,"missing_training_history_for_common_origin"):
            score_mase({"a":2,"b":3},{"A":{"a":2,"b":3},"B":{"a":1,"b":2}},
                       {"a":[1,2,3]})

class WISTests(unittest.TestCase):
    def setUp(self):
        self.y={"o1":10,"o2":20}
        self.f={
          "A":{"o1":{"median":10,"intervals":{"0.5":{"lower":8,"upper":12},"0.9":{"lower":5,"upper":15}}},
               "o2":{"median":19,"intervals":{"0.5":{"lower":17,"upper":21},"0.9":{"lower":14,"upper":24}}}},
          "B":{"o1":{"median":11,"intervals":{"0.5":{"lower":7,"upper":13},"0.9":{"lower":4,"upper":16}}},
               "o2":{"median":20,"intervals":{"0.5":{"lower":16,"upper":24},"0.9":{"lower":12,"upper":28}}}}}
    def test_wis_coverage_width(self):
        r=score_wis(self.y,self.f)
        self.assertEqual(r["nominal_interval_levels"],[0.5,0.9])
        self.assertEqual(r["models"]["A"]["interval_diagnostics"]["0.5"]["empirical_coverage"],1)
        self.assertLess(r["models"]["A"]["wis"],r["models"]["B"]["wis"])
    def test_pairwise_bootstrap(self):
        r=score_wis(self.y,self.f,block_length=1,n_bootstrap=200,seed=3)
        self.assertLess(r["pairwise_wis_differences"]["A__vs__B"]["mean_wis_difference"],0)
        self.assertIsNotNone(r["pairwise_wis_differences"]["A__vs__B"]["bootstrap_ci"])
    def test_missing_median_rejected(self):
        with self.assertRaisesRegex(ValueError,"forecast_requires_median"):
            score_wis(self.y,{"A":{"o1":1,"o2":2},"B":self.f["B"]})
    def test_non_nested_intervals_rejected(self):
        bad={k:dict(v) for k,v in self.f.items()}; bad["A"]=dict(bad["A"])
        bad["A"]["o1"]={"median":10,"intervals":{"0.5":{"lower":8,"upper":12},"0.9":{"lower":9,"upper":15}}}
        with self.assertRaisesRegex(ValueError,"not_nested"): score_wis(self.y,bad)
    def test_median_must_be_inside_each_central_interval(self):
        bad={k:dict(v) for k,v in self.f.items()}; bad["A"]=dict(bad["A"])
        bad["A"]["o1"]={"median":13,"intervals":{"0.5":{"lower":8,"upper":12},"0.9":{"lower":5,"upper":15}}}
        with self.assertRaisesRegex(ValueError,"median_outside_central_interval"): score_wis(self.y,bad)
    def test_levels_must_match_across_models(self):
        bad={k:dict(v) for k,v in self.f.items()}; bad["B"]=dict(bad["B"])
        bad["B"]["o2"]={"median":20,"intervals":{"0.8":{"lower":12,"upper":28}}}
        with self.assertRaisesRegex(ValueError,"levels_must_match"): score_wis(self.y,bad)

if __name__=="__main__": unittest.main()
