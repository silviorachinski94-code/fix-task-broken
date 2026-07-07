"""Verifier for the log-report task.

Recomputes the expected summary independently from the shipped access log and
checks the agent's /app/report.json against it by exact value. There is one
test per numbered success criterion in instruction.md and nothing else, so a
report that merely exists (or is empty, or carries the wrong numbers) fails."""

import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")

REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS) (\S+) ')


def expected():
    """Compute the correct report directly from /app/access.log."""
    paths, ips, total = Counter(), set(), 0
    for line in LOG.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = REQUEST_RE.search(line)
        if m:
            paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def load_report():
    """Parse /app/report.json and return it as a dict (helper, not a test)."""
    assert REPORT.exists(), "no /app/report.json found"
    with REPORT.open() as f:
        data = json.load(f)
    assert isinstance(data, dict), "report is not a single JSON object"
    return data


def test_report_is_valid_json_object():
    """Success criterion 1: /app/report.json exists and contains a single
    valid JSON object."""
    load_report()


def test_total_requests():
    """Success criterion 2: total_requests equals the number of non-blank
    lines in the log."""
    assert load_report().get("total_requests") == expected()["total_requests"]


def test_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client
    IPs."""
    assert load_report().get("unique_ips") == expected()["unique_ips"]


def test_top_path():
    """Success criterion 4: top_path is the most frequently requested path."""
    assert load_report().get("top_path") == expected()["top_path"]
