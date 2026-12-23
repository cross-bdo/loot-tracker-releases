# Loot Tracker

Personal Black Desert grind history, loot, silver and event analysis.

[Visit the Loot Tracker website](https://cross-bdo.github.io/loot-tracker-releases/) for downloads, a dashboard preview and setup instructions.

## Download

- [Windows x64 · LootTracker.exe](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker.exe) — save in a writable folder and double-click. Windows asks for approval to start the capture helper. This build has no Windows publisher certificate.
- [Linux x86-64 · LootTracker-linux-x86_64](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker-linux-x86_64) — save locally, allow execution in file properties or run `chmod +x LootTracker-linux-x86_64`, then open it. Built on Ubuntu 24.04. A graphical desktop with X11 or XWayland, standard graphics libraries, pkexec and setcap are needed. Approve capture for the recorder on first use. The Omarchy bar plugin is separate.

[All versions and release notes](https://github.com/cross-bdo/loot-tracker-releases/releases). No Python, Go or Qt development kit is needed.

## Using the app

Open the game and run Loot Tracker. A recognized trash pickup starts tracking. Use **Settings → Software updates** to check for a release. Stop your session before choosing **Update and restart**. The app verifies the signed version manifest and file hash before replacing itself.

History and preferences stay on your computer under `%LOCALAPPDATA%\LootTracker` or `$XDG_DATA_HOME/loot-tracker` (normally `~/.local/share/loot-tracker`). The recorder processes game traffic locally. Raw diagnostic logging is disabled by default. Item metadata and pricing lookups use external services.

Optional **History → completed session → Garmoth…** lets you review supported drops, exclusions and silver before submitting. Only click **Upload session** if you want to send the displayed session data and your API key to Garmoth. The integration uses a community-documented endpoint and may change. It is independent of Garmoth and Pearl Abyss.

## Runtime components

These builds use dynamically loaded [Qt 6.9.3](https://download.qt.io/archive/qt/6.9/6.9.3/single/) libraries ([LGPLv3](https://www.gnu.org/licenses/lgpl-3.0.html), [GPLv3](https://www.gnu.org/licenses/gpl-3.0.html)), [Python](https://docs.python.org/3/license.html), [PyInstaller](https://pyinstaller.org/en/stable/license.html), [NumPy](https://numpy.org/doc/stable/license.html), [Pillow](https://pillow.readthedocs.io/en/stable/about.html#license), [cryptography](https://cryptography.io/en/latest/), [MSS](https://github.com/BoboTiG/python-mss) and platform-specific dependencies. Their respective licenses apply.

