import json
import re
from collections import Counter
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")
REQUEST_PATTERN = re.compile(
    r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (?P<path>\S+) '
)


def load_report() -> dict:
    """Load the generated report for the individual success-criterion tests."""
    return json.loads(REPORT_PATH.read_text(encoding="utf-8"))


def read_log_lines() -> list[str]:
    """Return all non-empty access-log records."""
    return [
        line.strip()
        for line in LOG_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def test_success_criterion_1_valid_json_report():
    """Success criterion 1: /app/report.json exists and is a valid JSON object."""
    assert REPORT_PATH.exists(), "/app/report.json was not created"

    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_success_criterion_2_exact_schema():
    """Success criterion 2: The report contains exactly the three required keys."""
    report = load_report()

    assert set(report) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }, "report.json must contain exactly the required keys"


def test_success_criterion_3_total_requests():
    """Success criterion 3: total_requests equals the number of non-empty log records."""
    report = load_report()
    expected_total = len(read_log_lines())

    assert type(report["total_requests"]) is int
    assert report["total_requests"] == expected_total


def test_success_criterion_4_unique_ips():
    """Success criterion 4: unique_ips equals the number of distinct client IPs."""
    report = load_report()
    expected_ips = {line.split()[0] for line in read_log_lines()}

    assert type(report["unique_ips"]) is int
    assert report["unique_ips"] == len(expected_ips)


def test_success_criterion_5_top_path():
    """Success criterion 5: top_path is the most frequently requested path."""
    report = load_report()
    path_counts: Counter[str] = Counter()

    for line in read_log_lines():
        match = REQUEST_PATTERN.search(line)
        if match:
            path_counts[match.group("path")] += 1

    assert path_counts, "access.log contains no parseable request paths"
    assert isinstance(report["top_path"], str)
    assert report["top_path"] == path_counts.most_common(1)[0][0]