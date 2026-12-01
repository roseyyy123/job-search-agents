# Operating rules

Every rule here came from a run that failed quietly. They are already written into the skills; this page groups them so you can see why the skills look the way they do. The dated history is in [CHANGELOG.md](../CHANGELOG.md).

## Coverage
- **Check coverage, not just success.** Assert that postings fetched equal the count the board reports. One board capped responses at 10 while reporting the true total, and the loop read about 2% of it for weeks.
- **A 200 with zero rows is worse than an error.** A missing User-Agent header once made an entire ATS return nothing.
- **Depth is not discovery.** Sweeping known boards can't find a company you never listed. Track whether good roles arrive from outside the system; if they keep doing so, widen company coverage.
- **One query is not a sweep** on browser-only careers sites. Run several, and never mark a req Closed because one query stopped returning it.
- **Front-end ATS is not always the backing ATS.** Check where Apply points.

## Failures and HTTP codes
- 401, 404, 422: a config bug. Fix the call; don't retry on a schedule.
- 403: blocked. Try headers, then the browser.
- 429: the endpoint is right and reachable. Never log it as dead.
- A "refusing" employer may just be a wrong path. One network trace usually finds the right one.

## Dedup and state
- **Two stores, reconciled both ways every run:** the tracker (roles worth acting on) and an append-only ledger (everything ever evaluated, rejects included).
- **Rebuild the index by merging, never overwriting.** A clean rebuild once would have dropped about 100 known no-go roles.
- **One req, one key.** Expand abbreviations (Sr., Dir., Mgr., TPM, VP) before stripping punctuation. Never expand "pm", which could mean product or program.
- **Never put liveness notes in a title field;** it forks one role into several identities.
- **Closed statuses are never re-surfaced.**

## Screening
- **Geography keys on work arrangement, not headquarters.** "Remote eligible" with a required office is not remote.
- **Rejected reqs block at req level, not company level,** including reposts under a new ID or a reworded title.
- **Titles lie about level in both directions.** Read the body. Some companies hide seniority behind flat titles; screen on stated experience and pay band.
- **Pay is a flag, not a filter,** and it is verified only on the employer's own page. Web search returns dead reqs with real bands.

## Materials and contacts
- **Never assert a qualification your records don't establish.** Name the gap instead.
- **If two of your sources disagree on a number, use neither** until it's resolved.
- **Prefer 1st-degree connections who worked with you** over 2nd-degree contacts with better titles.
- **Record dead routes** and never resurrect them. Re-verify contacts older than a few weeks.
- **Pay questions go to the recruiter,** never a hiring manager or peer.

## Agent habits
- **Drafts only.** No agent applies, submits, sends or messages anyone.
- **Label inferences as inferences.**
- **Check sent mail before saying someone owes you a reply.**
- **Interviews in flight outrank new applications** for prep time.
