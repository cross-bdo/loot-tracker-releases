# Loot Tracker for Black Desert Online

Compare silver per hour, check crafting profit and review your boss drops. No tracker account required.

**[Download for Windows x64](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker.exe)** · **[Download for Linux x86-64](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker-linux-x86_64)** · [See the dashboard](https://cross-bdo.github.io/loot-tracker-releases/#preview)

## New in [1.0.51](https://github.com/cross-bdo/loot-tracker-releases/releases/tag/v1.0.51)

- **Insights** compares kills per minute across runs at the same spot with the same class. It leaves out known events and highlights a slow stretch to review.
- **Loot scroll alerts** warn you when you collect trash with your scroll off. The on-screen warning and voice alert start enabled. Adjust them separately in **Settings → Loot scroll off**.
- **Fishing** now records Silver Beltfish and shows more catch locations for fish you sell, including Family Dispatch fish. Estimated origins are marked.
- **Crafting** shows profit compared with selling your materials after tax. When all prices are known, you can also see profit if you bought the materials at full price. The overlay counts boxes as you pack them for Imperial delivery.

## Get started

Save the download in a writable folder. Open it before or during play to track new activity.

- **Windows** — Double-click `LootTracker.exe`. Windows may warn about an unknown publisher and ask for administrator approval to install or update the recorder.
- **Linux** — Allow execution in file properties or run `chmod +x LootTracker-linux-x86_64`. Open the file and approve the recorder permission. You’ll need Proton or Wine, X11 or XWayland, graphics libraries, `pkexec` and `setcap`. The overlay requires the Omarchy plugin. Voice alerts use `pw-play`, `paplay` or `aplay`.

To update Loot Tracker, open **Settings → Software updates**. Choose **Update and restart** between runs or **Update after session** during a run. Your history and settings carry over.

## Have a plugin key?

Open **Settings → Plugins → Install with key**. Paste your key, choose **Review plugin** and check the permissions. Confirm with **Install plugin**, **Replace plugin** or **Save key**, whichever appears. Leave **Auto-update** on for checks every six hours. **Check for updates** runs the same check now.

## Privacy and permissions

Loot Tracker reads Black Desert network traffic locally. On Windows, it may briefly read the game screen at startup to check your loot scroll. History and settings stay on your computer. The app checks online for prices, item information and updates. You choose whether to upload a session to Garmoth.

Plugins are optional and can access files available to your user account. Install only plugins you trust. Review their requested data in **Settings → Plugins**.

Independent project. Unaffiliated with Pearl Abyss or Garmoth. [Third-party licenses](THIRD-PARTY.md)
