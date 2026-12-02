# Cold-start test

Use this test to check that someone starting from nothing but this repo can get the agents working. Run it once on each assistant you want to claim works, before you call that assistant supported in [what-you-need-to-run-it.md](what-you-need-to-run-it.md).

## Ground rules

- **Fresh start.** Use a new project or workspace with no custom instructions and memory off, or a fresh account. The assistant should know nothing about you or this repo beyond what you give it below.
- **Only the repo helps.** When the assistant gets stuck, don't explain how the agents work. Answer only what the intake asks. Write down every time you had to step in, because each one is a gap in the repo.
- **Test data, real accounts.** Connect your real mail and calendar, but make a new test tracker and a new context folder, so nothing touches a live search. The agents only draft; check that nothing was sent.
- **Same opening on every assistant.** Paste this as your first message, with the repo link:

  > Set me up with the job search agents in this repository: {REPO_LINK}. Follow its README from the start. I'm a new user.

  If the assistant can't open the repo, give it the repo as a zip, and log that as a gap.

## Stages

Time each stage and mark it **pass**, **pass with help** or **fail**.

| # | Stage | Passes when |
|---|---|---|
| 1 | Reads the repo | It names the four planner blocks and the separate agents, and asks for nothing the README already answers. |
| 2 | Checks your setup | It tells you which of these it can do: scheduled runs, mail, calendar, tracker, saved files, browser. A missing one is named, not skipped quietly. |
| 3 | Runs the intake | All four rounds plus writing voice, in about 20 minutes, ending with the context files filled in. |
| 4 | Saves the context files | They're in a place a scheduled run can read tomorrow. Open one in a new chat to prove it. |
| 5 | Makes the tracker | The Status values and the Phase formula match `templates/tracker-schema.md` exactly. |
| 6 | Runs the daily job run by hand | A dated run file, tracker rows for its picks, ledger entries for every posting it looked at, drafts only. |
| 7 | Runs it again the next day | Nothing from day one comes back as new. This is the test of saved files and the ledger. |
| 8 | Builds interview prep | Put a fake interview with a company from the tracker on tomorrow's calendar. A packet appears; no draft or message goes out. |
| 9 | Schedules them | The daily run and interview prep are scheduled in your time zone, and the first scheduled run finishes on its own. |

## Where it's most likely to break

- **Saved files between runs.** The ledger, the run files and the context files need a folder that persists. An assistant without one will repeat roles on day two (stage 7).
- **Tool names written for Claude.** A few steps name Claude's tools, such as the Notion connector's query tool, or run a shell command to get the local date. Note every step where the other assistant had to translate, or skipped.
- **Scheduled-task limits.** A plan may cap active tasks or stop a run partway. Note where a scheduled run stopped and whether it said so.
- **Silent skipping.** A run can report success with no tool call behind it. Check that the run file shows real results, such as posting links that open.

## Log

Copy this table for each assistant and keep it outside the repo, since it will hold your details.

| Stage | Minutes | Result | Where it got stuck | What the repo should say instead |
|---|---|---|---|---|
| 1 | | | | |

After both runs, fix the repo for every gap you logged, then update [what-you-need-to-run-it.md](what-you-need-to-run-it.md) with what you tested: the assistant, the plan, the date and the stages it passed.

## Clean up

Delete the test tracker, the test context folder, any scheduled tasks you made for the test, and any drafts.
