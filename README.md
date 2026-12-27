# Loot Tracker

Compare silver per hour from grinding, gathering and farming in Black Desert, review fish sales and see which bosses dropped your loot. No tracker account is required.

[See the dashboard and setup guide](https://cross-bdo.github.io/loot-tracker-releases/) · [All releases](https://github.com/cross-bdo/loot-tracker-releases/releases)

## New in [1.0.31](https://github.com/cross-bdo/loot-tracker-releases/releases/tag/v1.0.31)

Loot Tracker now accepts plugins signed by more trusted publishers. Update Loot Tracker before installing a plugin from a newly approved publisher. Your existing signed plugins keep working.

Open **Settings → Plugins → Install plugin**, select the file for your platform and choose **Restart now** when you’re ready. Review [plugin access](#permissions-and-privacy) before installing.

## Explore the dashboard

- **[Processing, Alchemy and Cooking](https://cross-bdo.github.io/loot-tracker-releases/#crafting)** show each session’s output, material costs, profit and XP. An asterisk flags incomplete values.
- **Turn-ins** lists Imperial boxes, payouts and seals. When the tracker knows the box contents, it compares the payout with their after-tax market value.
- **Quests** lists rewards by time. Their value counts toward Overview earnings and stays separate from your grind and crafting totals.
- **[Bosses](https://cross-bdo.github.io/loot-tracker-releases/#bosses)** and **[Fishing](https://cross-bdo.github.io/loot-tracker-releases/#fishing)** group sessions by date. Select a date to see its totals. Boss loot includes currency rewards and Advice of Valks.
- **Loot valuation** accounts for NPC exchanges. Market prices come directly from Pearl Abyss, with cached values available during maintenance.

- **[Farming](https://cross-bdo.github.io/loot-tracker-releases/#farming)** shows crops bred and harvested, Farming XP as a percentage of a level, mole encounters and their rewards.
- **[Fishing](https://cross-bdo.github.io/loot-tracker-releases/#fishing)** stays open across breaks. Sell fish or choose **Finish session** to close it. Tracking also covers fish caught by hand and sales from both inventory and the fish tank.
- **[Live session](https://cross-bdo.github.io/loot-tracker-releases/#live)** shows totals with hourly rates underneath. If you used Agris, compare your trash per hour with an estimate without Agris. See your Agris usage under **Loot conditions**.

- **[Overview](https://cross-bdo.github.io/loot-tracker-releases/#preview)** combines grinding, gathering, farming, crafting, fishing, quests and boss loot. Compare daily values, set a silver goal and see your top zones.
- **[Grinding](https://cross-bdo.github.io/loot-tracker-releases/#history)** remembers your sort order and columns. Open a completed run and choose **Edit** to correct an item total, split the run or merge it with the next eligible run in that zone. A split estimates XP and unmatched Agris by active time. Edits leave Garmoth uploads unchanged.
- **[Gathering](https://cross-bdo.github.io/loot-tracker-releases/#gathering)** shows your route, gathers per hour, energy used, Gathering XP and loot value. See estimated minigame outcomes and Afuaru encounters beside the route.
- **Insights** compares two runs side by side, separates rare drops from regular earnings and explains which sessions qualify for efficiency progress.
- **Settings → Backups** lets you create and restore local backups. Loot Tracker keeps the last seven daily backups and saves a copy before edits. End all active sessions before restoring. A restore replaces history for all activities together and leaves your settings unchanged.

## Fishing

[Compare fishing sessions](https://cross-bdo.github.io/loot-tracker-releases/#fishing) by date or turn-in silver. Keep the tracker running when you sell to record payouts and Trading XP. Matched fish count toward their original session. Fish without a recorded catch go into a separate **Turn-in** session, excluded from hourly rates. Use **Fishing → Insights** to compare origins and species.

1. Open a session and choose **Turn-in areas**. Velia is recognized automatically. For other origins, you may need to select the area yourself.
2. Compare distance bonuses and select **Set default** beside a destination. Each fishing area can have its own default.
3. Set your Trading level in **Settings → Fishing bargain** to include a successful bargain. Open **Sale details** in a session to adjust the average freshness or enter your payout if the tracker missed the sale.

Duration counts recorded fishing time. Sessions without timing data show a dash and stay out of hourly rates. Automatically discarded fish do not increase the kept count. Bonus items are listed separately from trade fish.

## Download

Keep the downloaded file in a folder where you can save changes and open it each time you play.

- **[Windows x64 · 82.8 MB](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker.exe)** — Double-click `LootTracker.exe`. Windows may show an unknown publisher warning because the app is unsigned. Approve the administrator prompt to install or update the recorder. The dashboard opens while the recorder connects.
- **[Linux x86-64 · 113 MB](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker-linux-x86_64)** — Allow execution in file properties or run `chmod +x LootTracker-linux-x86_64`. Open the file and approve the recorder permission. Linux may ask again after a recorder update. Use Proton or Wine for Black Desert. You’ll need X11 or XWayland, standard graphics libraries, `pkexec` and `setcap`. Only the overlay requires the separate Omarchy plugin.

## Start tracking

Already playing? You can start tracking without switching characters or signing in again. A personal inventory change, such as a loot pickup, or matching character updates can identify your active character before your next XP gain. Recognition may take longer while you’re idle.

Open Loot Tracker before starting the game or while you’re playing. It records new activity from the time it connects. Your first recognized trash pickup starts Grinding. Your first recognized gather starts Gathering. Breeding or harvesting a crop starts Farming. **Live session** shows the current activity or lets you resume your last stopped Grinding, Gathering, Farming or crafting session. **Bosses** saves recognized boss rewards separately, even outside a grind session. Vell, Garmoth and unrecognized bosses are excluded.

Under **Settings → Automatic sessions**, adjust the Grinding timers separately from the shared Gathering, Farming and crafting timers. These activities pause after five idle minutes and end ten minutes later by default. On Windows, use **Settings → Global shortcuts** to assign keys for pausing, resuming and ending these sessions during play.

## Update Loot Tracker

Loot Tracker checks on startup. You can also use **Settings → Software updates**. From 1.0.16 onward, tracking continues while the next update gets ready. A brief restart is still required. Your history and settings carry over.

Choose **Update after session** and leave the tracker open until the session ends. Pausing keeps the update on hold. **Update and restart now** saves your session, but you could miss pickups during reconnection.

## Permissions and privacy

Loot Tracker reads Black Desert network traffic on your computer to detect drops, crafting batches, quest rewards, gather locations, energy use, catches, fish sales, kills, XP and loot conditions. On Windows, it may briefly read the game screen at startup to check the loot-scroll timer. It contacts external services for updates, prices and item information.

History and settings stay on your computer under `%LOCALAPPDATA%\LootTracker` on Windows or `$XDG_DATA_HOME/loot-tracker` on Linux (usually `~/.local/share/loot-tracker`).

Plugins are optional. Only install signed plugins you trust. They run with your computer account’s access to files, regardless of which recorder data they request. Restart Loot Tracker to apply changes.

Open **Settings → Plugins** and hover over **Event access** to see the data each plugin requests. Automatic plugin updates cannot change these permissions. Plugins with membership access can refresh guild information during play.

Town storage balances are tracked only while an enabled plugin requests them. To clear those balances, disable every plugin with **Storage access** and restart Loot Tracker. Your crafting and session history stay intact.

## Optional Garmoth uploads

Save your Garmoth API key in **Settings → Garmoth uploads**. In **Grinding**, choose **Upload** beside a supported session and review the items, silver, class, specialization and drop rate. **Upload session** sends the displayed session data and your API key to Garmoth. **Reupload** in completed session details creates a separate entry. Remove the old entry on Garmoth first to avoid duplicates.

Independent project. Unaffiliated with Pearl Abyss or Garmoth. [Third-party licenses](THIRD-PARTY.md)
