# Getting started: what makes these agents work well

The instructions in this repo are only as good as what your assistant can see. The same daily run gives generic results to someone who connected nothing, and sharp, well-targeted results to someone who connected their accounts and handed over their career history. This page covers what to connect and what to add, in order of payoff.

First make sure your assistant can run these at all: see [what you need to run it](what-you-need-to-run-it.md). New to all of this? Start with the [getting-started intake](../templates/getting-started-intake.md). It takes about 20 minutes and fills in most of your context files for you.

## Required: without these, the core doesn't work

| Give your assistant | What it unlocks |
|---|---|
| **Your email inbox** (Gmail or similar) | Job alerts to mine for roles, recruiter and interviewer threads, replies you owe, and follow-up drafts. The daily run catches roles from alerts that no board sweep would find, and nudges check your sent mail before saying anyone owes you a reply. |
| **Your calendar** | Interview detection for prep packets, and a real picture of your day for the planner. Interviews often get booked the same afternoon, so prep depends on seeing it. |
| **A tracker** (a Notion database from [tracker-schema.md](../templates/tracker-schema.md)) | One place where every role lives, so nothing is surfaced twice and closed roles stay closed. |
| **A private folder for your context files** | Who you are, what you want, how you write. Every agent reads it. |

## Strongly recommended: the big jumps in quality

**An active LinkedIn session in a browser your assistant can drive** (for example, Claude in Chrome while you're signed in). This is the single biggest improvement to the daily search. It gives the run your personalized "jobs where you'd be a top applicant" view, lets it see who you know at each company, and lets it read recruiter messages you'd otherwise have to forward. LinkedIn doesn't offer this through a public API, so a signed-in browser is the way in. The agents only read; they never send, connect or apply.

**Your daily to-do list** (a Notion tasks database, or whatever your planner already reads). Follow-ups and prep land next to the rest of your day instead of in a separate place you'll forget to check.

**Your LinkedIn connections, one of two ways:**
- **Download your connections file** (LinkedIn Settings, Data privacy, Get a copy of your data) and keep it in your private context folder so the agent can match names to target companies. Note: from December 2026 the export no longer includes connections' current company or title, so the file tells the agent who you know, not where they are now.
- **Or keep the browser session open** so the agent can look people up live. This is the more current of the two, and the two together work best: the file for who you know, the live session for where they are today.

Either one improves warm-path suggestions ("who at this company has seen your work") and interviewer research before a prep packet.

## Enrich: what makes resumes and prep sound like you

The more of your career the agent can read, the less it invents and the more specific your materials get. Add anything that tells your story:

- **Older resumes**, every version you have. They hold scope, numbers and projects your current one dropped.
- **An interview story bank** (STAR stories), or the notes and prep from past interviews if you don't have one yet. The [story intake questions](../optional/career-record/story-intake.md) help you build one fast.
- **Talks, presentations and writing** you've done. Good for "tell me about a time you influenced" and for proving expertise.
- **Performance reviews and peer feedback** that describe what you accomplished. These are often the best record of impact in someone else's words.
- **People who know your work**: two or three from each past job who saw it closely and would refer you, with how they know you and what they saw. This is what turns a connection list into real warm paths. Record whether you're comfortable asking each one.
- **Your writing**: a few emails or messages you've sent, so drafts sound like you.

## Keep it private

Everything above stays in your private context folder or your assistant's memory, never in your fork. Three cautions:

- **Your connections file is other people's data.** It's fine for your own agent to read; never publish it or paste it anywhere public.
- **Performance reviews and old prep can hold an employer's confidential information.** Let the agent use them to understand your accomplishments, but don't let it quote internal project names, unreleased numbers or anything marked confidential in materials you send out. The [career record schema](../optional/career-record/schema.md) has a permission model for exactly this.
- **People you list as references haven't agreed to anything yet.** The agents draft asks; you decide whether to send them.

See [privacy.md](privacy.md) for the full list of what never goes in a fork.

## A quick self-check

| You've connected | Expect |
|---|---|
| Email, calendar, tracker only | Solid follow-ups and prep; daily search limited to boards you name |
| Plus a LinkedIn session | Noticeably better job matches and real warm paths |
| Plus career history and references | Resumes, cover letters and prep that sound like you and cite real results |
