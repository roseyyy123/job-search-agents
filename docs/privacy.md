# Privacy: what never goes in a fork

Your fork holds instructions and blank templates. Your search lives somewhere else.

**Keep outside the repo** (a private folder your assistant can read):
- Filled-in context files: about-me, current-focus, work-preferences, writing-voice, search-queries, interview story bank.
- The dedup ledger and index, and your Greenhouse token list (it reveals your target companies).
- Resumes, cover letters, packets, run files and morning planners.
- API keys and tokens for any job index you add.
- Data exports from LinkedIn or anywhere else. They hold other people's names and messages.
- Names of recruiters, referrers, interviewers and hiring managers.
- Pay figures: your targets, offers and past pay.
- Anything an employer would consider confidential, including internal project names and numbers from your story bank.

The `.gitignore` covers the common file names, but it can't know your folder layout. Before you push:

1. Set your commit email to your GitHub noreply address (`git config user.email`), so commits don't publish your inbox.
2. Search the tree for your name, email, employers, dollar figures and document IDs.
3. Run a secret scanner over the tree and the history.
4. Read the diff yourself.
