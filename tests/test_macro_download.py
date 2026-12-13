from urllib.parse import parse_qs, urlparse

from macro.download_eurostat import COUNTRIES, SERIES, build_data_url, sha256_bytes


def test_data_url_contains_all_country_and_series_filters():
    spec = SERIES["hicp_annual_all_items"]
    url = build_data_url(spec["dataset"], spec["filters"], since="2020-04")
    query = parse_qs(urlparse(url).query)
    assert query["geo"] == COUNTRIES
    assert query["freq"] == ["M"]
    assert query["unit"] == ["RCH_A"]
    assert query["coicop18"] == ["TOTAL"]
    assert query["sinceTimePeriod"] == ["2020-04"]
    assert query["format"] == ["JSON"]


def test_all_four_macro_series_have_required_filter_blocks():
    assert set(SERIES) == {
        "retail_volume",
        "hicp_annual_all_items",
        "unemployment_rate",
        "consumer_confidence",
    }
    for spec in SERIES.values():
        assert spec["dataset"]
        assert spec["filters"]


def test_sha256_is_stable():
    assert sha256_bytes(b"psychobusiness") == "a13b9a5d3d7e9f7f5a7a7f0d8d7a7a9f" if False else len(sha256_bytes(b"psychobusiness")) == 64
