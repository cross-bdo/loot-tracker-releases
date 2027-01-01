# Loot Tracker for Black Desert Online

Compare silver per hour, check crafting profit and review your boss drops. No tracker account required.

**[Download for Windows x64](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker.exe)** · **[Download for Linux x86-64](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker-linux-x86_64)** · [See the dashboard](https://cross-bdo.github.io/loot-tracker-releases/#preview)

## New in [1.0.64](https://github.com/cross-bdo/loot-tracker-releases/releases/tag/v1.0.64)

- Compatible plugins can show combat, objectives and scores again after the game update. If you start recording mid-battle, the scoreboard keeps team totals that Loot Tracker has already seen.
- On Linux, item and monster names refresh more reliably when you run Black Desert through Wine.
- On Windows, an optional live feed stays off unless a separately authorized plugin requests it. Review its permissions in **Settings → Plugins**.

## Also in [1.0.63](https://github.com/cross-bdo/loot-tracker-releases/releases/tag/v1.0.63)

- **Trash/h without Agris** now uses only that run’s drops and loot scroll levels. It removes the assumed +300% bonus from drops boosted by Agris Fever. This works for live and saved runs, even if Agris was on throughout.
- The **Loot scroll is still on** reminder waits until your grind pauses or ends. Resuming your grind or turning off the scroll cancels a pending reminder.
- Item and monster names can refresh after a game update even when some item details are unavailable. Loot Tracker keeps previously verified details where possible.

## Also in [1.0.62](https://github.com/cross-bdo/loot-tracker-releases/releases/tag/v1.0.62)

- **Gathering** shows Mystery Crystal Chest rewards separately from Afuaru loot. Your silver total accounts for the Gold Keys you spent.
- Loot Tracker recognizes more Afuaru encounters and refreshes corrected results while your gathering session is open.
- **Bosses** now includes items collected alongside large silver payouts and the full quantity of stacked Advice of Valks.

## Also in [1.0.61](https://github.com/cross-bdo/loot-tracker-releases/releases/tag/v1.0.61)

- Gathering sessions show minigame attempts and energy spent again.
- Fishing records sales and Trading level changes more reliably.
- Loot tracking has improved during busy fights. Compatible plugins can also follow equipment changes, worker jobs, node investments and housing updates more reliably.

## Also in [1.0.60](https://github.com/cross-bdo/loot-tracker-releases/releases/tag/v1.0.60)

Update to 1.0.60 to receive automatic tracking fixes from a second approved maintainer. Version 1.0.59 skips fixes signed by the new maintainer and keeps its last verified tracking data. No settings changes are needed.

## Also in [1.0.59](https://github.com/cross-bdo/loot-tracker-releases/releases/tag/v1.0.59)

Combat XP tracking works again after the December 31 game update. Open **Live session** to see how much XP you’ve gained and your hourly rate.

Loot Tracker now checks for signed tracking fixes when it connects and every hour after that. It applies them automatically, so some game updates no longer require a new app download. Offline, it uses the latest verified version available on your computer.

## Also in [1.0.58](https://github.com/cross-bdo/loot-tracker-releases/releases/tag/v1.0.58)

After the December 31 Black Desert update, Loot Tracker can again record monster kills, loot, loot scroll changes and Agris spending. This release also updates tracking for fishing, gathering, farming, crafting and storage.

If you start tracking mid-grind, the first Agris cost may be missing. Farming sessions may omit mole events. If a plugin shows outdated workers, nodes or rented houses, switch channels with the tracker running.

## Also in [1.0.57](https://github.com/cross-bdo/loot-tracker-releases/releases/tag/v1.0.57)

When Black Desert refreshes storage for one town, compatible plugins now keep showing items from other towns. If any towns are already missing, start Black Desert with Loot Tracker running to reload the full list.

## Also in [1.0.56](https://github.com/cross-bdo/loot-tracker-releases/releases/tag/v1.0.56)

Loot Tracker checks a signed list of plugin publishers. New approvals take effect without another app update. If a publisher loses permission to provide a plugin, the tracker disables the plugin but keeps it installed with its settings. The dashboard may restart. Offline, the tracker uses the last verified list.

If the publisher is authorized again, open **Settings → Plugins**, review the plugin and turn **Enabled** back on.

Compatible plugins can show worker assignments, nodes and rented houses. Keep Loot Tracker running to record deliveries.

## Also in [1.0.55](https://github.com/cross-bdo/loot-tracker-releases/releases/tag/v1.0.55)

- Market prices refresh after four hours. To check sooner, open **Economy**, select an automatically priced market item and choose **Refresh price**. Order checks run one item per minute. A failed check keeps the previous price.
- With **Settings → Market → Use NPC prices at market floor** enabled, Loot Tracker uses the NPC price when at least 10 units are listed at the minimum price and there are no buy orders. It keeps that value until an order check shows a change.
- Compatible plugins can show Family Dispatch Storage, workers and deliveries, discovered nodes, housing and available contribution points.

## Get started

Save the download in a writable folder. Open it before or during play to track new activity. For the most complete Agris totals, start tracking before your first kill.

- **Windows** — Double-click `LootTracker.exe`. Windows may warn about an unknown publisher and ask for administrator approval to install or update the recorder.
- **Linux** — Allow execution in file properties or run `chmod +x LootTracker-linux-x86_64`. Open the file and approve the recorder permission. You’ll need Proton or Wine, X11 or XWayland, graphics libraries, `pkexec` and `setcap`. The overlay requires the Omarchy plugin. Voice alerts use `pw-play`, `paplay` or `aplay`.

To update Loot Tracker, open **Settings → App → Software updates**. Choose **Update and restart** between runs or **Update after session** during a run. Leave the tracker open until the session ends. Your history and settings carry over.

## Have a plugin key?

Open **Settings → Plugins → Install with key**. Paste your key, choose **Review plugin** and check the permissions. Confirm with **Install plugin**, **Replace plugin** or **Save key**, whichever appears. Leave **Auto-update** on for checks every six hours. **Check for updates** checks the publisher list and available updates now.

## Privacy and permissions

Loot Tracker reads Black Desert network traffic locally. On Windows, it may briefly read the game screen at startup to check your loot scroll. History and settings stay on your computer. For grinding, the tracker saves the area name without coordinates. You choose whether to upload a session to Garmoth.

Loot Tracker reads item details from your installed game. Missing details and artwork may come from BDO Codex. It checks online for prices, boss schedules, app updates, tracking fixes and the plugin publisher list. Checks for tracking fixes and the publisher list send no player details, session data, plugin names or access keys.

Plugins are optional and can access files available to your user account. Install only plugins you trust. Review their requested data in **Settings → Plugins**.

Independent project. Unaffiliated with Pearl Abyss or Garmoth. [Third-party licenses](THIRD-PARTY.md)
