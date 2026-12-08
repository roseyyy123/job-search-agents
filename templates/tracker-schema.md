# Tracker schema (Notion)

Every skill reads this database. Create it before the first run and put its data source ID in `{TRACKER_DB_ID}`.

| Property | Type and values |
|---|---|
| Role | Title |
| Company | Text |
| Status | Select, from the vocabulary below |
| Job URL | URL |
| Level | Select: VP, Sr Director, Director, Sr Manager, Principal IC, Staff IC (edit to fit your field) |
| Shape | Select: Manager, IC, Unconfirmed |
| Location | Text, including work arrangement and any required office metro |
| Comp Min, Comp Max | Number |
| Comp Verified | Checkbox. Tick only when the band was read on the employer's own page |
| Deadline, First Seen, Date Applied | Date |
| Source | Select: daily-run, manual, referral, recruiter inbound |
| Next Action | Text. Start with `NOT VERIFIED` when comp, shape or liveness is unconfirmed |
| Warm Path | Text. Referral routes, including dead ones |
| Notes | Text. Short notes only; long material goes in the page body |
| Phase | Formula from Status (below). Never set it by hand |

## Status vocabulary

Applying (Reviewed), Ready to Apply, Applied, Recruiter Screen, Interviewing, Offer, Accepted, Rejected, Not Interested, Passed on me, Closed

You can add your own closed statuses (for example, Rejected without contact). List them in `current-focus.md` so the planner skips them too.

Copy the live list into `current-focus.md`. The skills match it exactly, so a renamed option silently matches nothing.

| Status | Means |
|---|---|
| Closed | The posting no longer resolves to the original req. No judgement about you |
| Not Interested | Live req; you declined |
| Passed on me | The req rejected you. Add it to the rejected-req registry |
| Rejected | Rejected after an application or interview. Add it to the registry |

## Phase formula

```
if(or(prop("Status") == "Ready to Apply", prop("Status") == "Applying (Reviewed)"), "Applying",
  if(or(prop("Status") == "Applied", prop("Status") == "Recruiter Screen", prop("Status") == "Interviewing", prop("Status") == "Offer"), "Interviewing", "Closed"))
```

Formula properties can't be filtered in SQL mode, so the skills filter on Status.
