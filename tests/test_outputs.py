import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def test_report_exists():
    assert REPORT_PATH.exists(), "Expected /app/report.json to exist"


def test_report_is_valid_json():
    with REPORT_PATH.open() as file:
        report = json.load(file)

    assert isinstance(report, dict)


def test_report_has_exact_keys():
    with REPORT_PATH.open() as file:
        report = json.load(file)

    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_report_values():
    with REPORT_PATH.open() as file:
        report = json.load(file)

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"