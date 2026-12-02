"""Offline checks for norm.py. Run: python3 -I tools/test_norm.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from norm import norm_url, norm_title, company_title_key

cases = [
    (norm_url("https://www.Example.com/jobs/123/?gh_src=x#apply"), "example.com/jobs/123"),
    (norm_title("Sr. Dir, TPM"), "seniordirectortechnicalprogrammanagement"),
    (norm_title("Senior Director, Technical Program Management"), "seniordirectortechnicalprogrammanagement"),
    (norm_title("VP Eng"), "vicepresidenteng"),
    (norm_title("Sr PM, Payments"), "seniorpmpayments"),  # pm is never expanded
    (norm_title("TPgM Manager"), "technicalprogrammanagementmanager"),
    (company_title_key("Acme, Inc.", "EPM Lead"), "acmeinc|engineeringprogrammanagementlead"),
]
failed = [(got, want) for got, want in cases if got != want]
for got, want in failed:
    print(f"FAIL: got {got!r}, want {want!r}")
print(f"{len(cases) - len(failed)}/{len(cases)} passed")
sys.exit(1 if failed else 0)
