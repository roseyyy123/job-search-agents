# Block: job pipeline

```
JOB PIPELINE
Gather: query the Notion tracker {TRACKER_DB_ID} once (notion-query-data-sources, SQL) for every live Status. Columns: Role, Company, Status, Job URL, Deadline, Next Action, Warm Path, Notes, Date Applied, First Seen. Filter on Status, not Phase (Phase is a formula and isn't queryable).

Classify every live row into exactly one bucket, the highest it qualifies for:
1. Closing deadlines: Deadline within 10 days, Status Ready to Apply or Applying (Reviewed). A Next Action starting "NOT VERIFIED" means confirm pay or role shape first.
2. Active processes: Recruiter Screen, Interviewing, Offer. Next step and date of last real contact; flag stale at 5+ days with no movement.
3. New or moving: anything today's mail or messages adds or moves.
4. Half-finished: Applying (Reviewed), with how long each has sat.
5. Queued: Ready to Apply worth acting on today.
6. Stale: Applied 7+ days ago with no movement. If Date Applied is empty but it's clearly submitted, say so. If Next Action says the row should be closed, list it under "Status fixes" instead.

Section "Job search": buckets 1-6 in order, one line per row, then "Status fixes". If several comp-verified roles sit at Ready to Apply untouched, say that's the bottleneck.
```
