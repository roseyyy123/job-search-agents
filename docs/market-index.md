# Optional: add a market-wide job index (Apify)

The daily run's built-in sweep only checks companies you've named: your Greenhouse token list and your Workday tenants. A market-wide index searches by role across hundreds of thousands of company career sites, so it finds employers you never thought to list. In one shadow week of testing it surfaced dozens of senior roles at companies the named-company sweep didn't cover, and some roles days earlier.

This page sets up the index the daily run's step 2d expects. The main route is [jobsweep](https://github.com/ybendiks/jobsweep) by Yuris Bendiks, run through the wrapper in `tools/jobsweep-addons/`. A smaller script with no extra packages, `tools/index_sweep.py`, does the bare minimum.

## What you're paying for

The boards themselves are free to read. What costs money is the index: someone else has already found where each company's board lives, built adapters for the hard systems (Workday, Oracle, SuccessFactors, iCIMS and in-house sites like Apple, Amazon, Meta and Google), and crawls them from servers that don't get blocked.

The index used here is the **Career Site Job Listing API** by Fantastic.jobs, sold through the Apify marketplace. Its page says it covers 175,000 to 275,000 career sites on 54 to 60 applicant tracking systems (the page gives both figures), and adds new postings within about 3 hours.

**Cost:** Apify bills this one per job returned. As of December 2026 its pricing page lists $12 per 1,000 jobs on the free and entry plans, less on larger plans, and the free plan includes $5 of monthly credit. A focused search returning a few dozen new postings a day comes to well under a dollar a day. The `limit` on each search track is your cost cap.

**Free alternative:** skip this page. The built-in sweep (steps 2a and 2b) reads public Greenhouse, Lever, Ashby and Workday boards at no cost, and its token-discovery step grows your company list over time. You'll miss companies you haven't named.

## Setup

1. **Make an Apify account** at apify.com and open the Career Site Job Listing API actor by fantastic-jobs. Check its current price and inputs there before you rely on the numbers above.
2. **Get your API token** from Apify's settings (it starts with `apify_api_`).
3. **Save the token in your private context folder,** never in the fork: `{CONTEXT_DIR}/secrets/apify_token.txt`, containing only the token. On a Mac or Linux, `chmod 600` the file. The repo's `.gitignore` blocks `secrets/` and any file with `token` in its name, but keep the folder outside the repo anyway.
4. **Set up jobsweep and the wrapper** as `tools/jobsweep-addons/README.md` describes: fetch the linked `tools/jobsweep` folder, copy the starter search to `{CONTEXT_DIR}/jobsweep/config.local.yaml` and edit it, then do a dry run.
   - Use one track per kind of role. A broad role-family track for your region plus a remote track filtered by experience level (`aiExperienceLevelFilter: ["10+"]`) catches senior roles that hide behind flat titles.
   - `timeRange` of `24h` suits a daily run; the wrapper widens it after a missed day.
   - `locationSearch` takes full names ("California", "United States"), never abbreviations.
   - Leave out titles you'd never take with `titleExclusionSearch`, and set `removeAgency` to drop staffing agencies.
   - Your search terms reveal your target, so `config.local.yaml` stays private. jobsweep's own `.gitignore` already keeps it out of git.
5. **Audit your terms** after the first real sweep with jobsweep's `--explain`, and again after every edit to a term list.
6. **Check `tools/norm.py` matches your ledger.** It is the same canonical normalizer the daily run uses, and the wrapper uses it for every key. Run `python3 -I tools/test_norm.py` after any change to it.
7. **Turn on step 2d** in your daily job run with the wrapper's command. Run it inside the scheduled run's own workspace, not as a short shell command on a laptop: a sweep can take minutes.
8. **Run a shadow week** before trusting it, as step 2d describes: keep the free sweep on, and compare roles found by the index only, by the sweep only, and by both. The number that matters is roles at companies you hadn't listed that reached Ready to Apply.
9. **Decide after a month.** If that number is near zero, cancel; the free sweep is enough for your search.

## Known gaps

- Some employers aren't in the index. Keep a browser check for any target company the shadow week shows missing.
- Senior roles posted under unusual titles fall through title search. The experience-level track helps; a browser pass on your top companies catches the rest.
- Salary fields are the index's estimate from the posting text. They rank results, never confirm a band.
- If a track returns 0 rows two runs in a row, treat it as broken, not as a quiet day. If it returns exactly its `limit`, it is cutting roles off at the cap.

## The smaller script

`tools/index_sweep.py` calls the same index with no extra packages and writes the same ledger keys, but has no scoring, database, digest or catch-up. Its search lives in `{CONTEXT_DIR}/index-config.json` (start from `tools/index-config.example.json`):
```
python3 -I tools/index_sweep.py --config {CONTEXT_DIR}/index-config.json --token-file {CONTEXT_DIR}/secrets/apify_token.txt --ledger-index {CONTEXT_DIR}/ledger-index.json --out {PROJECTS_DIR}/index-sweep-YYYY-MM-DD.json
```
