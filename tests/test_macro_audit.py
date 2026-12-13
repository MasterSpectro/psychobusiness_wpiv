import pandas as pd
import pytest
from macro.audit_ces_inputs import audit
from macro.features import OLD, NEW

def test_audit_builds_aggregate_only_country_wave_panel(tmp_path):
    rows = []
    old = {c: 0 for c in OLD}
    old.update({"c1150_1": 25, "c1150_2": 25, "c1150_3": 10,
                "c1150_4": 10, "c1150_5": 10, "c1150_6": 10,
                "c1150_7": 5, "c1150_8": 5})
    new = {c: 0 for c in NEW}
    new.update({"c1152_1": 20, "c1152_2": 10, "c1152_3": 10,
                "c1152_4": 10, "c1152_5": 10, "c1152_6": 10,
                "c1152_7": 10, "c1152_8": 5, "c1152_9": 5,
                "c1152_10": 10})
    rows.append({"a0020": "FR", "a0030": 30, "wgt": 1, "c1120": 2, **old, **new})
    rows.append({"a0020": "FR", "a0030": 31, "wgt": 3, "c1120": 4, **old, **new})
    pd.DataFrame(rows).to_csv(tmp_path / "ecb.CES_data_2022_monthly.en.csv", index=False)

    manifest, panel = audit(tmp_path, chunk_size=1)
    assert manifest.loc[0, "status"] == "audited"
    assert len(panel) == 2
    assert panel.loc[panel.wave == 30, "month"].iloc[0] == "2022-06"
    assert panel.loc[panel.wave == 31, "month"].iloc[0] == "2022-07"
    assert panel["U_entropy"].notna().all()
    assert panel["D_sd_C1120"].notna().all()

def test_wave_month_mapping_rejects_invalid_wave(tmp_path):
    from macro.audit_ces_inputs import wave_to_month
    with pytest.raises(ValueError):
        wave_to_month(3)


def test_audit_accepts_uppercase_ces_headers(tmp_path):
    from macro.audit_ces_inputs import audit
    rows = []
    old = {c.upper(): 0 for c in OLD}
    old.update({"C1150_1": 25, "C1150_2": 25, "C1150_3": 10,
                "C1150_4": 10, "C1150_5": 10, "C1150_6": 10,
                "C1150_7": 5, "C1150_8": 5})
    rows.append({"A0020": "FR", "A0030": 30, "WGT": 2, "C1120": 3, **old})
    pd.DataFrame(rows).to_csv(tmp_path / "ecb.CES_data_2022_monthly.en.csv", index=False)
    manifest, panel = audit(tmp_path, chunk_size=1)
    assert manifest.loc[0, "status"] == "audited"
    assert panel.loc[0, "country"] == "FR"
    assert panel.loc[0, "n_u"] == 1
