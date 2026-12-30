"""Core counting logic for log-level-counter."""

import re
from collections import Counter

LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")

# Common aliases found in real log files.
_ALIASES = {"WARN": "WARNING", "FATAL": "CRITICAL"}

_PATTERN = re.compile(
    r"\b(DEBUG|INFO|WARN|WARNING|ERROR|FATAL|CRITICAL)\b",
    re.IGNORECASE,
)


def count_levels(lines):
    """Count severity levels mentioned in an iterable of log lines.

    Each line contributes at most one count: the first level word
    found in it. WARN counts as WARNING and FATAL as CRITICAL.
    Returns a dict with every level in LEVELS, zero-filled.
    """
    counts = Counter()
    for line in lines:
        match = _PATTERN.search(line)
        if match:
            level = match.group(1).upper()
            counts[_ALIASES.get(level, level)] += 1
    return {level: counts.get(level, 0) for level in LEVELS}
