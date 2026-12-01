# Life admin register

The morning planner reads this file every day and updates the dated columns. It never deletes rows or rewrites your Notes. Add a row for anything that recurs or has a deadline: bills, renewals, filings, claims, appointments.

- **Lead time:** how many days before Next due the planner starts reminding you.
- **Source:** who sends the notice (an email sender or domain), or PAPER if it arrives by mail only. PAPER rows are reminded on schedule even with no email.
- **Amount due status:** unknown, due, paid, autopay.

| Item | Category | Frequency | Next due | Lead time (days) | Source | Amount due status | Last seen | Notes |
|---|---|---|---|---|---|---|---|---|
| Example: electricity bill | Utility | Monthly | 2027-01-15 | 5 | billing@example-utility.com | unknown | | |
| Example: car registration | DMV | Yearly | 2027-06-30 | 45 | PAPER | due | | |
| Example: open insurance claim | Claim | One-off | | 7 | claims@example-insurer.com | | | Flag if waiting on me 7+ days |
