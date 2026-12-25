# Loot Tracker

Follow your Black Desert grind, compare silver per hour, review fishing sessions and see which bosses dropped your loot. No tracker account is required.

[See the dashboard and setup guide](https://cross-bdo.github.io/loot-tracker-releases/) · [All releases](https://github.com/cross-bdo/loot-tracker-releases/releases)

## New in [1.0.21](https://github.com/cross-bdo/loot-tracker-releases/releases/tag/v1.0.21)

- Keep Loot Tracker running when you sell fish to record actual payouts. Sell a mixed inventory and each matched fish counts toward its original session.
- Fish without a recorded catch appear in a separate **Turn-in** session. The sale time is used as an approximate catch time and excluded from hourly rates.
- Session details show your Trading rank and measured Trading XP gains. When the game reports a new rank during a fish sale, your saved rank updates automatically.
- Compare 120 turn-in destinations. Saved Seoul routes now use Yukjo Street.

## Explore the dashboard

- **[Overview](https://cross-bdo.github.io/loot-tracker-releases/#preview)** combines grinding, fishing and boss loot. Compare daily values, set a silver goal and see your top zones.
- **[History](https://cross-bdo.github.io/loot-tracker-releases/#history)** remembers your sort order and columns. Open a completed run and choose **Edit** to correct an item total, split the run or merge it with the next eligible run in that zone. A split estimates XP and unmatched Agris by active time. Edits leave Garmoth uploads unchanged.
- **Insights** compares two runs side by side, separates rare drops from regular earnings and explains which sessions qualify for efficiency progress.
- **Settings → Backups** lets you create and restore local backups. Loot Tracker keeps the last seven daily backups and saves a copy before edits. Wait until grinding and fishing have ended to restore all grind, boss and fishing history together. Your settings stay unchanged.

## Fishing

[Compare fishing sessions](https://cross-bdo.github.io/loot-tracker-releases/#fishing) by turn-in silver. Use **Fishing → Insights** to compare origins and species.

1. Open a session and choose **Turn-in areas**. Velia is recognized automatically. For other origins, you may need to select the area yourself.
2. Compare distance bonuses and select **Set default** beside a destination. Each fishing area can have its own default.
3. Set your Trading level in **Settings → Fishing bargain** to include a successful bargain. Open **Sale details** in a session to adjust the average freshness or enter your payout if the tracker missed the sale.

Fishing sessions end after 30 minutes without a catch by default. Change the timer under **Settings → Automatic sessions**. Automatically discarded fish keep the session active without increasing the kept count. Bonus items are listed separately from trade fish.

## Download

Keep the downloaded file in a folder where you can save changes and open it each time you play.

- **[Windows x64 · 81 MB](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker.exe)** — Double-click `LootTracker.exe`. Windows may show an unknown publisher warning because the app is unsigned. Approve the one-time administrator prompt to install the recorder. The dashboard opens while the recorder connects.
- **[Linux x86-64 · 113 MB](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker-linux-x86_64)** — Allow execution in file properties or run `chmod +x LootTracker-linux-x86_64`. Open the file and approve the recorder permission. Linux may ask again after a recorder update. Use Proton or Wine for Black Desert. You’ll need X11 or XWayland, standard graphics libraries, `pkexec` and `setcap`. Only the overlay requires the separate Omarchy plugin.

## Start tracking

You can open Loot Tracker before starting the game. Your first recognized trash pickup starts a grind session. In **Live session**, follow your pace, XP and Agris or resume the latest stopped run. **Bosses** saves recognized boss rewards separately, even outside a grind session. Vell, Garmoth and unrecognized bosses are excluded.

## Update Loot Tracker

Loot Tracker checks on startup. You can also use **Settings → Software updates**. From 1.0.16 onward, tracking continues while the next update gets ready. A brief restart is still required. Your history and settings carry over.

Choose **Update after session** and leave the tracker open until the session ends. Pausing keeps the update on hold. **Update and restart now** saves your session, but you could miss pickups during reconnection.

## Permissions and privacy

Loot Tracker reads Black Desert network traffic on your computer to detect drops, catches, fish sales, Trading progress, kills, combat XP and loot conditions. On Windows, it may briefly read the game screen at startup to check the loot-scroll timer. It contacts external services for updates, prices and item information.

History and settings stay on your computer under `%LOCALAPPDATA%\LootTracker` on Windows or `$XDG_DATA_HOME/loot-tracker` on Linux (usually `~/.local/share/loot-tracker`).

## Optional Garmoth uploads

Save your Garmoth API key in **Settings → Garmoth uploads**. In **History**, choose **Upload** beside a supported session and review the items, silver, class, specialization and drop rate. **Upload session** sends the displayed session data and your API key to Garmoth. **Reupload** in completed session details creates a separate entry. Remove the old entry on Garmoth first to avoid duplicates.

Independent project. Unaffiliated with Pearl Abyss or Garmoth. [Third-party licenses](THIRD-PARTY.md)
