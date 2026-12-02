# Connectors each agent uses

| Agent | Needs | Optional |
|---|---|---|
| daily-job-run | Notion (tracker), file access to your context folder, web fetch | Claude in Chrome for browser-only careers sites and contact search; the market-wide index (an Apify account, Python 3 and jobsweep, see [market-index.md](market-index.md)) |
| application-packet | Notion, web fetch, file access or Google Drive and Docs for the resume copy | none |
| application-followup-nudges | Notion, Gmail (drafts) | Claude in Chrome for LinkedIn messages |
| interview-prep-autoprep | Google Calendar, Notion, context folder | Gmail |
| morning-planner | Notion (tracker), Google Calendar, Gmail (read, plus follow-up drafts), file access | Claude in Chrome for LinkedIn messages (opening a thread marks it read); macOS Messages database with Full Disk Access for texts |

All Gmail use is drafts only. Nothing in this repo sends.

Which of these matter most, and what else to give your assistant (a LinkedIn session, your connections, career history), is in [getting-started.md](getting-started.md).
