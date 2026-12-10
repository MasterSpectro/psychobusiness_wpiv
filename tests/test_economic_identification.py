import unittest
import numpy as np
import pandas as pd
from scripts.economic_identification_diagnostics import weighted_corr, within_support

class EconomicIdentificationDiagnosticTests(unittest.TestCase):
    def test_weighted_corr_perfect_positive(self):
        a=pd.Series([1.0,2.0,3.0])
        b=pd.Series([2.0,4.0,6.0])
        w=pd.Series([1.0,2.0,1.0])
        self.assertAlmostEqual(weighted_corr(a,b,w),1.0)

    def test_weighted_corr_constant_returns_none(self):
        self.assertIsNone(weighted_corr(pd.Series([1,1,1]),pd.Series([1,2,3]),pd.Series([1,1,1])))

    def test_within_support_reports_repeated_change(self):
        idx=pd.MultiIndex.from_tuples([("a",1),("a",2),("b",1),("b",2),("c",1)],names=["id","wave"])
        df=pd.DataFrame({"u_it":[.1,.2,.3,.3,.5]},index=idx)
        result=within_support(df,["u_it"])["u_it"]
        self.assertEqual(result["respondents"],3)
        self.assertEqual(result["respondents_with_2plus_observations"],2)
        self.assertEqual(result["respondents_with_within_person_change"],1)
        self.assertAlmostEqual(result["share_repeated_respondents_with_change"],.5)

if __name__=="__main__": unittest.main()
