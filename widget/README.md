# Squarespace code blocks

Each file here is the full contents of one Code block on blackmuslimsnow.org. To change one, edit the file, then paste it over the block's contents in the Squarespace editor and save the page.

| File | Page | Where on the page |
|---|---|---|
| `home-advocacy-block.html` | Home (currently the draft at `/home-1`) | Second section: News, timeline, civic power. The script at the end replaces the three News cards with the newest `news` items from `feed.json`. |
| `events-block.html` | Upcoming Events | Lists `events` from `feed.json`. With no events the section hides itself (it stays visible in the editor). |
| `advocacy-photos-block.html` | Advocacy & Impact | "What showing up looks like" photo section. Static; does not read the feed. |

`var REPO = "qubitsss/bmn-site-feed";` appears once in each script that reads the feed. Change it if the repo moves to another owner.

The `section[data-section-id="6b15b72d0800ad2cdfa3a040"]` rules at the top of `home-advocacy-block.html` belong to the section that holds that block on the draft homepage. If the block is ever pasted into a different section, replace that ID with the new section's ID.
