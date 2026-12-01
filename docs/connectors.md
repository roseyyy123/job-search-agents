# Connectors each agent uses

| Agent | Needs | Optional |
|---|---|---|
| daily-job-run | Notion (tracker), file access to your context folder, web fetch | Claude in Chrome for browser-only careers sites and contact search; a hosted job index |
| application-packet | Notion, web fetch, file access or Google Drive and Docs for the resume copy | none |
| application-followup-nudges | Notion, Gmail (drafts) | Claude in Chrome for LinkedIn messages |
| interview-prep-autoprep | Google Calendar, Notion, context folder | Gmail |
| morning-planner | Google Calendar, Gmail (drafts) | A Notion tasks database |

The morning planner still reads a Google Sheet tracker (`{TRACKER_SHEET_ID}`, `{TRACKER_TAB_GID}`). Moving it to the Notion tracker is the next change; until then, treat it as optional.

All Gmail use is drafts only. Nothing in this repo sends.
