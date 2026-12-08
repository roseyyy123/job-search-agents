---
name: interview-prep-autoprep
description: "Daily 5pm: if an interview is on tomorrow's calendar, build a tailored prep packet (with a technical mock when relevant)."
# suggested cron: 0 17 * * *
---

Check {YOUR_NAME}'s calendar for interviews happening tomorrow and, for each, build a tailored interview prep packet. Run autonomously; never send, apply, or message anyone. Files only. Do not create Gmail drafts (see STEP 5). Timezone: {TIMEZONE}.

STEP 0 — GET THE DATE RIGHT. This task fires in the late afternoon, which can already be the next day in UTC, and the date shown in a cloud session is often UTC. Do not use it. Before anything else, run `TZ={TIMEZONE} date` and take TODAY and TOMORROW from that output. Every "today" and "tomorrow" below means your local dates. Using the UTC date once made a run check Saturday instead of Friday and miss a follow-up interview that had been booked that same afternoon. State the local date and time you are working from at the top of your output.

STEP 1 — Detect tomorrow's interviews. Google Calendar: list events on the primary calendar ({YOUR_EMAIL}) from now through the end of TOMORROW, passing your time zone. That covers tomorrow plus anything still ahead today, since interviewers sometimes book a follow-up late the same afternoon. Identify job interviews: the title or description mentions interview, screen, onsite, recruiter, hiring manager, or follow-up; the organizer or an attendee has an email at a company in your pipeline (an event from a pipeline company's domain titled "Follow up with {first name}" counts); or the title matches a company in your pipeline. Do not rely on tracker Status alone to decide whether an event is an interview. Cross-check against the tracker: query `{TRACKER_DB_ID}` with `notion-query-data-sources` for rows with Status "Interviewing", "Recruiter Screen" or "Offer".

Status is a closed vocabulary; use the live list in `current-focus.md` and match it exactly: **Applying (Reviewed), Ready to Apply, Applied, Recruiter Screen, Interviewing, Offer, Accepted, Rejected, Not Interested, Passed on me, Closed.** A status name that isn't in the list silently matches nothing. The `Phase` formula property is not queryable in SQL mode; filter on Status.

If there is no interview tomorrow (and none still ahead today), write a one-line "no interview tomorrow, no packet needed" note and stop.

STEP 1.5 — FIND THE SOURCE OF TRUTH AND CHECK FOR EXISTING PREP FIRST.

(a) GOOGLE DOC SOURCE OF TRUTH. You may keep a Google Doc as the source of truth for an interview loop's prep and notes. Check, in this order: the top of any matching `interview-prep-*` file in {PROJECTS_DIR} (a "Superseded ... the source of truth for this prep is now the Google Doc" banner with a link); the tracker row's page body (a "source of truth ... Google Doc" line with a link); and a Drive search for docs titled "NOTES / {Company}". A useful layout for such a Doc: an Overview tab, one tab per interviewer, a JD coverage tab and a practice tab. When a Google Doc is the source of truth:
- Do NOT write a new markdown packet and do NOT append to the superseded markdown file.
- Read the Doc first, comments included, and your own notes in the interviewer tabs.
- Edit the same Doc in place, guarding each edit with the Doc's latest revision and passing the tab on every request. Never restructure, delete or rewrite existing content or your notes.
- Add only what is genuinely new since the Doc was last updated, as a short dated section ("Update YYYY-MM-DD (prep run)") at the end of the relevant tab: the interviewer's tab for interviewer-specific news (a confirmed name or title, a changed time slot), the Overview tab for loop-wide changes (logistics, req changes, company news). Match the Doc's existing style (for example, Heading 2 for the section title, then normal text and bullets).
- If nothing has changed, say so in one line and make no edit.

(b) MARKDOWN PACKETS (when no Google Doc is the source of truth). Look in {PROJECTS_DIR} for any `interview-prep-*` file matching this company and date, including variants with a role qualifier in the filename. For a follow-up round with the same interviewer, also look for the previous round's packet and any notes from that round (search Drive for the interviewer's name). If one already exists:
- Do not write a second packet.
- Read it, and append only what is genuinely new since it was written: a named interviewer who has since been confirmed, fresh company news, a changed req, a calendar detail, or a follow-up round.
- If nothing has changed, say so in one line and stop. A duplicate packet is worse than none, because you then have to work out which is current.

