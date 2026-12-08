---
name: application-packet
description: "On request: build a tailored application packet for one posting (fit check, verified level and pay, tailored resume and cover letter, gaps, a tracker row). Drafts only."
# run on demand: "build a packet for <posting URL>"
---

Build an application packet for one job posting that {YOUR_NAME} names. Drafts and files only: never apply, submit a form, upload anything to an employer, or message anyone. Timezone: {TIMEZONE}.

STEP 0 — Don't build a second packet.
- Normalize the posting the way daily-job-run does (company + title with abbreviations expanded, and the URL). Query the tracker `{TRACKER_DB_ID}` for a row with the same Job URL or the same normalized company + title.
- If a packet already exists (a linked doc or a page body with materials), say so, list what's stale (req ID, date, referral status, new facts since), and update only those parts. A duplicate packet is worse than none.
- Check the rejected-req registry and no-list in `current-focus.md`. If the req is blocked, stop and say why.

STEP 1 — Load context.
- {CONTEXT_DIR}/current-focus.md, about-me.md, work-preferences.md, writing-voice.md, interview-story-bank.md.
- The baseline resume, {BASE_RESUME}, read fresh (comments included). Keep its scope lines as scope, never as claimed titles.

STEP 2 — Read the posting on the employer's own site.
- Open the req on the employer's careers site or ATS, not an aggregator copy. If it doesn't resolve, mark the row `Closed` and stop.
- Capture: title, req ID, team, level, IC or manager, location, work arrangement and required office metro, posted pay band, posting date, deadline, and the minimum and preferred qualifications as written.

STEP 3 — Fit check. Lead the packet with it, in five lines or fewer.
- **Level:** read the body, not just the title. Titles lie in both directions.
- **Shape:** people leader or IC, and whether that matches what you're open to.
- **Geography:** apply the rule in `current-focus.md`. "Remote eligible" with a required office is not remote.
- **Pay:** compare the posted band to {COMP_FLOOR} and {COMP_TARGET}. Pay is a flag, not a filter. If no band is posted, say so and note the recruiter as the person to ask.
- **Verdict:** apply, apply with caveats, or skip, with the one reason that decides it.

STEP 4 — Requirements map.
- A table: each qualification as written, the evidence from your own records (resume, story bank, about-me), and a strength (strong, partial, gap).
- **Never assert a qualification your records don't establish.** A gap gets named honestly, with the closest true evidence.
- If two of your sources disagree on a number, don't use it anywhere until it's resolved, and list it under Open questions.

STEP 5 — Tailored resume.
- Copy the base resume (never edit the original). The layout is in `templates/documents/resume.md`. Rewrite the summary and reorder or reword bullets to match the posting's own terms where your records support them.
- Keep it parse-safe for ATS: plain headings, no tables or text boxes for content, standard section names.
- Follow the length and style rules in `writing-voice.md`.
- End with a short coverage note: posting terms you matched, and terms you left out because nothing backs them.

STEP 6 — Cover letter.
- In your voice per `writing-voice.md`, one page at most, laid out as in `templates/documents/cover-letter.md`. If a letter for this req already exists, update it rather than writing a new one.
- Name a referral only if the tracker's Warm Path field shows the referral was actually made.

STEP 7 — Warm path.
- From the tracker's Warm Path field and the contacts approach in `current-focus.md`, name the best person to ask, why them, and draft the ask. Never propose a route recorded as dead or do-not-contact. Re-verify any contact recorded more than a few weeks ago.

STEP 8 — Save and record.
- Lay the packet out as in `templates/documents/application-packet.md`. Save it to {PROJECTS_DIR}/packet-<company>-<title>-<reqid>.md (or as docs in your drive, per `work-preferences.md`).
- Create or update the tracker row: Status "Ready to Apply" (never downgrade a hand-set Status), Comp Verified only if the band came from the employer's page, Next Action starting `NOT VERIFIED` if anything above is unconfirmed, a link to the packet. Append to Notes and Warm Path; never replace them.
- Append the posting to the dedup ledger with status `shortlisted`.

STEP 9 — Report in a few lines: the verdict, the deadline, the materials made, the gaps, and the one next step that's yours (usually: review and submit).
