# bmn-site-feed

Keeps blackmuslimsnow.org in step with Black Muslims Now's Instagram, so nobody has to post twice.

- `feed.json`: the upcoming events and news items the website shows. The site reads this file directly.
- `img/`: saved copies of event images.
- `RUNBOOK.md`: what Claude does on each scheduled run.
- `SCHEDULED-TASK-PROMPT.md`: the prompt and schedule for that task.
- `widget/`: the code inside the website's Squarespace code blocks.
- `HANDOVER.md`: how to move all of this to BMN's own accounts.
- `reports/`: one short report per run that changed something.

To take something off the site by hand: edit `feed.json` here on GitHub, remove the item, commit. The site follows within about five minutes.
