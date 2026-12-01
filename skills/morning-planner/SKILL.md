---
name: morning-planner
description: "Daily 6:30am planner: job-search to-dos, interview prep, calendar, and personal tasks, as a Gmail draft."
# suggested cron: 30 6 * * *
---

Produce {YOUR_NAME}'s daily morning planner and deliver it as a Gmail draft addressed to {YOUR_EMAIL}. Run autonomously; never send email, apply, or message anyone. Timezone: {TIMEZONE}.

STEP 1 — Load context (read and follow):
- {CONTEXT_DIR}/current-focus.md (job-search criteria, comp targets, no-list)
- {CONTEXT_DIR}/about-me.md
- {CONTEXT_DIR}/work-preferences.md
- {CONTEXT_DIR}/writing-voice.md (writing voice — apply to everything written in {YOUR_NAME}'s voice; informal, direct, no AI filler, no em dashes)

STEP 2 — Gather the day's inputs:
a) Calendar: use the Google Calendar MCP. List today's events on the primary calendar ({YOUR_EMAIL}) and any other calendars the user owns. Capture timed commitments (appointments, errands, calls). Also pull tomorrow's events so the planner can flag prep needed.
b) Personal tasks: use the Notion MCP. Read the personal tasks database (id {NOTION_TASKS_DB_ID}). Surface open/incomplete items, especially anything due today or overdue. Note due dates. (Skip this step if Notion isn't connected.)
c) Job search: read the pipeline from the Notion tracker only. Query the tracker data source `{TRACKER_DB_ID}` with `notion-query-data-sources`. Do not read any spreadsheet or older tracker; the Notion tracker is the single source of truth. Relevant properties: Role (title), Company, Status, Phase, Job URL, Deadline, Next Action, Warm Path, Notes, Date Applied. Status is a closed vocabulary; use the live list in `current-focus.md` and match it exactly (the template set is in `templates/tracker-schema.md`). Identify:
   - **Active processes:** Status "Recruiter Screen", "Interviewing" or "Offer", with the next step from Next Action.
   - **Half-finished applications:** Status "Applying (Reviewed)", with how long each has sat.
   - **Apply queue:** Status "Ready to Apply", soonest Deadline first; flag any Deadline inside the next 10 days.
   - **Follow-ups due:** Status "Applied" with Date Applied 7+ days ago and no sign of movement.
   IMPORTANT no-go rule: ignore every row in a closed status (for example "Rejected", "Not Interested", "Passed on me", "Closed", "Accepted"), and never re-surface one. If the tracker can't be read, say so in the planner instead of guessing.
d) Any other open personal/admin threads found in the tasks database or recent context.

STEP 3 — Build the planner. One tight, scannable email in {YOUR_NAME}'s voice. Suggested sections, in this order:
1. Today at a glance (timed calendar items in chronological order, with times).
2. Job search to-dos (active processes and their next step; half-finished applications; anything Ready to Apply worth acting on today, closing deadlines first; follow-ups due).
3. Interview prep needed (if an interview is on the calendar today or tomorrow, name it and the prep to do; point to any prep packet already saved in {PROJECTS_DIR}/).
4. Life & admin (personal tasks: errands, appointments; flag overdue).
5. Other open threads (if any).
Keep it brief and specific. No filler, no AI words, no em dashes. Use times and concrete actions.

STEP 4 — Deliver. Create a Gmail draft (Gmail MCP create_draft) addressed to {YOUR_EMAIL} with subject "Morning planner — {Weekday}, {Month} {D}". Do not send. Also save a copy to {PROJECTS_DIR}/morning-planner-YYYY-MM-DD.md. Note: the Gmail connector only supports drafts, not sending, so the draft is the deliverable.

STEP 5 — Finish with a one-line confirmation of what was drafted and the single most important thing for {YOUR_NAME} to do today.
