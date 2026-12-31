# Build and sign a Loot Tracker plugin on Windows

Use [Loot Tracker 1.0.56 or newer](https://github.com/cross-bdo/loot-tracker-releases/releases/latest/download/LootTracker.exe). You can build and preview without publisher approval. Installing your plugin requires a signature from a publisher approved for your plugin ID.

## Get the files

Install Git for Windows and open PowerShell in a folder where you keep projects. Run these commands once. They download the public plugin development folder without requiring access to the tracker source.

```powershell
git clone --depth 1 --filter=blob:none --sparse https://github.com/cross-bdo/loot-tracker-releases.git loot-plugin
cd loot-plugin
git sparse-checkout set plugin-development
cd plugin-development
```

Copy this folder into your own project before editing the example. Keep the directory layout intact.

## Get ready

- This folder includes the SDK, Hello example and all six signing files. Keep `sign_plugin.py`, `plugin_host.py`, `plugin_registry.py`, `plugin_key.py`, `app_paths.py` and `publishers.json` together in the folder containing this README.
- Install Visual Studio 2022 with Desktop development with C++, CMake 3.21 or newer, a Windows SDK, Qt 6.9.3 MSVC 2022 x64 with Core, QML, Quick, Quick Controls and QML tools, and Python 3.11 or newer.
- Open Developer PowerShell for VS 2022 in the folder containing this README. Set the Qt path to match your installation.

```powershell
$qt = 'C:\Qt\6.9.3\msvc2022_64'
$env:Path = "$qt\bin;$env:Path"
python -m pip install cryptography
qml examples/hello-plugin/Preview.qml
```

Click the counter to check the UI. Close the preview when done. The preview runs QML directly. It does not load the native DLL or access live tracker data.

## Make your own plugin

Choose a unique ID such as `garden-tools`. Start with a lowercase letter, use lowercase letters, digits and hyphens only, and keep it within 48 characters.

Keep the example folder and filenames for the commands below. Replace `hello-plugin` with your ID in the example's `CMakeLists.txt` and `hello.cpp`, including the CMake target, resource prefix and QML URL. Change the sidebar title in `hello.cpp`. Edit `Hello.qml` to build your page. Keep the SDK interface ID unchanged. Embed your assets using `qt_add_resources`. Use supported tracker data and the normal recorder only.

```powershell
cmake -S examples/hello-plugin -B build/hello -G "Visual Studio 17 2022" -A x64 "-DCMAKE_PREFIX_PATH=$qt"
cmake --build build/hello --config Release
```

The example ID above produces `build\hello\Release\garden-tools.dll`.

## Get publisher approval once

If your key already covers this plugin ID, skip to [Sign, install and update](#sign-install-and-update). If you need another ID, request it for your existing public key. For a new publisher, paste this whole block in PowerShell. These commands create a dedicated folder and stop if it already exists. Keep the folder private and outside repositories and synced storage.

```powershell
@'
from pathlib import Path
import hashlib
from cryptography.hazmat.primitives import serialization as s
from cryptography.hazmat.primitives.asymmetric import rsa

folder = Path.home() / ".loot-plugin-publisher"
folder.mkdir(mode=0o700, exist_ok=False)
key = rsa.generate_private_key(public_exponent=65537, key_size=3072)
with (folder / "plugins.pem").open("xb") as f:
    f.write(key.private_bytes(s.Encoding.PEM, s.PrivateFormat.PKCS8, s.NoEncryption()))
public = key.public_key()
fmt = s.PublicFormat.SubjectPublicKeyInfo
(folder / "plugins.pub.pem").write_bytes(public.public_bytes(s.Encoding.PEM, fmt))
print("Public key file", folder / "plugins.pub.pem")
print("SHA-256", hashlib.sha256(public.public_bytes(s.Encoding.DER, fmt)).hexdigest())
'@ | python -
```

Provide the tracker maintainer with **only the public file `plugins.pub.pem`**, your chosen public publisher name and requested plugin ID. Confirm the printed fingerprint separately, for example on a call. Never share `plugins.pem`. After the maintainer confirms your approval in the [signed publisher registry](https://raw.githubusercontent.com/cross-bdo/loot-tracker-releases/main/publishers.json), you can sign your own builds and updates without sending source or binaries for signing.

## Sign, install and update

Substitute your approved ID and existing private key path where needed. Run from the folder containing this README with internet access for the registry check. Signing happens locally. Your private key and DLL stay on your machine.

```powershell
$key = Join-Path $HOME '.loot-plugin-publisher\plugins.pem'
python sign_plugin.py build/hello/Release/garden-tools.dll --key "$key" --version 1.0.0
```

Open **Settings → Plugins → Install from file** and choose `build\hello\Release\garden-tools.ltplugin`. Open the new sidebar page and test it. Only install plugins you trust. Native plugins run with your Windows account's permissions.

For updates, keep the same ID, rebuild, increase the version to e.g. `1.0.1`, sign again and install the new package. Share just the signed `.ltplugin` with users. If a publisher loses authorization, the affected plugin stays installed but disabled. After authorization returns, explicitly enable it in Settings.

## Troubleshooting

- If PowerShell cannot find `qml`, check the Qt path and install the QML tools for the same MSVC kit.
- If signing reports that the publisher is not authorized, check the exact DLL name, your signing key and the approved ID. The signer downloads the current public list automatically. Keep the included signed list intact.
- Build Windows and Linux modules separately. Use the same ID for both. The Windows build above produces a Windows-only package.