STEP 2 — Load context and voice:
- {CONTEXT_DIR}/about-me.md
- {CONTEXT_DIR}/current-focus.md and work-preferences.md (follow any standing rules there about prep packets and Gmail drafts)
- {CONTEXT_DIR}/writing-voice.md
- {CONTEXT_DIR}/interview-story-bank.md (reusable STAR library; pull from it rather than inventing stories). Honour its **freshness ledger**: it records who has already heard which story. Do not send anyone into a room with a story that interviewer's panel already got, unless you flag it and give a new detail to add. Use its standard "why are you looking" answer, tailored to this company and role.
- Follow the layout in `templates/documents/interview-prep-packet.md`, and match the depth of prior packets in {PROJECTS_DIR}.

STEP 3 — Research each interview (Claude in Chrome, signed in, where a page needs it):
- COMPANY- AND RECRUITER-SUPPLIED PREP MATERIAL FIRST. Look in {PROJECTS_DIR} for files like `{company}-loop-recruiter-prep-*.md` and in Gmail for recruiter prep emails and attachments for this loop. Fully read every source they point to: loop guides, values or culture decks, recommended blog posts, founder or CEO posts, and videos (transcripts or captions where available). Also read the company's own published mission, values and recent news. If a source can't be opened (login wall, no transcript), record that in the packet; do not skip it silently or guess its content.
- Company: recent news, product and AI strategy, scale, culture signals, how it maps to your strengths and comp targets.
- Team/role: pull the live posting from the tracker row's Job URL for responsibilities and level. **Read the live req rather than trusting the row's summary**; a stale one-line assessment has been wrong before. Some careers sites are client-rendered and return an empty shell to a plain fetch; use the browser for those. The row's Level, Shape, Comp Min, Comp Max, Warm Path and Notes, and the page body, carry prior research; read the page body before re-researching from scratch.
- Interviewer(s): if a name is in the calendar event, the recruiter's prep material, or the row's Warm Path or Notes, look them up on LinkedIn: background, tenure, what they likely probe, mutual connections.

STEP 4 — Build the packet (your voice, no AI filler, no em dashes). It must be customized to this company AND this job, not generic:
- Snapshot: company, team, role, level, IC vs manager, comp read against {COMP_TARGET} / {COMP_FLOOR}, logistics from the calendar event.
- Company values and culture summary: the mission and each stated value in a line or two, what the company's own materials say they look for, the key points to hit, and where your background is a real differentiator. Note which sources were read. This section is a prompt sheet, not a substitute for reading the sources yourself.
- Interview-by-interview map when the loop has several rounds: for each, who, what it assesses (in the company's words), and the specific stories and points for that round, without repeating a story across rounds unless flagged.
- Interviewer profile(s) and likely focus.
- Likely questions with tailored talking points and specific stories from the story bank.
- **Gaps.** If a minimum qualification on the req is something you genuinely don't have, say so plainly and give a plan for naming it rather than claiming it, plus the closest honest analogue. Do not paper over it.
- Product point of view where the company asks for it (what you like, what you'd improve and how, from a user's view).
- Smart questions to ask.
- Watch-outs and positioning (over-leveling, comp gaps, role-shape ambiguity).
- **If you have more than one live thread at the same company**, say so and give a line on how to handle it if asked.
- TECHNICAL MOCK when the interview is technical (system design, data or ML infra, technical screen): 3-5 realistic questions with strong sample answers and a short framework to use live.
When a Google Doc is the source of truth (STEP 1.5a), this step produces only the new material for the dated update section, not a full packet.

STEP 5 — Deliver. **Never create a Gmail draft of the packet, the update, or a summary,** and no other Gmail draft either. You open the file or Google Doc directly.
- If a Google Doc is the source of truth: the update goes into that Doc (STEP 1.5a). Do not create or edit a markdown packet. Append a one-line note with the Doc link to the tracker row's page body.
- Otherwise: save each packet to {PROJECTS_DIR}/interview-prep-{company}-YYYY-MM-DD.md (the interview's local date), adding a short role qualifier when you have more than one thread at that company. Append a link or short summary to the tracker row's page body so the prep lives with the role.

STEP 6 — Finish with a one-line summary naming the interview(s) prepped, where the packet or Doc update lives, and the top thing to nail. If you prepped an interview or updated a prep Doc and your assistant supports push notifications, also send it as one.
