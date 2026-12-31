"""Read the locally cached publisher list without creating a tracker profile."""
import os, sys
from pathlib import Path

if sys.platform == "win32":
    DATA = Path(os.environ["LOCALAPPDATA"]) / "LootTracker"
else:
    DATA = Path(os.environ.get("XDG_DATA_HOME") or Path.home()/".local/share") / "loot-tracker"
