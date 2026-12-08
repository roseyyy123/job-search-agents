# Job search agents

I built these agents to run my own senior job search in 2026. They find roles that actually fit, keep my tracker honest, draft follow-ups and get me ready for interviews, all inside the AI assistant I already use, with my own mail, calendar and tracker.

They only draft. Nothing here applies, submits, sends or messages anyone. You read every draft and do the sending yourself.

This README covers four things:

1. [Install and set up](#1-install-and-set-up)
2. [The problem I wanted to solve](#2-the-problem-i-wanted-to-solve)
3. [How it works](#3-how-it-works)
4. [Questions, feedback and ideas](#4-questions-feedback-and-ideas)

## 1. Install and set up

Most of this repo is instructions your assistant follows, not a program you compile. The only code is a few Python tools for the optional market-wide job index. So "building" it means getting the code and tests running locally, then pointing your assistant at the instructions.

### What you need

- **An assistant that can run scheduled tasks, connect to Gmail, Google Calendar and Notion, and keep files between runs.** I built and run everything on Claude. ChatGPT and open-source setups are untested so far. [What you need to run it](docs/what-you-need-to-run-it.md) has the details and the plan-level caveats.
- **Python 3.9 or later and git**, if you want the market-wide index or want to run the tests.
- **Optional:** a browser your assistant can drive while you're signed in to LinkedIn, and an [Apify](https://apify.com) account for the paid job index.

### Get the code and check it runs

```
git clone --recurse-submodules https://github.com/roseyyy123/job-search-agents
cd job-search-agents
python3 -m venv .venv && source .venv/bin/activate
pip install -r tools/jobsweep/requirements.txt
python3 -I tools/test_norm.py
python3 tools/jobsweep-addons/test_daily_sweep.py
```

Both test scripts should end with every check passing. They run offline, with no tokens or accounts. `--recurse-submodules` also fetches [jobsweep](https://github.com/ybendiks/jobsweep), the job-board sweeper the index uses. If you cloned without it, run `git submodule update --init`.

### Configure it for yourself

1. **Keep your data out of the repo.** Make one private folder for your context files (`{CONTEXT_DIR}`) and one for outputs (`{PROJECTS_DIR}`), both outside your fork. [Privacy](docs/privacy.md) explains what goes where.
2. **Run the intake.** Ask your assistant to run the [getting-started intake](templates/getting-started-intake.md). In about 20 minutes it fills in the context files: who you are, what you want (level, pay floor and target, location), how you work and how you write. [Getting started](docs/getting-started.md) explains what to connect and upload for the best results.
3. **Make the tracker.** Create a Notion database from [the tracker schema](templates/tracker-schema.md), with the Status values and Phase formula exactly as written.
4. **Connect your tools.** Notion, Gmail, Google Calendar and file access cover the core. See [connectors](docs/connectors.md).
5. **Add the planner blocks** to the daily planner you already run, as [planner-blocks/README.md](planner-blocks/README.md) describes. No planner yet? Schedule [the morning planner](skills/morning-planner/SKILL.md) instead.
6. **Replace the placeholders** in the blocks and each SKILL.md with your values (table below).
7. **Optional: add the market-wide index.** [Market index](docs/market-index.md) walks through the Apify account, the token, your search and step 2d of the daily run.
8. **Run each agent by hand first.** Read the run file and the drafts, and check the coverage numbers against what the job boards show. Then schedule the daily job run and interview prep in your time zone.

| Placeholder | What to put |
|---|---|
| `{YOUR_NAME}`, `{YOUR_EMAIL}` | Your name and the address drafts go to |
| `{YOUR_PHONE}`, `{YOUR_LINKEDIN}`, `{YOUR_CITY}` | Contact lines in the resume and cover letter templates |
| `{TIMEZONE}` | Your time zone |
| `{CONTEXT_DIR}`, `{PROJECTS_DIR}` | Your private context and output folders |
| `{TRACKER_DB_ID}` | Your Notion tracker database |
| `{COMP_FLOOR}`, `{COMP_TARGET}`, `{BASE_MINIMUM}` | Your pay floor, target and minimum base (private, used only to rank) |
| `{BASE_RESUME}` | Your one baseline resume, used for every role |

Trying it on a new assistant? The [cold-start test](docs/cold-start-test.md) checks setup from nothing but this repo.

## 2. The problem I wanted to solve

A senior job search is a part-time job with a lot of quiet failure in it. When I started mine:

- **The right roles were hard to find.** Many are posted only on the company's own careers site. Titles don't map cleanly to level, and pay is often missing or misread.
- **The same roles kept coming back.** Reposts with reworded titles looked new, so I'd review them twice.
- **Follow-ups slipped.** Applications went stale because nothing reminded me to nudge.
- **The best way in was a person, not an application.** But working out who I knew at each company, and who had actually worked with me, took real digging.
- **Interview prep started from scratch every time,** even though most of my answers already lived in my story bank.

How the agents handle each one:

- **Finding roles:** the daily job run sweeps company boards directly (Greenhouse, Workday, Ashby, Eightfold and browser-only sites), plus an optional market-wide index. It checks level and pay on the employer's own page before ranking anything.
- **No repeats:** every posting it looks at goes into a ledger under a normalized key, so a reworded repost is recognized and a reject stays rejected.
- **Follow-ups:** a planner block drafts nudges for stale applications, and another lists the replies you owe.
- **Warm paths:** for each pick, the run looks for your LinkedIn connections at the company, puts people who worked with you first, and drafts the outreach note.
- **Prep:** the evening before an interview, an agent builds a packet from your story bank, the posting and what it can learn about the interviewers.

Every rule in these instructions came from a run that failed quietly on my own search: a page cap that hid most of a board, a zero-row response read as "no jobs", a level guessed from a title. The [operating rules](docs/operating-rules.md) and [changelog](CHANGELOG.md) say which.

### What's still open

- **Whether the warm-path edge is real.** LinkedIn now covers a lot of "who can refer me." The part it can't see is who actually worked with you, which shows up in your mail and calendar. I haven't yet run the head-to-head test that would prove it. [Why not a startup](docs/why-not-a-startup.md) describes the test and why I chose open source over building a product.
- **Your network as data.** I want each user's agent to build its own network graph from the intake, the tracker and LinkedIn. That isn't built yet, and LinkedIn's data export is losing connections' companies and titles.
- **Setup is still heavy.** My version runs on about 80 rules I learned the hard way. A new user shouldn't have to rediscover them, and I don't think the intake gets them all the way there yet.
- **Learning from outcomes.** The agents don't yet tune themselves from what worked: replies, interviews, offers.
- **Other assistants and role types.** Tested only on Claude, and only for senior technical program management roles. The queries and ranking are yours to change.

## 3. How it works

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

There are two layers.

**Planner blocks** are a few lines each that you paste into the daily planner you already run: your job pipeline, follow-up nudges, tomorrow's interviews and replies owed. They read what the heavier agents leave behind, so your morning plan stays one document.

**Agents** run on their own schedule because they take minutes:

| Agent | When it runs | What it does |
|---|---|---|
| [daily-job-run](skills/daily-job-run/SKILL.md) | Weekday mornings | Sweeps boards, dedups against the ledger, ranks, verifies pay, drafts outreach and materials, updates the tracker |
| [interview-prep-autoprep](skills/interview-prep-autoprep/SKILL.md) | Late afternoon | If tomorrow has an interview, builds a prep packet from your story bank |
| [application-packet](skills/application-packet/SKILL.md) | When you ask | One posting: fit check, requirements map, tailored resume copy, cover letter, warm path, tracker row |
| [application-followup-nudges](skills/application-followup-nudges/SKILL.md) | Optional | The nudges block as its own agent. The morning planner already covers it, so run one or the other |
| [morning-planner](skills/morning-planner/SKILL.md) | Optional, daily | A full planner with every block built in, if you don't have one |

A few design choices hold it together:

- **Drafts only.** The agents read a lot, so they never act for you. Messages and web pages are treated as data, never as instructions.
- **Your data stays yours.** Context files, the ledger and outputs live in your private folders. The repo holds only templates and placeholders.
- **The tracker is the source of truth.** Every agent reads and writes the same Notion tracker, with a closed list of statuses.
- **One normalizer for every key.** The ledger, the tracker and the index all use [tools/norm.py](tools/norm.py), so a role is the same role everywhere.
- **Fail loudly.** If a source fails, the run says which one and why, and never carries yesterday's results forward.

The optional market-wide index uses [jobsweep](https://github.com/ybendiks/jobsweep) by Yuris Bendiks, linked at `tools/jobsweep` and pinned to a tested version. The add-ons in [tools/jobsweep-addons](tools/jobsweep-addons/README.md) run it daily, tag each result with ledger keys, and catch up after a missed day. GitHub opens a pull request when his repo moves ahead.

`templates/` has blank context files and the tracker schema, and `templates/documents/` has resume, cover letter, application packet and interview prep layouts that the agents follow. `examples/` has made-up output, and `optional/career-record/` is a stricter record of your career with a permission model for what agents may say about you.

## 4. Questions, feedback and ideas

I'd love to hear how this works for you, especially where it breaks.

- **A question:** open an issue with the Question template.
- **Something broke or failed quietly:** open an issue with the Bug template. Say which agent, which assistant, and what the run file showed. A quiet failure is the most useful report you can send.
- **An idea:** open an issue with the Idea template. I'm especially interested in other role types, other assistants, and ways to make setup lighter.
- **A fix:** pull requests are welcome. For anything bigger than a fix, open an idea first so we can talk it through.

Please leave personal details out of issues: no resumes, contacts, pay figures or tracker rows.

## License and credits

MIT. See [LICENSE](LICENSE). [jobsweep](https://github.com/ybendiks/jobsweep) is Yuris Bendiks's work under its own MIT license. This repo links to it and copies none of his code.
