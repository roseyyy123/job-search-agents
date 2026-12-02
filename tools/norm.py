"""Canonical normalizer for the dedup ledger.

Every source (board sweeps, the market-wide index, pasted links) must use
these functions, or dedup silently breaks. See skills/daily-job-run/SKILL.md.
"""
import re

_ABBREVIATIONS = [
    (r"\bsr\.?(?=\W|$)", "senior"),
    (r"\bdir\.?(?=\W|$)", "director"),
    (r"\bmgr\.?(?=\W|$)", "manager"),
    (r"\btpm\b", "technical program management"),
    (r"\btpgm\b", "technical program management"),
    (r"\bepm\b", "engineering program management"),
    (r"\bvp\b", "vice president"),
    # Never expand "pm": it means product manager or program manager.
]


def norm_url(url: str) -> str:
    """Lowercase; drop scheme, www., query string, fragment and trailing slash."""
    u = (url or "").strip().lower()
    u = re.sub(r"^[a-z][a-z0-9+.-]*://", "", u)
    if u.startswith("www."):
        u = u[4:]
    u = u.split("#", 1)[0].split("?", 1)[0]
    return u.rstrip("/")


def norm_company(company: str) -> str:
    """Lowercase and remove every non-alphanumeric character."""
    return re.sub(r"[^a-z0-9]", "", (company or "").lower())


def norm_title(title: str) -> str:
    """Expand abbreviations on the raw string first, then strip non-alphanumerics."""
    t = (title or "").lower()
    for pattern, replacement in _ABBREVIATIONS:
        t = re.sub(pattern, replacement, t)
    return re.sub(r"[^a-z0-9]", "", t)


def company_title_key(company: str, title: str) -> str:
    return f"{norm_company(company)}|{norm_title(title)}"


# Short names used by tools/jobsweep-addons/daily_sweep.py.
nu = norm_url
key = company_title_key
