# Loot Tracker for Black Desert Online

Compare silver per hour, check crafting profit and review your boss drops. No tracker account required.

**[Download for Windows x64](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker.exe)** · **[Download for Linux x86-64](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker-linux-x86_64)** · [See the dashboard](https://cross-bdo.github.io/loot-tracker-releases/#preview)

## New in [1.0.54](https://github.com/cross-bdo/loot-tracker-releases/releases/tag/v1.0.54)

**Without Agris** now estimates trash per hour correctly when you use Agris Fever for only part of a run, even after reconnecting. Saved runs use the fix automatically. Your pickup history stays intact.

## Also in [1.0.53](https://github.com/cross-bdo/loot-tracker-releases/releases/tag/v1.0.53)

- **World bosses** — Select EU or NA in **Settings → App**. In **Overlay & alerts**, choose a countdown or voice reminders for Morning Light, Mainland or both. The last available schedule works offline.
- **Grinding Insights** — Compare kills per hour at the same spot with the same class. Event kills and event minutes are excluded from your regular pace.
- **Item prices** — Start Black Desert to load names and vendor prices. Loot Tracker skips market lookups for items you can’t sell on the market.

## Get started

Save the download in a writable folder. Open it before or during play to track new activity.

- **Windows** — Double-click `LootTracker.exe`. Windows may warn about an unknown publisher and ask for administrator approval to install or update the recorder.
- **Linux** — Allow execution in file properties or run `chmod +x LootTracker-linux-x86_64`. Open the file and approve the recorder permission. You’ll need Proton or Wine, X11 or XWayland, graphics libraries, `pkexec` and `setcap`. The overlay requires the Omarchy plugin. Voice alerts use `pw-play`, `paplay` or `aplay`.

To update Loot Tracker, open **Settings → App → Software updates**. Choose **Update and restart** between runs or **Update after session** during a run. Leave the tracker open until the session ends. Your history and settings carry over.

## Have a plugin key?

Open **Settings → Plugins → Install with key**. Paste your key, choose **Review plugin** and check the permissions. Confirm with **Install plugin**, **Replace plugin** or **Save key**, whichever appears. Leave **Auto-update** on for checks every six hours. **Check for updates** runs the same check now.

## Privacy and permissions

Loot Tracker reads Black Desert network traffic locally. On Windows, it may briefly read the game screen at startup to check your loot scroll. History and settings stay on your computer. For grinding, the tracker saves the area name without coordinates. It reads item details from your installed game and checks online for prices, boss schedules and updates. Missing details and artwork may come from BDO Codex. You choose whether to upload a session to Garmoth.

Plugins are optional and can access files available to your user account. Install only plugins you trust. Review their requested data in **Settings → Plugins**.

Independent project. Unaffiliated with Pearl Abyss or Garmoth. [Third-party licenses](THIRD-PARTY.md)
