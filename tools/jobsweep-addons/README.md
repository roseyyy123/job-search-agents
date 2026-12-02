# jobsweep add-ons for the daily job run

[jobsweep](https://github.com/ybendiks/jobsweep) is by Yuris Bendiks, under the MIT license. It reads companies' own career boards through a hosted index, scores what it finds, and keeps a local database and digest.

This repo links his repo at `tools/jobsweep` (a git submodule), pinned to a tested version, rather than copying it. Nothing here changes jobsweep itself. These files wrap it so the daily job run can use its results:

| File | What it does |
|---|---|
| `daily_sweep.py` | Runs jobsweep each morning with the token from a file, tags every new posting with your ledger keys, and writes `runs/jobsweep-YYYY-MM-DD.json` for the daily run's step 2d. After a gap of more than 26 hours it runs a catch-up sweep. |
| `config.local.example.yaml` | A starter search for senior technical program roles: one track for your region at all levels, one for remote roles needing 10+ years. |
| `direct-boards.json` | About 8,800 public Greenhouse, Ashby, Lever and Workday boards, checked live on 2026-10-22. |
| `board-discovery/` | Three scripts that rebuild that list from Common Crawl. |
| `test_daily_sweep.py` | Offline checks for the wrapper. No token or network needed. |

The linked folder is pinned to jobsweep's first release, commit `aae1a5e` (2026-10-21), which the add-ons were built and tested against.

## Staying in step with jobsweep

`.github/dependabot.yml` has GitHub check his repo daily. When he pushes new commits, Dependabot opens a pull request in your repo that moves `tools/jobsweep` to his latest. Nothing changes until you merge it. Before you do, check out the pull request's branch and run `python3 tools/jobsweep-addons/test_daily_sweep.py` and a dry run.

Dependabot is off in a fresh fork. Turn it on under your fork's **Settings > Code security** if you want these pull requests.

## Set it up

You need Python 3.9 or later and an Apify account. `docs/market-index.md` explains the cost and when the index is worth it.

1. **Fetch the linked jobsweep** and its packages, from the top of your fork:
   ```
   git submodule update --init
   pip install -r tools/jobsweep/requirements.txt
   ```
   (Cloning with `git clone --recurse-submodules` does the first line for you.)
2. **Write your search** in a private work folder outside the repo, `{CONTEXT_DIR}/jobsweep`. Copy `config.local.example.yaml` there as `config.local.yaml` and change the titles, region, cities and bonus terms. jobsweep's database, digests and the run files land in that folder too, so nothing about your search sits inside the repo. The wrapper refuses to run without `config.local.yaml`, because jobsweep would otherwise run its shipped example search.
3. **Save your Apify token** in `{CONTEXT_DIR}/secrets/apify_token.txt`, containing only the token (it starts with `apify_api_`). On a Mac or Linux, `chmod 600` it.
4. **Try a dry run.** It calls the index (a few cents) but writes nothing:
   ```
   python3 tools/jobsweep-addons/daily_sweep.py --work-dir {CONTEXT_DIR}/jobsweep --token-file {CONTEXT_DIR}/secrets/apify_token.txt --ledger-index {CONTEXT_DIR}/ledger-index.json --dry-run
   ```
5. **Run it for real once, then audit your terms:** run the same command without `--dry-run`, then `python3 tools/jobsweep-addons/daily_sweep.py --work-dir {CONTEXT_DIR}/jobsweep --explain`, which runs jobsweep's own term audit on your stored postings. It shows how many stored postings each term matches and flags terms that match nothing or drop too much.
6. **Turn on step 2d** in the daily job run with the command from step 4, without `--dry-run`. The run reads `{CONTEXT_DIR}/jobsweep/runs/jobsweep-YYYY-MM-DD.json`.

### What the run file holds

Every posting jobsweep stored for the first time in this run, best score first, each with:
- `ledger_url_key` and `ledger_ct_key`, from the repo's `tools/norm.py`, the same normalizer the daily run uses. A different normalizer silently breaks dedup.
- `ledger_status`: what your ledger already says about that req, or `null` when it's new to you.
- jobsweep's score and reasons, which only order the list. The daily run still applies your no-list, rejected reqs, geography and comp rules.

At the top: rows per track (`tracks_rows`), failed tracks, the source mix and whether it was a catch-up run (`window`). A second run on the same day adds to the morning's file instead of replacing it.

**Watch `tracks_rows` weekly.** A track that returns exactly its `limit` is cutting roles off at the cap. A track at 0 rows two runs in a row is broken, not quiet.

### Catch-up runs

The index's 24-hour window misses anything it picked up while no sweep ran. So when the last run with a working track started more than 26 hours ago (a Monday, a skipped day, an outage), the wrapper writes `runs/.catchup-overlay.yaml`: your config with every track widened to 7 days and its `limit` raised 2.5 times. Overlap costs a few extra rows; jobsweep's database drops the repeats. Pass `--no-catchup` to turn this off.

## The free board list

`direct-boards.json` lists boards by name: Greenhouse, Ashby and Lever board slugs, and Workday career-site addresses. Use it to:
- **Seed your token lists** for the daily run's free sweep: copy the Greenhouse slugs for companies you'd consider into `{CONTEXT_DIR}/greenhouse-tokens.json`, and Workday sites into `search-queries.md`.
- **Or run jobsweep in free `direct` mode**, which reads each board yourself instead of through the paid index. Put the lists under `source.direct` in your `config.local.yaml` and set `source.mode: direct`. It is much slower: thousands of boards, and Workday is paged 20 postings at a time.

A few companies were left out of the shipped list. Rebuild it for a complete one.

### Rebuild it

The scripts in `board-discovery/` need Python with `requests`, plus `curl`. Run them in an empty folder:

1. `python3 ccidx.py CC-MAIN-2026-43` pulls board names from one Common Crawl index into `CC-MAIN-2026-43.slugs.json`. Run it for two recent crawls to catch more boards. It downloads the crawl's index map once (large), then only the blocks it needs, slowly and politely.
2. `python3 validate.py *.slugs.json` checks every Greenhouse, Ashby and Lever board live and writes `validated.json` with each board's posting count and US postings. Set `TITLE_PATTERN` to a regex for your field to count matching titles too.
3. `python3 wd.py *.slugs.json` checks the Workday sites, keeps one site per company and writes `wd_validated.json`. Set `WD_SEARCH_TEXT` to your role (default "program manager").
4. Merge the boards with postings into a new `direct-boards.json`, and drop any companies you'd never work for.

## Tests

```
python3 tools/jobsweep-addons/test_daily_sweep.py
```

It runs the wrapper against a stand-in jobsweep (token handling, ledger keys, the run file, same-day merges, catch-up and bad inputs), then checks that the real linked jobsweep reads your search from the work folder and keeps its database there. jobsweep's own `tests_regression.py` covers jobsweep itself.
