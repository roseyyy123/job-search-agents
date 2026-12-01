# Job search agents

A set of agents that run a senior job search inside your own AI assistant: they sweep company job boards every weekday, rank what they find against your criteria, check level and pay on the employer's own page, draft tailored materials and follow-ups, and prep you for tomorrow's interviews.

They draft only. Nothing here applies, submits, sends or messages anyone. You read every draft and do the sending yourself.

These were built and hardened on one real search. Every rule in them came from a run that failed quietly; the [changelog](CHANGELOG.md) and [operating rules](docs/operating-rules.md) say which. For why this is open source rather than a product, read [why-not-a-startup.md](docs/why-not-a-startup.md).

## Who it's for

Someone comfortable setting up scheduled tasks and connectors in an assistant such as Claude, who wants a search assistant that keeps everything in their own accounts. The skills were written for technical program management roles; the role family, levels and queries are yours to change.

## What's here

| Agent | When it runs | What it does |
|---|---|---|
| [daily-job-run](skills/daily-job-run/SKILL.md) | Weekday mornings | Sweeps Greenhouse, Workday, Ashby, Eightfold and browser-only careers sites; dedups against a ledger; ranks; verifies pay; drafts outreach and materials; updates the tracker |
| [application-packet](skills/application-packet/SKILL.md) | When you ask | One posting: fit check, requirements map, tailored resume copy, cover letter, warm path, tracker row |
| [application-followup-nudges](skills/application-followup-nudges/SKILL.md) | Mon and Thu | Finds stale applications, half-finished ones and closing deadlines; drafts follow-ups |
| [interview-prep-autoprep](skills/interview-prep-autoprep/SKILL.md) | Daily, late afternoon | If tomorrow has an interview, builds a prep packet from your story bank |
| [morning-planner](skills/morning-planner/SKILL.md) | Daily, early | The day's job-search to-dos, prep and calendar, as an email draft |

Also: `templates/` (blank context files and the tracker schema), `examples/` (made-up output), `docs/`, and `optional/career-record/` (a structured record of your career with a permission model, if you want stricter control over what agents may say about you).

```
                 your context folder (private, outside the repo)
           about-me · current-focus · work-preferences · writing-voice
           search-queries · story bank · ledger · greenhouse tokens
                                   │
  job boards ──▶ daily-job-run ──▶ Notion tracker ◀── application-packet
                      │                 │
                      ▼                 ├──▶ followup-nudges ──▶ Gmail drafts
              run file + drafts         └──▶ interview-prep ◀── Google Calendar
                                                      morning-planner ──▶ Gmail draft
```

## Set up your fork

1. **Fork, then keep your data out of it.** Make a private folder outside the repo for your context files (`{CONTEXT_DIR}`) and one for outputs (`{PROJECTS_DIR}`). Read [docs/privacy.md](docs/privacy.md) first.
2. **Fill in the templates.** Copy everything in `templates/` into `{CONTEXT_DIR}` and complete them: who you are, what you want now (level, pay floor and target, geography), how you work, how you write, which boards to sweep, and your story bank. `optional/career-record/story-intake.md` speeds up the story bank.
3. **Make the tracker.** Create a Notion database from [templates/tracker-schema.md](templates/tracker-schema.md), with the Status values and Phase formula exactly as written. Note its ID.
4. **Connect your tools.** See [docs/connectors.md](docs/connectors.md). Notion, Gmail, Google Calendar and file access cover the core.
5. **Replace the placeholders** in each SKILL.md with your values. They are listed below.
6. **Schedule the agents** as recurring tasks at the times in the table, in your time zone. Run the application packet on demand.
7. **Run each one by hand first.** Read the run file and drafts. Check that the coverage numbers in the daily run match what the boards report before you trust it.

## Placeholders

| Placeholder | What to put |
|---|---|
| `{YOUR_NAME}`, `{YOUR_EMAIL}` | Your name and the address drafts go to |
| `{TIMEZONE}` | Your time zone |
| `{CONTEXT_DIR}`, `{PROJECTS_DIR}` | Your private context and output folders |
| `{TRACKER_DB_ID}` | Your Notion tracker database |
| `{COMP_FLOOR}`, `{COMP_TARGET}`, `{BASE_MINIMUM}` | Your pay floor, target and minimum base (kept private; used only to rank) |
| `{LEADERSHIP_RESUME_PATH}`, `{IC_RESUME_PATH}` | Your base resumes for manager and individual contributor roles |
| `{NOTION_TASKS_DB_ID}` | Optional personal tasks database for the morning planner |
| `{TRACKER_SHEET_ID}`, `{TRACKER_TAB_GID}` | Only for the morning planner, until it moves to Notion |

## Known gaps

- The morning planner still reads a Google Sheet tracker; the other agents use Notion.
- No hosted job index is included. The daily run calls public ATS endpoints and uses a browser for the rest. You can add an index of your own; keep its key out of the repo.
- The skills assume one role family (technical program management) and senior levels. Change the queries and ranking in your context files for other searches.

## License

MIT. See [LICENSE](LICENSE).
