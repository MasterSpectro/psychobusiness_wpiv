from urllib.parse import parse_qs, urlparse
import pytest

from macro.download_eurostat import (
    AGGREGATES, COUNTRIES, GEOGRAPHIES, SERIES, build_data_url, sha256_bytes, validate_jsonstat,
)


def test_data_url_contains_all_country_and_series_filters():
    spec = SERIES["hicp_annual_all_items"]
    url = build_data_url(spec["dataset"], spec["filters"], since="2020-04")
    query = parse_qs(urlparse(url).query)
    assert query["geo"] == GEOGRAPHIES
    assert query["freq"] == ["M"]
    assert query["unit"] == ["RCH_A"]
    assert query["coicop18"] == ["TOTAL"]
    assert query["sinceTimePeriod"] == ["2020-04"]
    assert query["format"] == ["JSON"]


def test_all_four_macro_series_have_required_filter_blocks():
    assert set(SERIES) == {"retail_volume", "hicp_annual_all_items",
                           "unemployment_rate", "consumer_confidence"}
    for spec in SERIES.values():
        assert spec["dataset"]
        assert spec["filters"]


def test_jsonstat_dimension_codes_are_checked():
    dims = {}
    for dimension, codes in {**SERIES["hicp_annual_all_items"]["filters"],
                             "geo": GEOGRAPHIES}.items():
        dims[dimension] = {"category": {"index": {code: i for i, code in enumerate(codes)}}}
    response = {"class": "dataset", "id": list(dims), "value": [1],
                "dimension": dims}
    validate_jsonstat(response, "test", SERIES["hicp_annual_all_items"]["filters"])


def test_jsonstat_rejects_unavailable_requested_code():
    response = {"class": "dataset", "id": ["freq"], "value": [1],
                "dimension": {"freq": {"category": {"index": {"A": 0}}}}}
    with pytest.raises(RuntimeError, match="absent"):
        validate_jsonstat(response, "test", {"freq": ["M"]})


def test_sha256_is_stable():
    digest = sha256_bytes(b"psychobusiness")
    assert digest == sha256_bytes(b"psychobusiness")
    assert len(digest) == 64


def test_eu27_aggregate_is_included_without_replacing_country_series():
    assert COUNTRIES == ["AT", "BE", "DE", "EL", "ES", "FI", "FR", "IE", "IT", "NL", "PT"]
    assert AGGREGATES == ["EU27_2020"]
    assert GEOGRAPHIES == COUNTRIES + AGGREGATES
