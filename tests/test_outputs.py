import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report() -> dict:
    with REPORT_PATH.open("r", encoding="utf-8") as report_file:
        return json.load(report_file)


def test_total_requests():
    """Success criterion 1: total_requests must equal 6."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 2: unique_ips must equal 3."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 3: top_path must equal /index.html."""
    report = load_report()
    assert report["top_path"] == "/index.html"