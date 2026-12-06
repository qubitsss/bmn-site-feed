# Handover: moving the BMN site feed to Sahr's accounts

This is the script for moving the automation from Enoch's accounts to BMN's own. Nothing here has to happen until BMN is ready. Until then it runs from Enoch's accounts.

## What the system is
1. **This GitHub repo** holds `feed.json` (the events and news the website shows), the saved images in `img/`, and the instructions Claude follows (`RUNBOOK.md`).
2. **A scheduled task in Claude** runs three times a day. It reads BMN's newest Instagram posts through Apify, updates `feed.json`, and emails a report to info@blackmuslimsnow.org.
3. **A GitHub Action** (`.github/workflows/images.yml`) saves each event image into `img/` so the site never depends on Instagram's temporary links.
4. **The Squarespace site** has code blocks that read `feed.json` and draw the Events and News sections. The source for those blocks is in `widget/`.

## What BMN needs
- A GitHub account (free).
- A Claude account on a plan with scheduled tasks and connectors.
- An Apify account (the free plan's monthly credit covers this; a run costs a few cents).
- Optional: Gmail connected to Claude, so the report can be emailed.

## Steps
1. **Transfer the repo.** In GitHub: this repo → Settings → General → Danger Zone → Transfer ownership → Sahr's GitHub username. Sahr accepts the email GitHub sends.
2. **Update the site's code blocks.** The repo's address changes with its owner. In each file under `widget/`, the line `var REPO = "qubitsss/bmn-site-feed";` becomes `var REPO = "<new-owner>/bmn-site-feed";`. Paste the updated code into the matching Squarespace code blocks (the blocks are listed in `widget/README.md`). Check the site shows events and news afterwards.
3. **Connect Sahr's Claude.** In Claude: connect GitHub and allow this repo; connect Apify (log into Sahr's Apify account); connect Gmail if the report should be emailed.
4. **Create the scheduled task in Sahr's Claude.** Ask Claude: "Create a scheduled task that runs at 7:47 AM, 1:47 PM and 7:47 PM New York time with this prompt:" and paste the prompt from `SCHEDULED-TASK-PROMPT.md`, with the repo owner changed.
5. **Turn off Enoch's scheduled task** so the two do not both run.
6. **Watch the first two reports** to confirm everything works.

## Running costs (check current prices before relying on these)
- Apify: about 12 results per run at the pay-per-result rate, three runs a day.
- Claude: the scheduled runs count against the plan's usage. A smaller, cheaper model is enough for these runs.
- GitHub: free for a public repo.

## If something breaks
- **Events posted on Instagram are not on the site:** check the latest report in `reports/`, then that `feed.json` lists the event. Check the repo is public and `feed.json` is valid.
- **An event has no image:** open the repo's Actions tab and look at the latest "Save feed images" run.
- **No reports arriving:** check the scheduled task still exists and its connectors are still connected.
- **A wrong item is on the site:** edit `feed.json` on GitHub (pencil icon), delete the item, commit. The site updates within about five minutes.
