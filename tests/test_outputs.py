import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")

REQUIRED_KEYS = {"total_requests", "unique_ips", "top_path"}
REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS)\s+(\S+)\s+HTTP/[^"\s]+"')


def non_empty_log_lines():
    return [line.strip() for line in LOG_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]


def load_report():
    assert REPORT_PATH.exists(), "/app/report.json does not exist"
    with REPORT_PATH.open(encoding="utf-8") as f:
        return json.load(f)


def expected_summary():
    lines = non_empty_log_lines()
    paths = Counter()
    ips = set()

    for line in lines:
        ips.add(line.split()[0])
        match = REQUEST_RE.search(line)
        if match:
            paths[match.group(1)] += 1

    return {
        "total_requests": len(lines),
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_success_criterion_1_report_is_json_object_with_exact_keys():
    """Success criterion 1: /app/report.json is a valid JSON object with exactly total_requests, unique_ips, and top_path."""
    report = load_report()
    assert isinstance(report, dict), "/app/report.json must contain a JSON object"
    assert set(report) == REQUIRED_KEYS


def test_success_criterion_2_total_requests_counts_non_empty_lines():
    """Success criterion 2: total_requests equals the number of non-empty lines in /app/access.log."""
    report = load_report()
    assert report["total_requests"] == expected_summary()["total_requests"]


def test_success_criterion_3_unique_ips_counts_distinct_first_tokens():
    """Success criterion 3: unique_ips equals the number of distinct first whitespace-separated tokens."""
    report = load_report()
    assert report["unique_ips"] == expected_summary()["unique_ips"]


def test_success_criterion_4_top_path_counts_quoted_request_paths():
    """Success criterion 4: top_path equals the most frequently requested path extracted from quoted HTTP requests."""
    report = load_report()
    assert report["top_path"] == expected_summary()["top_path"]
