# Loot Tracker

Track Black Desert grind sessions, boss drops, combat XP, silver and zone events.

[Visit the Loot Tracker website](https://cross-bdo.github.io/loot-tracker-releases/) for downloads, sample Live session and Bosses screens, and setup instructions.

## Download

- [Windows x64 · LootTracker.exe](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker.exe) — save in a writable folder and double-click. Approve the one-time installation of the recorder service. This build has no Windows publisher certificate.
- [Linux x86-64 · LootTracker-linux-x86_64](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker-linux-x86_64) — save locally, allow execution in file properties or run `chmod +x LootTracker-linux-x86_64`, then open it. Built on Ubuntu 24.04 for Black Desert under Proton or Wine. A graphical desktop with X11 or XWayland, standard graphics libraries, pkexec and setcap are needed. Approve capture on first use and when prompted after a recorder update. The Linux overlay requires the separate Omarchy plugin.

[All versions and release notes](https://github.com/cross-bdo/loot-tracker-releases/releases). No Python, Go or Qt development kit is needed.

## Using the app

You can open Loot Tracker before starting the game. A recognized trash pickup starts a grind session. In **Live session**, follow your pace or resume the latest stopped run. **Bosses** records direct loot from recognized bosses separately, even outside a grind session. Vell, Garmoth and unknown bosses are excluded.

The app checks for updates on startup. You can also use **Settings → Software updates**. During a run, choose **Update after session** and leave the tracker open until the session ends. **Update and restart now** saves your session, but you could miss pickups during reconnection. The updater verifies the signed version manifest and file hash before replacing the app.

History and preferences stay on your computer under `%LOCALAPPDATA%\LootTracker` or `$XDG_DATA_HOME/loot-tracker` (normally `~/.local/share/loot-tracker`). The recorder processes game traffic locally. Raw diagnostic logging is disabled by default. Item metadata and pricing lookups use external services.

For optional Garmoth uploads, save your API key in **Settings → Garmoth uploads**. In **History**, select **Upload** beside a supported session. Review the items, silver, class, specialization and drop rate. Only click **Upload session** if you want to send the displayed session data and your API key to Garmoth. **Reupload** in completed session details creates a separate entry on Garmoth. The integration uses a community-documented endpoint and may change. It is independent of Garmoth and Pearl Abyss.

## Runtime components

These builds use dynamically loaded [Qt 6.9.3](https://download.qt.io/archive/qt/6.9/6.9.3/single/) libraries ([LGPLv3](https://www.gnu.org/licenses/lgpl-3.0.html), [GPLv3](https://www.gnu.org/licenses/gpl-3.0.html)), [Python](https://docs.python.org/3/license.html), [PyInstaller](https://pyinstaller.org/en/stable/license.html), [NumPy](https://numpy.org/doc/stable/license.html), [Pillow](https://pillow.readthedocs.io/en/stable/about.html#license), [cryptography](https://cryptography.io/en/latest/), [MSS](https://github.com/BoboTiG/python-mss) and platform-specific dependencies. Their respective licenses apply.

