# Why we open-sourced the job search agents instead of building a startup

December 1, 2026

## The decision

We are not building a hosted job search product to compete with LinkedIn, Jack & Jill or Happenstance. Instead, the agents that ran a real senior job search are released as code anyone can fork and run in their own assistant.

The reason is timing and ownership. By December 2026, LinkedIn ships most of what we planned to sell, and it owns the professional graph that the rest depends on. The one edge that survives is narrow, unproven, and only becomes a moat with outcome data we do not have. One test on the founder's own search closes the question; its results go at the end of this memo.

## What we set out to build

The plan was a candidate-paid agent for senior tech leaders. It would find live roles that fit on level and pay, name the person at each company who saw the candidate's work, and draft the ask. The candidate would decide and send everything.

What exists today is a working single-user system:

- **Scheduled agents:** a daily job-board sweep with ranking and tailored drafts, a morning planner, follow-up nudges for stale applications, and next-day interview prep. An on-demand application packet builder was added when the code was released.
- **About 80 operating rules** learned from real failures: pagination caps that hid 98% of a board, silent zero-row responses, dedup keys broken by reworded reposts, level and pay misread from titles.
- **A career record prototype:** a schema for roles, accomplishments and people, with a sensitivity and permission model, plus a story bank intake.

The agents draft only. They never apply, send or message anyone.

## What changed: LinkedIn shipped the core

Two of our claimed edges are gone, one is real but unproven, and the rest are convenience. During 2026 LinkedIn launched AI job search in plain language, job match, AI people search ("Who can refer me to" a company) and a job tracker that shows who in your network can help. Jack & Jill raised a $40M Series A in September 2026 for an employer-paid candidate agent.

| Edge we claimed | Verdict | Why |
| --- | --- | --- |
| Warm paths from your own network | Gone | LinkedIn's people search and job tracker answer "who can refer me" from the live graph; Happenstance does it free; LinkedIn's export loses connections' current company and title in December 2026 |
| Pooled coworker overlap between users | Gone | LinkedIn already holds every member's work history and can compute overlap for everyone |
| People who actually saw your work, confirmed by you and backed by mail and calendar | Real, unproven | LinkedIn knows who shared an employer, not who sat in your reviews; mail and calendar show that, and LinkedIn cannot read them |
| Roles you would miss, with level and pay decoded | Weak until tested | LinkedIn's AI search removed the keyword gap; company-only postings and level reading may remain |
| Your facts first, with source and date | Real against Happenstance, weak against LinkedIn | LinkedIn's data is what members state today |
| Career record and story bank | Convenience | General assistants and LinkedIn Premium already draft resumes and letters |
| One loop from role to ask to prep | Convenience | A buyer cannot see the difference in one session |
| Runs inside your own assistant | Real for now | If LinkedIn ships an official MCP server, any assistant gets this without us |

What survives is the right person, not just a connection, for a role LinkedIn did not show you. LinkedIn has not announced an MCP server, but its developer site shows a new "Develop with MCP" entry with no public documentation.

## Moats: one candidate, not yet built

The only plausible durable moat is proprietary data, and it does not exist yet. Scored against a 0 to 100 ranking of moat durability under AI and YC's seven moats for AI startups, every other moat is either weak or belongs to LinkedIn.

| Moat (durability under AI) | Where we stand | Why |
| --- | --- | --- |
| Proprietary data (80) | Best candidate, not built | Candidate-confirmed records of who saw their work, plus outcomes of asks sent outside LinkedIn; it needs real users, consent and volume |
| Cornered resource (90) | None | The scarce resource is the professional graph, and LinkedIn holds it |
| Network effects (45) | None | LinkedIn already has both sides' work histories |
| Economies of scale (45) | Not yet | LinkedIn and Indeed already hold postings at scale |
| Distribution and brand (55) | None | LinkedIn owns the audience; Jack & Jill has a funded head start |
| Switching costs (25) | Short-lived | A successful user leaves when the search ends, and the record is exportable by design |
| Speed (20) | Weak | A part-time founder cannot outrun funded teams on breadth |
| Process know-how (10) | Some | About 80 rules, but they are weeks old and general models absorb this kind of procedure |
| Counter-positioning (0) | Weak | "Works only for the candidate" is a reason to choose, not a barrier; anyone can say it |

The data moat builds only with real users and real outcomes. Raising money and building a hosted app to collect it would mean racing a platform that already owns the graph.

## The risks that decide it

The first two risks decide whether there is a product at all, and neither had good odds by December 2026.

