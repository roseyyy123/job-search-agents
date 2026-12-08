# Job search agents

Job search instructions that fit into the AI assistant you already use. The core is a few short [planner blocks](planner-blocks/README.md) you paste into whatever daily planner agent you run now. They add your job pipeline, follow-up drafts, tomorrow's interviews and the replies you owe to the plan you already read each morning.

Behind them sit two heavier agents that run on their own schedule: a weekday job-board sweep that ranks roles and checks level and pay on the employer's own page, and an interview prep agent that builds a packet the evening before.

They draft only. Nothing here applies, submits, sends or messages anyone. You read every draft and do the sending yourself.

These were built and hardened on one real search. Every rule in them came from a run that failed quietly; the [changelog](CHANGELOG.md) and [operating rules](docs/operating-rules.md) say which. For why this is open source rather than a product, read [why-not-a-startup.md](docs/why-not-a-startup.md).

## Before you start

Check [what you need to run it](docs/what-you-need-to-run-it.md): an assistant that can run scheduled tasks, connect to Gmail, Calendar and Notion, and keep files between runs. Then read [getting-started.md](docs/getting-started.md): what to connect (email, calendar, a LinkedIn session) and what to add (old resumes, reviews, people who know your work) makes the biggest difference to results. New users can run the [getting-started intake](templates/getting-started-intake.md) to fill in their context files in about 20 minutes.

## Who it's for

Someone comfortable setting up scheduled tasks and connectors in an assistant such as Claude, who wants a search assistant that keeps everything in their own accounts. The skills were written for technical program management roles; the role family, levels and queries are yours to change.

## What's here

**Start here: [planner blocks](planner-blocks/README.md).** Shared rules plus four blocks (job pipeline, follow-up nudges, interview check, replies owed), each a few lines you paste into your own planner.

**Agents that run on their own:**

| Agent | When it runs | What it does |
|---|---|---|
| [daily-job-run](skills/daily-job-run/SKILL.md) | Weekday mornings | Sweeps Greenhouse, Workday, Ashby, Eightfold and browser-only careers sites; dedups against a ledger; ranks; verifies pay; drafts outreach and materials; updates the tracker |
| [application-packet](skills/application-packet/SKILL.md) | When you ask | One posting: fit check, requirements map, tailored resume copy, cover letter, warm path, tracker row |
| [application-followup-nudges](skills/application-followup-nudges/SKILL.md) | Optional, Mon and Thu | The nudges block as a standalone agent, for people with no daily planner. Don't run both |
| [interview-prep-autoprep](skills/interview-prep-autoprep/SKILL.md) | Daily, late afternoon | If tomorrow has an interview, builds a prep packet from your story bank |
| [morning-planner](skills/morning-planner/SKILL.md) | Optional, daily | A complete planner with every block nested, plus life admin, if you don't have one yet |

Also: `templates/` (blank context files, the tracker schema, and resume, cover letter and packet layouts in `templates/documents/`), `examples/` (made-up output), `docs/`, `tools/` (the canonical normalizer; [jobsweep](https://github.com/ybendiks/jobsweep) by Yuris Bendiks, linked at `tools/jobsweep`, with add-ons for the optional market-wide index; and a smaller index script), and `optional/career-record/` (a structured record of your career with a permission model, if you want stricter control over what agents may say about you).

```
                 your context folder (private, outside the repo)
           about-me · current-focus · work-preferences · writing-voice · life-admin
           search-queries · story bank · ledger · greenhouse tokens
                                   │
  job boards ──▶ daily-job-run ──▶ Notion tracker ◀── application-packet
                      │                 │
                      ▼                 ├──▶ followup-nudges ──▶ Gmail drafts
              run file + drafts         └──▶ interview-prep ◀── Google Calendar
                                    morning-planner ──▶ daily planner file + follow-up drafts
```

## Set up your fork

1. **Fork, then keep your data out of it.** Make a private folder outside the repo for your context files (`{CONTEXT_DIR}`) and one for outputs (`{PROJECTS_DIR}`). Read [docs/privacy.md](docs/privacy.md) first.
2. **Fill in the templates.** Run the [getting-started intake](templates/getting-started-intake.md) with your assistant, or copy everything in `templates/` into `{CONTEXT_DIR}` and complete them by hand: who you are, what you want now (level, pay floor and target, geography), how you work, how you write, which boards to sweep, and your story bank. `optional/career-record/story-intake.md` speeds up the story bank.
3. **Make the tracker.** Create a Notion database from [templates/tracker-schema.md](templates/tracker-schema.md), with the Status values and Phase formula exactly as written. Note its ID.
4. **Connect your tools.** See [docs/connectors.md](docs/connectors.md). Notion, Gmail, Google Calendar and file access cover the core.
5. **Add the planner blocks to your daily planner.** Paste the shared rules once and the blocks you want, as [planner-blocks/README.md](planner-blocks/README.md) describes. No planner yet? Schedule `skills/morning-planner` instead.
6. **Replace the placeholders** in the blocks and each SKILL.md with your values. They are listed below.
7. **Optional: add the market-wide index.** Follow [docs/market-index.md](docs/market-index.md) to set up an Apify account, save its token privately, fetch the linked jobsweep, set up the add-ons in `tools/jobsweep-addons/`, write your search and turn on step 2d of the daily run.
8. **Schedule the daily job run and interview prep** as recurring tasks, in your time zone. Run the application packet on demand.
9. **Run each one by hand first.** Read the run file and drafts. Check that the coverage numbers in the daily run match what the boards report before you trust it.

## Placeholders

| Placeholder | What to put |
|---|---|
| `{YOUR_NAME}`, `{YOUR_EMAIL}` | Your name and the address drafts go to |
| `{YOUR_PHONE}`, `{YOUR_LINKEDIN}`, `{YOUR_CITY}` | Contact lines in the resume and cover letter templates (`templates/documents/`) |
| `{TIMEZONE}` | Your time zone |
| `{CONTEXT_DIR}`, `{PROJECTS_DIR}` | Your private context and output folders |
| `{TRACKER_DB_ID}` | Your Notion tracker database |
| `{COMP_FLOOR}`, `{COMP_TARGET}`, `{BASE_MINIMUM}` | Your pay floor, target and minimum base (kept private; used only to rank) |
| `{BASE_RESUME}` | Your one baseline resume, used for every role |

## Known gaps

- The market-wide index is optional and paid. Without it, the daily run checks only the companies you name, through free public ATS endpoints and a browser. jobsweep's free direct mode can read the shipped list of about 8,800 boards instead, but slowly. See [docs/market-index.md](docs/market-index.md).
- Built and run on Claude. ChatGPT and open-source setups are untested; see [what you need to run it](docs/what-you-need-to-run-it.md). To test one, follow the [cold-start test](docs/cold-start-test.md).
- The skills assume one role family (technical program management) and senior levels. Change the queries and ranking in your context files for other searches.

## License

MIT. See [LICENSE](LICENSE). jobsweep, linked at `tools/jobsweep`, is Yuris Bendiks's work under its own MIT license; the link points to his repo and none of his code is copied here.
