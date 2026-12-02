# What you need to run these agents

These are instructions, not a program. They need an AI assistant that can run them on a schedule, reach your accounts and keep files between runs. They were built and run every day on Claude, using its scheduled tasks, connectors and Claude in Chrome. Other setups below are untested.

## What your assistant must be able to do

| Capability | Needed for | Without it |
|---|---|---|
| **Run a task on a schedule** (daily, at a set time) | Daily job run, interview prep, morning planner | Run them by hand each morning |
| **Connect to Gmail, Google Calendar and Notion**, reading and writing (drafts only for mail) | Everything: the tracker, alerts, interview detection, follow-up drafts | Not workable |
| **Read and write files in a private folder that persists between runs** | Context files, the dedup ledger, run files, prep packets | Every run starts from zero and repeats roles |
| **Drive a browser while you're signed in** (optional) | LinkedIn matches and contacts, browser-only careers sites | Weaker daily search and warm paths |
| **Run a short Python script** (optional) | The market-wide index in [market-index.md](market-index.md) | Use the free board sweep only |
| **A model that's reliable at tool calling, with room for long runs** | A daily run reads dozens of postings and writes many files | Runs stop partway or skip steps quietly |

Usage matters more than features: a full daily run plus prep and planner runs is a heavy daily load. A free tier won't carry it. Pick a paid tier that includes scheduled tasks, connectors and browser use, and watch whether runs finish before you size up or down.

## Claude

Use the Claude app with scheduled tasks, connectors for Gmail, Google Calendar and Notion, file access to your context folder, and Claude in Chrome for LinkedIn. Check that your plan includes each of these; plans change, so this page doesn't name one. Each `SKILL.md` here is written to drop straight into a Claude scheduled task.

## ChatGPT

Untested. As of December 2026, OpenAI's help center says:
- Scheduled tasks are on Free, Go, Plus, Pro, Business, Enterprise and Edu, with 5 active tasks on Plus and 15 on Pro. Free runs at most once a day, and hourly or exact-time schedules need a paid plan.
- Scheduled tasks can use supported apps such as Gmail when they're available to your account, and they pause for your approval before write actions.

A third-party write-up says custom MCP connectors (for Notion, or your own tools) need developer mode on Plus or Pro, or a workspace that allows it. Check OpenAI's current plan page before you rely on any of this. You'll likely need to split the daily run into smaller tasks to fit the task limit.

## Open-source or local models

Untested. You need an agent runner that supports MCP servers and runs on a schedule. Goose is one example: an open-source agent host that runs MCP extensions and local models. Pair it with MCP servers for Gmail, Calendar and Notion, a folder on disk, and cron or a similar scheduler.

The risk is the model. A write-up on running Goose with small local models found a smaller model that failed to drive MCP tools at all, and noted the failure can be silent: a confident answer with no tool call behind it. Test each step with a capable model first, and check the run file shows real tool results before you trust a smaller one.

## Sources

- [Tasks in ChatGPT (OpenAI Help Center)](https://help.openai.com/en/articles/10291617-tasks-in-chatgpt)
- [ChatGPT MCP servers (Carly)](https://www.usecarly.com/blog/chatgpt-mcp-servers/)
- [Can MCP help a small local model shine? Hands-on with Goose (Agentic AI Foundation)](https://aaif.io/blog/can-mcp-help-a-small-local-model-shine-hands-on-with-goose)
