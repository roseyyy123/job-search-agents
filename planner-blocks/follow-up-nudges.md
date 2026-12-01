# Block: follow-up nudges

Needs the job pipeline block. Leave this out if you run `skills/application-followup-nudges` on its own.

```
FOLLOW-UP NUDGES (weekdays only)
Gather: list Gmail drafts, and read yesterday's planner file only to see which nudges were already drafted and which are unsent.

For each stale row in Active processes or Stale that no unsent draft already covers:
- Read Warm Path and Notes first. Never draft to a route marked retired (no reply, asked not to contact). If that's the only route, say so and suggest another.
- A named recruiter or hiring manager with a known email gets a Gmail draft, as a reply on the existing thread where there is one. Anyone else gets a LinkedIn note written into the planner (about 300 characters for a 2nd-degree connection).
- 3-5 sentences, specific to the role, in my voice per {CONTEXT_DIR}/writing-voice.md.
- If an unsent draft still covers the row, don't make another. If its wording has gone stale (a date that passed), make a fresh one and name the old draft to delete.
- A note drafted 3+ times and still unsent becomes one line, "still unsent since <date>", with a suggestion to close the row.
- On weekends, list stale rows and unsent drafts and draft nothing.
- These are the only Gmail drafts this block may create.

Section "Drafts ready": each draft with recipient and one line, plus any drafts to delete. Full LinkedIn note texts go at the end of the planner.
```
