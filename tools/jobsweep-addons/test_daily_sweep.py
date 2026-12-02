"""Offline checks for daily_sweep.py. Run: python3 test_daily_sweep.py

A stand-in jobsweep.py records the arguments it was given and stores two
postings, so no token, network or real jobsweep is needed. Needs PyYAML,
which jobsweep needs anyway. The last check runs the real linked jobsweep
(tools/jobsweep) with --explain, if the linked folder is checked out.
"""
import json, os, subprocess, sys, tempfile, textwrap
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = F = 0


def check(name, cond, detail=""):
    global P, F
    if cond: P += 1; print(f"  PASS  {name}")
    else:    F += 1; print(f"  FAIL  {name}  {detail}")


FAKE = textwrap.dedent('''
    import json, os, sqlite3, sys
    from datetime import datetime, timezone
    json.dump({"argv": sys.argv[1:], "token": os.environ.get("APIFY_TOKEN")},
              open("argv.json", "w"))
    print("Sweeping via indexed source")
    print("  track region: 2 rows")
    print("  track remote-senior: 0 rows")
    print("  2 postings returned")
    print("  sources: greenhouse 1, workday 1")
    print("token echo " + os.environ.get("APIFY_TOKEN", ""))
    c = sqlite3.connect("jobsweep.sqlite3")
    c.execute("CREATE TABLE IF NOT EXISTS jobs (uid TEXT PRIMARY KEY, title TEXT,"
              " company TEXT, location TEXT, url TEXT, ats TEXT, track TEXT,"
              " posted_at TEXT, arrangement TEXT, experience TEXT, salary TEXT,"
              " score INTEGER, reasons TEXT, description TEXT, first_seen TEXT)")
    now = datetime.now(timezone.utc).isoformat()
    rows = [("a", "Sr. Director, TPM", "Acme Inc.",
             "https://job-boards.greenhouse.io/acme/jobs/1?gh_src=x"),
            ("b", "Head of Program Management", "Beta",
             "https://beta.wd1.myworkdayjobs.com/en-US/ext/job/2")]
    for uid, title, co, url in rows:
        c.execute("INSERT OR IGNORE INTO jobs VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                  (uid, title, co, "Remote", url, "t", "region", "", "Remote OK",
                   "10+", "", 7, "[]", "body", now))
    c.commit()
''')


def setup(tmp: Path):
    jdir = tmp / "jobsweep"; jdir.mkdir()
    (jdir / "jobsweep.py").write_text(FAKE)
    (jdir / "config.yaml").write_text("{}\n")
    wdir = tmp / "work"; wdir.mkdir()
    (wdir / "config.local.yaml").write_text(textwrap.dedent('''
        source:
          indexed:
            queries:
              - name: region
                input: {timeRange: "24h", limit: 100}
              - name: remote-senior
                input: {timeRange: "24h", limit: 75}
    '''))
    ctx = tmp / "ctx"; (ctx / "secrets").mkdir(parents=True)
    (ctx / "secrets" / "apify_token.txt").write_text("apify_api_SECRET123\n")
    # Acme's req is already in the ledger under its company+title key.
    (ctx / "ledger-index.json").write_text(json.dumps(
        {"urls": {}, "cts": {"acmeinc|seniordirectortechnicalprogrammanagement":
                             "applied"}}))
    return jdir, wdir, ctx


def run(jdir, wdir, ctx, *extra, token="secrets/apify_token.txt"):
    return subprocess.run(
        [sys.executable, str(HERE / "daily_sweep.py"), "--jobsweep-dir", str(jdir),
         "--work-dir", str(wdir), "--token-file", str(ctx / token),
         "--ledger-index", str(ctx / "ledger-index.json"), *extra],
        capture_output=True, text=True, timeout=60,
        env={k: v for k, v in os.environ.items() if k != "APIFY_TOKEN"})


