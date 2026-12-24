# Loot Tracker

Follow your Black Desert grind, compare silver per hour, review fishing sessions and see which bosses dropped your loot. No tracker account is required.

[See the dashboard and setup guide](https://cross-bdo.github.io/loot-tracker-releases/) · [All releases](https://github.com/cross-bdo/loot-tracker-releases/releases)

## New in [1.0.18](https://github.com/cross-bdo/loot-tracker-releases/releases/tag/v1.0.18)

Open [Fishing](https://cross-bdo.github.io/loot-tracker-releases/#fishing) to see kept fish, separate bonus rewards and XP gained. Select a session for its catch breakdown. Velia appears by name. Other locations may show a region number.

Automatically discarded fish keep the session active without increasing your kept count. Sessions end after four minutes without a catch. Change the timer under **Settings → Automatic sessions**. Changes save automatically.

If a loot scroll is already running, the tracker can identify its level from two timer readings and apply it to earlier drops from the same connection.

## Download

Keep the downloaded file in a folder where you can save changes and open it each time you play.

- **[Windows x64 · 81 MB](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker.exe)** — Double-click `LootTracker.exe`. Windows may show an unknown publisher warning because the app is unsigned. Approve the one-time administrator prompt to install the recorder. The dashboard opens while the recorder connects.
- **[Linux x86-64 · 113 MB](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker-linux-x86_64)** — Allow execution in file properties or run `chmod +x LootTracker-linux-x86_64`. Open the file and approve the recorder permission. Linux may ask again after a recorder update. Use Proton or Wine for Black Desert. You’ll need X11 or XWayland, standard graphics libraries, `pkexec` and `setcap`. Only the overlay requires the separate Omarchy plugin.

## Start tracking

You can open Loot Tracker before starting the game. Your first recognized trash pickup starts a grind session. In **Live session**, follow your pace, XP and Agris or resume the latest stopped run. **Bosses** saves direct drops separately, even outside a grind session. Vell, Garmoth and unrecognized bosses are excluded.

## Update without interrupting a grind

Loot Tracker checks on startup. You can also use **Settings → Software updates**. From 1.0.16 onward, tracking continues while the next update gets ready. A brief restart is still required. Your history and settings carry over.

Choose **Update after session** and leave the tracker open until the session ends. Pausing keeps the update on hold. **Update and restart now** saves your session, but you could miss pickups during reconnection.

## Permissions and privacy

Loot Tracker reads Black Desert network traffic on your computer to detect drops, kills, combat XP and loot conditions. On Windows, it may briefly read the game screen at startup to check the loot-scroll timer. It contacts external services for updates, prices and item information.

History and settings stay on your computer under `%LOCALAPPDATA%\LootTracker` on Windows or `$XDG_DATA_HOME/loot-tracker` on Linux (usually `~/.local/share/loot-tracker`).

## Optional Garmoth uploads

Save your Garmoth API key in **Settings → Garmoth uploads**. In **History**, choose **Upload** beside a supported session and review the items, silver, class, specialization and drop rate. **Upload session** sends the displayed session data and your API key to Garmoth. **Reupload** in completed session details creates a separate entry. Remove the old entry on Garmoth first to avoid duplicates.

Independent project. Unaffiliated with Pearl Abyss or Garmoth. [Third-party licenses](THIRD-PARTY.md)
