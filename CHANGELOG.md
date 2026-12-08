# Changelog

## 2026-12-08: document templates and a few prompt fixes

- **Document templates.** `templates/documents/` holds fill-in layouts for a resume, cover letter, application packet and interview prep packet. The daily run, application-packet and interview-prep-autoprep agents now point to them. New placeholders `{YOUR_PHONE}`, `{YOUR_LINKEDIN}` and `{YOUR_CITY}` fill the contact lines.
- **Morning planner.** Skips any extra closed status you keep (for example, Rejected without contact), and points to the prep Google Doc when there is one.
- **Interview prep.** Updates to an existing prep Doc follow its style, for example Heading 2 for the section title.
- **Tracker schema.** Notes that you can add your own closed statuses.

## 2026-12-02: jobsweep add-ons

- **jobsweep is now the main route for the market-wide index.** [jobsweep](https://github.com/ybendiks/jobsweep) is by Yuris Bendiks, under the MIT license. It is linked at `tools/jobsweep` (a git submodule pinned to commit `aae1a5e`), not copied, and Dependabot opens a pull request whenever his repo moves ahead. Your search, database and run files live in a private work folder outside the repo. `tools/jobsweep-addons/` adds a daily wrapper (token read from a file and never printed, ledger keys from `tools/norm.py`, a run file for step 2d, same-day merges, a 7-day catch-up after a missed day), a starter search, a list of about 8,800 public Greenhouse, Ashby, Lever and Workday boards, the scripts that rebuild it, and tests, including a check against the real linked jobsweep.
- `tools/index_sweep.py` stays as the smaller option with no extra packages.
- **Cold-start test.** `docs/cold-start-test.md` is a nine-stage check that a new user can get set up from the repo alone, for trying it on a new assistant.

## 2026-12-01: released as job-search-agents

- **New home.** The agents now live in this repository, started fresh with templates and placeholders only.
- **Planner blocks.** The main way to use this repo: shared rules plus four short blocks (job pipeline, follow-up nudges, interview check, replies owed) you paste into the daily planner you already run. The morning planner and the standalone follow-up nudges agent are now optional.
- **Runtime prerequisites.** `docs/what-you-need-to-run-it.md` lists what the assistant must be able to do (scheduled runs, Gmail, Calendar and Notion connectors, persistent files, an optional browser and Python) and notes on Claude, ChatGPT and open-source setups.
- **Market-wide index, ready to use.** `tools/index_sweep.py` calls the Apify-hosted career-site index per search track and checks results against the ledger; `tools/norm.py` is the canonical normalizer with offline tests; `docs/market-index.md` covers account, token, search config, cost, shadow week and gaps.
- **Getting started.** `docs/getting-started.md` explains which access and files make the agents work best (email, calendar, a LinkedIn session, your connections, career history, references), and `templates/getting-started-intake.md` is a 20-minute intake that fills in the context files for a new user.
- **New agent: application-packet.** Builds one tailored packet on request: fit check against level, geography and pay, a requirements map that names gaps instead of inventing qualifications, tailored resume copy, cover letter, warm path, and a tracker row. Drafts only.
- **Tracker schema** is written out in `templates/tracker-schema.md`, including the Status vocabulary and Phase formula.
- **Docs added:** operating rules, privacy, connectors, and a memo on why this is open source rather than a product.
- **Optional career record** schema and story intake questions, in `optional/career-record/`.
- **Morning planner replaced with the live version.** It reads only the Notion tracker, absorbs the follow-up nudges (run one or the other), sorts the pipeline into six priority buckets, reads LinkedIn messages and texts for replies owed, tracks life admin from a new `templates/life-admin.md` register, and saves a markdown file instead of emailing itself. The Sheet placeholders are gone.
- **Daily run brought up to the live version.** One baseline resume for every role (`{BASE_RESUME}` replaces the separate leadership and IC resumes), with scope lines kept as scope and only confirmed figures quoted. New optional Step 2d for a market-wide job index, with a shadow-week comparison before you trust it. Checks LinkedIn's top-applicant view during verification.
- **Interview prep brought up to the live version.** Takes today and tomorrow from your local clock, not the session's UTC date; also catches follow-ups booked late the same afternoon; spots interviews from the organizer's domain, not only the title; can treat a Google Doc as the loop's source of truth and append dated updates to it instead of writing a packet; reads company- and recruiter-supplied prep material first; adds a values summary and a round-by-round map; never creates Gmail drafts.
- **No model pin.** The daily run no longer names a model; use whichever your assistant runs.

## 2026-11-25: live skills published

The August entry below described changes that hadn't reached the skill files in this repo yet. This release brings three of the four skills up to date with the live versions I run. The morning planner is unchanged and still reads the Google Sheet tracker.

### Breaking

- **Follow-up nudges and interview prep now read the Notion tracker** (`{TRACKER_DB_ID}`) instead of the Google Sheet. `{TRACKER_SHEET_ID}` and `{TRACKER_TAB_GID}` are no longer used by these skills.
- **New context files:** `search-queries.md` (Workday tenants, other ATS endpoints, browser-only sites, queries), `interview-story-bank.md` (STAR stories plus a freshness ledger) and `greenhouse-tokens.json`. Templates for the first two are in `templates/`.

### Daily job run

- **Canonical title normalizer.** Abbreviations (Sr., Dir., Mgr., TPM, TPgM, EPM, VP) are expanded before punctuation is stripped, so a reworded repost maps to the same key. `pm` is never expanded, because it could mean product or program manager. Migrating the index to it cut the index-only keys by about two thirds, so the expected carried-forward count is now a health check: if it climbs back, the normalizer isn't being applied at runtime.
- **Index merges keep the status that blocks hardest** when keys collide.
- **Registry hygiene.** Only `Passed on me` or `Rejected` can create a rejected-req entry; a no-list drop once kept a good role blocked for weeks. Reposts can arrive with spectacular bands, which is not evidence of a new req. Registry drops are surfaced, not hidden.
- **More endpoint lessons.** Greenhouse SSL EOF errors are transient, so retry first. Eightfold facet filters can return 200 with zero rows from code, so filter titles client-side. Check that recorded detail URLs resolve to the same req. Some careers sites can only be swept in a browser, so run several queries and never mark a req Closed because one query stopped returning it.
- **Discovery screening.** Every newly validated Greenhouse token is checked against the no-list before it is added.
- **Ranking.** Shared bands across levels are separated by minimum qualifications, adjacent-req collisions get flagged, and a pile of unactioned `Ready to Apply` roles is named as the real bottleneck.
- **Materials.** No unestablished qualifications, and no numbers your own sources disagree on.
- **Tracker schema** is now written out in full in Step 8, including the Status vocabulary and the Phase formula.

### Follow-up nudges

- Three buckets instead of one: stale applications, **stalled half-finished applications** (`Applying (Reviewed)`, which nothing else chased) and **closing deadlines**.
- Reads recent email and LinkedIn messages before drafting, so a nudge doesn't chase something that already moved.
- Status names must match the live vocabulary; an older version listed statuses that silently matched nothing.

### Interview prep

- **Checks for an existing packet first** and appends only what's new, because a duplicate packet is worse than none.
- Pulls stories from the story bank and honours its **freshness ledger**, so no panel hears the same story twice.
- Adds a **Gaps** section that names a missing qualification honestly instead of papering over it, and a line for when there's more than one live thread at the same company.
- Links the packet back to the tracker row so the prep lives with the role.

## 2026-08-27: production hardening

Tuned and hardened against roughly two months of daily production runs. Every change below came from a failure that actually happened.

### Breaking

- **Tracker moved from Google Sheets to a Notion database.** The Sheet and its companion `seen_jobs.json` are retired. Placeholders change: `{TRACKER_SHEET_ID}` and `{TRACKER_TAB_GID}` → `{TRACKER_DB_ID}`.
- **Added an append-only dedup ledger** (`ledger.jsonl` + `ledger-index.json`) alongside the tracker. The tracker holds only roles worth acting on; the ledger holds everything ever evaluated, including rejects, so a dropped role is never re-surfaced as net-new.
- **The two stores must be reconciled in both directions at the start of every run.** The ledger→tracker direction was missing initially and cost a week: dozens of researched, comp-verified roles had no pipeline row and were invisible to the run.

### New rules

- **Geography is now a hard drop keyed on work arrangement, not headquarters.** Onsite/hybrid must be in a target metro; fully remote is fine anywhere; **"remote eligible" is not remote.** Previously a flag, which meant a well-matched req in the wrong metro consumed a pick slot every run.
- **Rejected reqs block at req level, not company level.** A company that rejects you isn't banned; the specific req is, permanently, including reposts. Match reposts on normalized company+title, not req ID — a title reworded from "Technical Program Manager, X" to "Research Program Manager, X" on the same team at the same level is the same req.
- **A rejection in the ledger or registry outranks the tracker's silence.** Never overturn a rejection-skip because no tracker row exists.
- **Added a `Closed` status** distinct from `Not Interested`: the posting URL no longer resolves to the original req. No judgement about the candidate, and no registry entry. Filing closed reqs as "Not Interested" understates how many expire before you act.
- **Added a six-rung failure-escalation ladder** for boards that stop responding, with an explicit HTTP-code triage table. See below for why.

### Fixes that came from real breakage

- **Pagination caps.** One board's API caps at 10 postings per response regardless of the `num` parameter, while reporting the true total in `count`. The old loop requested 100, got 10, saw `len < 100`, stopped, and **reported success while reading about 2% of the board for weeks.** Now: step by the observed page size and assert `fetched == count`.
- **HTTP codes mean different things and conflating them hides real gaps.** `401/404/422` is a config bug (fix the call, don't retry on a schedule); `403` is blocked (try headers, then the browser); **`429` means the endpoint is correct and reachable** — never log it as dead; `200 with 0 rows` is worse than an error because it looks like a clean sweep.
- **Wrong endpoint path recorded as a refusal.** One employer was logged as "refusing" for two weeks. The path was simply wrong. One browser network trace found the right one in minutes. This is why rung 2 of the ladder exists.
- **Front-end ATS ≠ backing ATS.** An employer was recorded as "not a Workday tenant" because its search layer runs on a different platform. Its Apply button pointed at Workday the whole time. **Check where Apply points.**
- **A missing `User-Agent` header made an entire ATS return zero jobs silently**, indistinguishable from a clean sweep.
- **Ambiguous URLs corrupt dedup.** One aggregator search URL collapsed dozens of distinct roles onto a single key, so real finds were silently skipped. The index rebuild now drops any normalized URL mapping to 2+ distinct company+title keys.
- **Index rebuilds must merge, never overwrite.** A clean rebuild once produced ~900 company+title keys against the prior index's ~1,000. Roughly 100 keys existed only in the index and could not be reproduced from the ledger; several were known no-gos. A bare overwrite would have made all of them re-surfaceable.
- **Liveness annotations must not go in the ledger `title` field.** Doing so changes the dedup key and forks one role into several ledger identities.
- **Web search returns dead reqs.** A fallback surfaced a Director role with a real posted band; the employer's own page said the post no longer exists. Every fallback hit now requires a liveness check.
- **Titles lie about level in both directions.** A req titled "Sr. Staff" whose body said "manager of a lean team of 3–4" was dropped by a Director+ title filter. Read the body before ranking on the title.

### Contacts

- **Prefer 1st-degree connections who previously worked with you.** Search pattern: company filter + 1st-degree filter + past-employer name as keyword. This routinely beats a 2nd-degree contact with a better title.
- **Record dead routes** — non-repliers and people you've asked not to contact — in the tracker's Warm Path field, and never resurrect them.
- **Re-verify contacts older than a few weeks.** A referral plan built on someone who has since left is worse than no plan, because it looks researched.
- **Comp questions go to the recruiter**, never the hiring manager or a peer contact.

### Reporting

- Run files now report **geography drops and rejected-req drops on their own lines, with counts**, so it stays visible whether new filters cut the right things.
- Runs must state **whether any role arrived from outside the system entirely.** If roles keep arriving through personal alerts rather than the sweep, company coverage is too narrow and the fix is more tokens, not fewer.
- **Interviews in flight outrank new applications for prep hours**, and the run says so when it's true. A pipeline generating new applications while live threads go cold is optimising the wrong number.