with tempfile.TemporaryDirectory() as t:
    tmp = Path(t); jdir, wdir, ctx = setup(tmp)

    def local_used():
        a = json.loads((wdir / "argv.json").read_text())["argv"]
        return Path(a[a.index("--local") + 1]).name

    print("first run (no history, so catch-up)")
    r = run(jdir, wdir, ctx)
    check("exits 0", r.returncode == 0, r.stdout[-300:] + r.stderr[-300:])
    seen = json.loads((wdir / "argv.json").read_text())
    check("token reaches jobsweep through the environment",
          seen["token"] == "apify_api_SECRET123")
    check("token never appears in the wrapper's output",
          "SECRET123" not in r.stdout + r.stderr)
    check("first run is a catch-up run", local_used() == ".catchup-overlay.yaml")
    check("jobsweep runs in the work folder, so its database lands there",
          (wdir / "jobsweep.sqlite3").exists() and not (jdir / "jobsweep.sqlite3").exists())
    ov = (wdir / "runs" / ".catchup-overlay.yaml").read_text()
    check("catch-up widens to 7d and raises caps 2.5x",
          "7d" in ov and "250" in ov and "187" in ov, ov)
    today = datetime.now().strftime("%Y-%m-%d")
    out = json.loads((wdir / "runs" / f"jobsweep-{today}.json").read_text())
    check("run file counts both postings", out["new_to_jobsweep"] == 2)
    check("tracks_rows parsed", out["tracks_rows"] == {"region": 2, "remote-senior": 0},
          out["tracks_rows"])
    by = {p["company"]: p for p in out["postings"]}
    check("abbreviated title matches the ledger key",
          by["Acme Inc."]["ledger_status"] == "applied", by["Acme Inc."])
    check("URL key drops scheme and query",
          by["Acme Inc."]["ledger_url_key"] == "job-boards.greenhouse.io/acme/jobs/1")
    check("net-new count excludes the known req", out["net_new_to_ledger"] == 1)

    print("\nsecond run the same day (recent good sweep, so no catch-up)")
    r2 = run(jdir, wdir, ctx)
    seen2 = json.loads((wdir / "argv.json").read_text())
    check("no catch-up after a recent good sweep",
          local_used() == "config.local.yaml", seen2["argv"])
    out2 = json.loads((wdir / "runs" / f"jobsweep-{today}.json").read_text())
    check("same-day run keeps the morning's postings", len(out2["postings"]) == 2)
    check("same-day run is counted", out2.get("earlier_runs_today") == 1)

    print("\nstale history (last good sweep 3 days ago)")
    old = (datetime.now(timezone.utc) - timedelta(days=3)).isoformat()
    for f in (wdir / "runs").glob("jobsweep-*.json"):
        d = json.loads(f.read_text()); d["started_utc"] = old
        f.write_text(json.dumps(d))
    run(jdir, wdir, ctx)
    check("gap over 26h triggers catch-up", local_used() == ".catchup-overlay.yaml")

    print("\nbad inputs")
    check("missing token file exits 3", run(jdir, wdir, ctx, token="nope.txt").returncode == 3)
    (ctx / "bad.txt").write_text("not-a-token")
    check("malformed token exits 3", run(jdir, wdir, ctx, token="bad.txt").returncode == 3)
    (wdir / "config.local.yaml").unlink()
    r5 = run(jdir, wdir, ctx)
    check("missing config.local.yaml exits 3 instead of running the example search",
          r5.returncode == 3, r5.stdout)

    print("\nthe real linked jobsweep")
    real = HERE.parent / "jobsweep"
    if (real / "jobsweep.py").exists():
        w2 = tmp / "work2"; w2.mkdir()
        (w2 / "config.local.yaml").write_text(
            (HERE / "config.local.example.yaml").read_text())
        r6 = subprocess.run(
            [sys.executable, str(HERE / "daily_sweep.py"), "--work-dir", str(w2),
             "--explain"], capture_output=True, text=True, timeout=120)
        out6 = r6.stdout + r6.stderr
        check("real jobsweep merges the starter search from the work folder",
              f"merged overrides from {w2 / 'config.local.yaml'}" in out6, out6[-600:])
        check("real jobsweep keeps its database in the work folder",
              (w2 / "jobsweep.sqlite3").exists(), sorted(x.name for x in w2.iterdir()))
    else:
        print("  SKIP  tools/jobsweep is not checked out "
              "(git submodule update --init)")

print(f"\n{P} passed, {F} failed")
sys.exit(1 if F else 0)