| Risk | Why it matters | Where it stood |
| --- | --- | --- |
| A strong assistant plus LinkedIn and Happenstance is good enough | Then the product is convenience, not a different result | LinkedIn now covers warm paths and plain-language job search |
| Network data is too thin for people the founder does not know | Vouch coverage collapses outside the founder's own history | Untested; the export change removes current employers |
| Senior job seekers will not pay | Many are between jobs, and good free tools exist | Untested; the founder doubted first-session value would justify paying |
| Founder labor does not fall | It stays a service, priced like one | Untested |
| A funded competitor or platform adds this | LinkedIn, Jack & Jill or the assistants themselves | Already happening |

An investor critique in November 2026 made the same point from the other side: nothing yet showed better results than a well set-up general assistant, or payment from independent customers.

## What we are doing instead

The agents go out as open-source code that a job seeker runs in their own assistant, with their own mail, calendar and tracker. That keeps the one real advantage, private signals LinkedIn cannot read, in the user's hands, with no hosted service, no pooled data and no fundraising.

- **What is in the repo:** the agents, templates for every personal context file, the operating rules and their changelog, and this memo.
- **What is not:** anyone's resume, contacts, pay figures, story bank, tracker rows or LinkedIn export. Every personal value is a placeholder the forker fills in.
- **Who it is for:** a senior candidate comfortable setting up scheduled tasks and connectors, who wants an agent that drafts and never sends.
- **What it shows:** a real agentic system, built and hardened on a live search, with the failures that shaped it written down.

## What would change our mind

One test on the founder's own search, against LinkedIn's own tools, closes the question. The founder is the best case for these agents, since they were built on the founder's data. If LinkedIn ties them here, it will beat them for strangers.

- **Scope:** five target companies, with criteria written down before any arm runs.
- **Arm L, LinkedIn native:** AI job search, job match, AI people search and the job tracker's network suggestions.
- **Arm A, do-it-yourself:** a general assistant with web search and one fixed prompt, plus Happenstance.
- **Arm O, ours:** the agents and career record, with a person proposed for each role.
- **Rating:** every role and person from the three arms merged, unlabeled and shuffled, then rated by the founder. Hard checks cover posting liveness, level and pay against the employer's page, and the person's current employer.

| Edge | Measured as | Pass line (set before results) |
| --- | --- | --- |
| Roles you would miss | Roles rated new, fitting and actionable that Arm L did not return | At least 3 across five companies |
| Right person | Roles where the named person saw the founder's work and was not in Arm L's top five | At least 3 |
| Mail and calendar signal | Confirmed people found only in mail or calendar | At least 1 |
| Level and pay reading | Roles where an arm got level or pay wrong | Ours wrong on none |
| Accuracy | Dead postings and wrong current employers | Ours at zero |

If ours clears both the roles and right-person lines, the edge is real for one user, and a small outside test would come next. If only the right-person line clears, it is a vouch layer on top of LinkedIn, not a company. If neither clears, the open-source release is the end state.

## Own-search test results

Not run yet. This section gets filled once the test is done, with counts only, no company or person names.

| Edge | Pass line | Arm O (ours) | Arm L (LinkedIn) | Arm A (DIY) | Cleared? |
| --- | --- | --- | --- | --- | --- |
| Roles you would miss | At least 3 | | | | |
| Right person | At least 3 | | | | |
| Mail and calendar signal | At least 1 | | | | |
| Level and pay reading | Ours wrong on none | | | | |
| Accuracy | Ours at zero | | | | |

**Conclusion:** to be written after the test.

**Date run:** to be added.

## Sources

External pages were read on December 1, 2026.

- [LinkedIn, Jan 7, 2026: AI job search and job match](https://news.linkedin.com/2026/LinkedIn-Research-Talent-2026)
- [LinkedIn, Jan 26, 2026: job tracker with network help](https://news.linkedin.com/2026/Professional_Edge_Skills_Verified)
- [TechCrunch, Nov 13, 2025: AI people search](https://techcrunch.com/2025/11/13/linkedin-adds-ai-powered-search-to-help-users-find-people)
- [Computerworld, Nov 26, 2025: LinkedIn's AI job search features](https://www.computerworld.com/article/4096076/how-linkedin-is-using-ai-to-improve-its-job-search-features.html)
- [LinkedIn developer site](https://developer.linkedin.com/)
- [The Next Web, Sep 15, 2026: Jack & Jill Series A](https://thenextweb.com/news/jack-and-jill-40m-series-a)
- [SiliconANGLE, Sep 16, 2026: Jack & Jill raise](https://siliconangle.com/2026/09/16/jack-jill-raises-40m-to-change-the-face-of-job-hunting-with-ai-agents/)
- Moat frameworks: a moat durability ranking, and "YC 7 Moats for AI Startups" by Guillermo Flor.
