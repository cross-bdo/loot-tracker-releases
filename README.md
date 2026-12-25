# Loot Tracker

Compare silver per hour from grinding and gathering in Black Desert, review fish sales and see which bosses dropped your loot. No tracker account is required.

[See the dashboard and setup guide](https://cross-bdo.github.io/loot-tracker-releases/) · [All releases](https://github.com/cross-bdo/loot-tracker-releases/releases)

## New in [1.0.22](https://github.com/cross-bdo/loot-tracker-releases/releases/tag/v1.0.22)

- **[Gathering](https://cross-bdo.github.io/loot-tracker-releases/#gathering)** starts automatically. Follow gathers per hour, energy used, Gathering XP and loot value. Open a session to see your route and any detected minigames or Afuaru encounters. Minigame outcomes are estimates.
- **Grinding** and **Gathering** have separate timelines. Select a date with multiple sessions to see combined active time, hourly rates and total silver.
- In **Settings → Automatic sessions**, adjust each activity separately. Gathering pauses after five idle minutes and ends ten minutes later by default. Previous Grinding timers round up to whole minutes.
- On Windows, open **Settings → Global shortcuts** and press your preferred key combinations to pause or resume and end Grinding or Gathering sessions while playing.

## Explore the dashboard

- **[Overview](https://cross-bdo.github.io/loot-tracker-releases/#preview)** combines grinding, gathering, fishing and boss loot. Compare daily values, set a silver goal and see your top zones.
- **[Grinding](https://cross-bdo.github.io/loot-tracker-releases/#history)** remembers your sort order and columns. Open a completed run and choose **Edit** to correct an item total, split the run or merge it with the next eligible run in that zone. A split estimates XP and unmatched Agris by active time. Edits leave Garmoth uploads unchanged.
- **Insights** compares two runs side by side, separates rare drops from regular earnings and explains which sessions qualify for efficiency progress.
- **Settings → Backups** lets you create and restore local backups. Loot Tracker keeps the last seven daily backups and saves a copy before edits. End all active sessions before restoring. A restore replaces history for all four activities together and leaves your settings unchanged.

## Fishing

[Compare fishing sessions](https://cross-bdo.github.io/loot-tracker-releases/#fishing) by date or turn-in silver. Keep the tracker running when you sell to record payouts and Trading XP. Matched fish count toward their original session. Fish without a recorded catch go into a separate **Turn-in** session, excluded from hourly rates. Use **Fishing → Insights** to compare origins and species.

1. Open a session and choose **Turn-in areas**. Velia is recognized automatically. For other origins, you may need to select the area yourself.
2. Compare distance bonuses and select **Set default** beside a destination. Each fishing area can have its own default.
3. Set your Trading level in **Settings → Fishing bargain** to include a successful bargain. Open **Sale details** in a session to adjust the average freshness or enter your payout if the tracker missed the sale.

Fishing sessions end after 30 minutes without a catch by default. Change the timer under **Settings → Automatic sessions**. Automatically discarded fish keep the session active without increasing the kept count. Bonus items are listed separately from trade fish.

## Download

Keep the downloaded file in a folder where you can save changes and open it each time you play.

- **[Windows x64 · 81 MB](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker.exe)** — Double-click `LootTracker.exe`. Windows may show an unknown publisher warning because the app is unsigned. Approve the one-time administrator prompt to install the recorder. The dashboard opens while the recorder connects.
- **[Linux x86-64 · 113 MB](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker-linux-x86_64)** — Allow execution in file properties or run `chmod +x LootTracker-linux-x86_64`. Open the file and approve the recorder permission. Linux may ask again after a recorder update. Use Proton or Wine for Black Desert. You’ll need X11 or XWayland, standard graphics libraries, `pkexec` and `setcap`. Only the overlay requires the separate Omarchy plugin.

## Start tracking

You can open Loot Tracker before starting the game. Your first recognized trash pickup starts Grinding. Your first recognized gather starts Gathering. **Live session** shows the current activity or lets you resume your last stopped Grinding or Gathering session. **Bosses** saves recognized boss rewards separately, even outside a grind session. Vell, Garmoth and unrecognized bosses are excluded.

## Update Loot Tracker

Loot Tracker checks on startup. You can also use **Settings → Software updates**. From 1.0.16 onward, tracking continues while the next update gets ready. A brief restart is still required. Your history and settings carry over.

Choose **Update after session** and leave the tracker open until the session ends. Pausing keeps the update on hold. **Update and restart now** saves your session, but you could miss pickups during reconnection.

## Permissions and privacy

Loot Tracker reads Black Desert network traffic on your computer to detect drops, gather locations, energy use, catches, fish sales, kills, XP and loot conditions. On Windows, it may briefly read the game screen at startup to check the loot-scroll timer. It contacts external services for updates, prices and item information.

History and settings stay on your computer under `%LOCALAPPDATA%\LootTracker` on Windows or `$XDG_DATA_HOME/loot-tracker` on Linux (usually `~/.local/share/loot-tracker`).

## Optional Garmoth uploads

Save your Garmoth API key in **Settings → Garmoth uploads**. In **Grinding**, choose **Upload** beside a supported session and review the items, silver, class, specialization and drop rate. **Upload session** sends the displayed session data and your API key to Garmoth. **Reupload** in completed session details creates a separate entry. Remove the old entry on Garmoth first to avoid duplicates.

Independent project. Unaffiliated with Pearl Abyss or Garmoth. [Third-party licenses](THIRD-PARTY.md)
