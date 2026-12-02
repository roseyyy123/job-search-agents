"""Optional market-wide index sweep for the daily job run (skill step 2d).

Calls the Career Site Job Listing API (by Fantastic.jobs, run on Apify) once
per search track, normalizes every posting with norm.py, checks it against
your ledger index, and writes one JSON file for the run to read.

Standard library only. Usage:
  python3 -I tools/index_sweep.py \
      --config {CONTEXT_DIR}/index-config.json \
      --token-file {CONTEXT_DIR}/secrets/apify_token.txt \
      --ledger-index {CONTEXT_DIR}/ledger-index.json \
      --out {PROJECTS_DIR}/index-sweep-YYYY-MM-DD.json

The token is read from the file and sent in a request header. It is never
printed, logged or written to the output.
"""
import argparse, json, os, sys, urllib.error, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from norm import norm_url, company_title_key

ACTOR = "fantastic-jobs~career-site-job-listing-api"
ENDPOINT = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"
TIMEOUT_SECONDS = 600


def read_token(path):
    try:
        with open(path) as f:
            token = f.read().strip()
    except OSError:
        return None
    return token or None


def run_track(token, track_input):
    body = json.dumps(track_input).encode()
    req = urllib.request.Request(
        ENDPOINT, data=body, method="POST",
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {token}"},
    )
    with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
        return json.load(resp)


def first(value):
    if isinstance(value, list):
        return value[0] if value else None
    return value


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--config", required=True)
    p.add_argument("--token-file", required=True)
    p.add_argument("--ledger-index", required=True)
    p.add_argument("--out", required=True)
    args = p.parse_args()

    result = {"source": "market-index", "tracks": {}, "failed_tracks": [], "postings": []}

    token = read_token(args.token_file)
    if not token:
        result["error"] = "token file missing or empty; index skipped"
        print(result["error"])
        json.dump(result, open(args.out, "w"), indent=2)
        return 0

    try:
        config = json.load(open(args.config))
        index = json.load(open(args.ledger_index)) if os.path.exists(args.ledger_index) else {}
    except (OSError, ValueError) as e:
        result["error"] = f"could not read config or ledger index: {type(e).__name__}"
        print(result["error"])
        json.dump(result, open(args.out, "w"), indent=2)
        return 0
    urls, cts = index.get("urls", {}), index.get("cts", {})

    seen = set()
    for track in config.get("tracks", []):
        name = track.get("name", "unnamed")
        try:
            items = run_track(token, track["input"])
        except (urllib.error.URLError, TimeoutError, ValueError, KeyError) as e:
            code = getattr(e, "code", None)
            result["failed_tracks"].append({"track": name, "error": f"{type(e).__name__} {code or ''}".strip()})
            continue
        result["tracks"][name] = len(items)
        for it in items:
            url_key = norm_url(it.get("url", ""))
            ct_key = company_title_key(it.get("organization", ""), it.get("title", ""))
            if url_key in seen:
                continue
            seen.add(url_key)
            result["postings"].append({
                "track": name,
                "title": it.get("title"),
                "company": it.get("organization"),
                "url": it.get("url"),
                "date_posted": it.get("date_posted"),
                "location": first(it.get("locations_derived")),
                "salary_min": it.get("ai_salary_min_value"),
                "salary_max": it.get("ai_salary_max_value"),
                "salary_currency": it.get("ai_salary_currency"),
                "salary_unit": it.get("ai_salary_unit_text"),
                "url_key": url_key,
                "ct_key": ct_key,
                # null means net-new to your ledger
                "ledger_status": urls.get(url_key) or cts.get(ct_key),
            })

    json.dump(result, open(args.out, "w"), indent=2)
    new = sum(1 for x in result["postings"] if x["ledger_status"] is None)
    print(f"tracks: {result['tracks']}; failed: {len(result['failed_tracks'])}; "
          f"postings: {len(result['postings'])}; net-new: {new}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
