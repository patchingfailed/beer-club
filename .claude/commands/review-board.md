---
description: Run the review board (backend, frontend, tests, chaos) in parallel on the current changes and merge the verdicts.
---

1. Determine the scope: `$ARGUMENTS` if given, otherwise `git diff HEAD` + untracked files.
2. Start the four seats in parallel via the Agent tool (subagent types `review-backend`, `review-frontend`, `review-tests`,
   `review-chaos`), each with a brief naming the scope. Also run the `verify` agent in parallel.
3. Merge: one table, severity-ordered, duplicates collapsed, each row with file:line. Add the verify result on top.
4. Finish with the three most important fixes and which backlog cluster (A–D) they belong to. Do not fix anything unasked.
