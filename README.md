<a id="top"></a>

<div align="center">

![Linux Tweaks](https://raw.githubusercontent.com/tolgaerok/linuxtweaks/main/FUN/FUN_IMAGES/1744722407588.png)

# 🫟 LinuxTweaks 2027

**My one app for keeping Fedora, Solus, AerynOS, Aurora and Bluefin up to date and running well.**

[![Fedora](https://img.shields.io/badge/Version-9.1.14-51A2DA?label=Fedora%2044%2B&logo=fedora&logoColor=white)](#-fedora)
[![Solus](https://img.shields.io/badge/Solus-9.1.14-5294E2?label=Solus%204.9&logo=solus&logoColor=white)](#-solus)
[![AerynOS](https://img.shields.io/badge/AerynOS-3.0.12-b48ead?label=AerynOS&logoColor=white)](#-aerynos)
[![Aurora and Bluefin](https://img.shields.io/badge/Aurora-1.10-8A63D2?label=Aurora%20%2F%20Bluefin&logo=linux&logoColor=white)](#-aurora-and-bluefin)
[![KDE Plasma](https://img.shields.io/badge/KDE_Plasma-6-1D99F3?logo=kde&logoColor=white)](https://kde.org/plasma-desktop)
[![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)](https://www.python.org)
[![PyQt5](https://img.shields.io/badge/PyQt5-GUI-41CD52?logo=qt&logoColor=white)](https://www.riverbankcomputing.com/software/pyqt)
[![Bash](https://img.shields.io/badge/Bash-scripts-4EAA25?logo=gnubash&logoColor=white)](https://www.gnu.org/software/bash)

[![RPM](https://img.shields.io/badge/RPM-GPG_signed-2e3440?logo=gnuprivacyguard&logoColor=white)](#-fedora)
[![eopkg](https://img.shields.io/badge/eopkg-GPG_signed-2e3440?logo=gnuprivacyguard&logoColor=white)](#-solus)
[![tarball](https://img.shields.io/badge/tarball-GPG_signed-2e3440?logo=gnuprivacyguard&logoColor=white)](#-aurora-and-bluefin)
[![License](https://img.shields.io/badge/License-GPL--3.0--or--later-blue)](https://github.com/tolgaerok/linuxtweaks/blob/main/LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen)](https://github.com/tolgaerok/linuxtweaks)
[![Last commit](https://img.shields.io/github/last-commit/tolgaerok/linuxtweaks)](https://github.com/tolgaerok/linuxtweaks/commits/main)
[![Stars](https://img.shields.io/github/stars/tolgaerok/linuxtweaks?style=flat)](https://github.com/tolgaerok/linuxtweaks/stargazers)

[What it does](#what-it-does) · [Install](#installation) · [📖 The wiki](docs/Home.md) · [Troubleshooting](docs/troubleshooting.md)

</div>

---

It started as my update manager, because I was sick of hunting through different tools to check for updates. DNF here, Flatpak there. Then my tweak scripts moved in, one tab each. Now it's one place for all of it, and it just works.

It runs on (KDE): **Fedora workstation**, **Aurora/Silverblue**, **AerynOS** and on **Solus**. Same app, same tabs, same look. Underneath, Fedora gets dnf and an RPM, Solus gets eopkg and a proper Solus package built with solbuild. Where the two distros do things differently, the app does it their way.. AerynOS has its own build too, and there's one for [Aurora and Bluefin](docs/aurora.md).

<div align="center">

<img width="770" alt="LinuxTweaks window" src="https://github.com/user-attachments/assets/2d4c4c51-4c46-4382-baf3-30906675f62b" />

<img width="730" alt="Updates" src="https://github.com/user-attachments/assets/dae91ae8-89c4-4a63-9461-bad671bbfde3" />

<img width="980" alt="Tray icons, light and dark" src="https://github.com/user-attachments/assets/542c928b-db3f-4867-81d0-3b4f2f231d55" />

</div>

<details>
<summary><b>More screenshots</b></summary>
<br>

<img width="890" alt="image" src="https://github.com/user-attachments/assets/2c017dfe-a325-4901-931b-455c6fca0b82" />
<img width="852" alt="image" src="https://github.com/user-attachments/assets/220a035d-e202-4ea0-a31b-b830f8cf27ad" />
<img width="389" alt="image" src="https://github.com/user-attachments/assets/3fa4476d-7c39-40ab-a5ea-73a6a03fb755" />
<img width="1909" alt="image" src="https://github.com/user-attachments/assets/a6050385-cdc3-478c-94af-7b40fd16c85b" />
<img width="1165" alt="image" src="https://github.com/user-attachments/assets/e2b0f145-09a5-45af-bc42-025f2af7c991" />

</details>

## What it does

**LinuxTweaks** sits in your system tray. Left click it for the window. The tabs are a menu down the left side, in cards: Updates and Health on top, then System, Hardware and Software. The update count shows next to Updates. Long notes sit behind a little **i**, point at it to read them, and **✨ Recommended** at the top looks at your PC, shows what I'd change with the old and new value, and Undo puts it back. The little **Fedora**, **Solus** or **AerynOS** tag next to the name tells you which build you've got, it's in About and the new version popup too.

| Tab | In short |
|---|---|
| 🫟 **[Updates](docs/updates.md)** | DNF (Fedora) or eopkg (Solus) and Flatpak in one place, security fixes marked, installs when you say so |
| 💽 **[Drives](docs/drives.md)** | I/O scheduler and read-ahead per drive, kept after a reboot, and which OS is on each one |
| 🧠 **[Memory](docs/memory.md)** | zram, swappiness, a few desktop tweaks and Browser in RAM, explained in plain words |
| 🌐 **[Network](docs/network.md)** | BBR, bigger buffers, CAKE, Wi-Fi power saving, IPv6, network shares, DNS |
| 🐧 **[Kernels](docs/kernels.md)** | Pick the default kernel, remove old ones safely |
| 🎮 **[GPU](docs/gpu.md)** | Fedora: where the NVIDIA driver comes from, the right branch for your card, and the tweaks Solus ships. All 3 with NVIDIA: the VRAM limit |
| 📦 **[Boxes](docs/boxes.md)** | Fedora, Debian or Arch in a box with distrobox. On Fedora, LumineCapture for screenshots with OCR too |
| ❄️ **[Nix](docs/nix.md)** | The Nix package manager next to yours: install a program for good, or try it without installing |
| 🧩 **[Extras](docs/extras.md)** | Fixes and apps for one job each. WPS Office's crashing cloud helper, samba sharing, a package list backup (greys out drivers for a GPU you haven't got and brings your repos back), Dolphin search, after suspend, shut down faster, WordCraft and virt-manager on all three, and on Solus LumineCapture, MEGAsync and eopkg 6 |
| 🩺 **[Health](docs/health.md)** | A quick look over the whole PC, drive health too, with a fix button where there is one, and a report you can send |

🌀 **On Solus and want eopkg 6 before stable gets it?** Extras has a card for it, Try swaps just eopkg for unstable's one, Back puts 5 back. [How it works](docs/extras.md#-eopkg-6)

### What it doesn't do

- **No sudo rules, no passwordless root.** Checks run as you. Every change that needs root asks for your password first, through a small helper that only does that one job and checks everything it's handed
- **Nothing changes by itself.** Every tab shows your PC as it is. A tweak only happens when you flip it
- **Nothing leaves your PC without asking.** The only thing that ever does is the usage hello above, and only after you said yes
- **Signed.** Every RPM and every eopkg is signed with my LinuxTweaks key, and the app checks that before it installs a new version of itself

## Installation

### 👍 One line, any distro

Fedora, Solus, AerynOS, Aurora or Bluefin, it's the same line:

```bash
curl -fsSL https://raw.githubusercontent.com/tolgaerok/linuxtweaks/main/LINUXTWEAKS/POST-INSTALL/install-linuxtweaks.sh | bash
```

It looks at `/etc/os-release` to see what you're on, grabs the newest LinuxTweaks for it from my GitHub, checks it's signed with my key (`F75286EAE1540626`) and installs it with one password. Not signed by me, it stops. Already got it? It updates it, or takes it off. Everything comes from GitHub, and it never updates the rest of your system.

On a desktop that already has PyQt it opens a window in the LinuxTweaks look. A fresh Fedora or Solus might not have PyQt till LinuxTweaks brings it in, then it does the same steps in the terminal.

| Option | What it does |
|---|---|
| `--check` | Downloads the newest one and checks it's mine, installs nothing |
| `--terminal` | The terminal steps, even on a desktop |

Put the option after `bash -s --`, for example `curl -fsSL …/install-linuxtweaks.sh | bash -s -- --check`.

Rather do it by hand? Pick yours: [🎩 Fedora](#-fedora) · [🌀 Solus](#-solus) · [🪨 AerynOS](#-aerynos) · [🌅 Aurora and Bluefin](#-aurora-and-bluefin)

### 🎩 Fedora

The [one line](#-one-line-any-distro) does it for you. By hand, this finds the newest signed RPM in my GitHub folder, downloads the real file, shows you it's an RPM and installs it:

```bash
url=$(curl -fsSL "https://api.github.com/repos/tolgaerok/linuxtweaks/contents/LINUXTWEAKS/RPM/linuxtweaks-updater%20v7x" | grep -o '"download_url": *"[^"]*\.rpm"' | cut -d'"' -f4 | sort -V | tail -1) && curl -fLO "$url" && file linuxtweaks-updater-*.rpm && sudo dnf install ./linuxtweaks-updater-*.rpm
```

`file` should say `RPM v3.0 bin linuxtweaks-updater-…` before dnf starts.

> [!WARNING]
> **Don't save it from the GitHub page.** Right click → Save, or a `github.com/…/blob/…` link, gets you the web page with an `.rpm` name, and dnf says `not a rpm`. In the browser use the **Download raw file** button on the file's page instead. A broken one says `HTML document` when you run `file` on it, delete it and download it again.

**Use a terminal, not Yum Extender.** Yumex crashes with `Transaction has to be resolved first` when something's wrong, and hides the real reason. `sudo dnf install` tells you.

**Had my old repo before?** If `/etc/yum.repos.d/linuxtweaks.repo` is there and can't reach my server, dnf won't install anything at all. Take it out first:

```bash
sudo rm -f /etc/yum.repos.d/linuxtweaks.repo /etc/yum.repos.d/linuxtweaks-io.repo
```

LinuxTweaks updates itself from **About → Check for LinuxTweaks updates** (from 8.2.0 on). It finds the newest version on my GitHub, downloads it, checks it's signed with my key, the key comes with the app, and installs it with one password box. A download that isn't signed by me never gets installed. Your other updates work as normal.

When a new one's out you get a popup in the LinuxTweaks look with what's new right on it, once per version, within a few minutes of it going up. **See what's new** opens About with Install ready, **Later** leaves it till you go looking.

#### Coming from an older name?

dnf-updater, linuxtweaks-dnf-updater, LinuxTweaks 6.x and LinuxTweaks-IO are all this app under old names. A normal update swaps you over, or run the [one line](#-one-line-any-distro).

<details>
<summary><b>What the old versions left behind</b></summary>
<br>

**LinuxTweaks-IO**, my I/O scheduler app, is the 💽 Drives tab now. The update removes the old app for you. Your scheduler picks stay, it's the same rules file, only the old window and its tray icon go.

The older updater versions left stuff behind, like old sudo rules in `/etc/sudoers.d` that handed out root without a password. Everyone's long past those versions now, so the installer doesn't go looking any more. Still on one? Look in `/etc/sudoers.d` for a `dnf-updater` or `.rpmsave` file and delete it.

Still got my old `/etc/yum.repos.d/linuxtweaks.repo`? Take it out as above, the [one line](#-one-line-any-distro) and About keep you up to date from GitHub.

</details>

### 🌀 Solus

LinuxTweaks for Solus isn't in the Solus repo, it's a signed eopkg in my GitHub folder. It's built the Solus way, with `package.yml` and solbuild, to the [Solus packaging practices](https://help.getsol.us/docs/packaging/packaging-practices). The [one line](#-one-line-any-distro) does it for you. By hand, this finds the newest one, downloads it with its signature, checks the signature against my key and only then installs it:

```bash
cd /tmp && url=$(curl -fsSL "https://api.github.com/repos/tolgaerok/linuxtweaks/contents/LINUXTWEAKS/EOPKG/SOLUS" | grep -o '"download_url": *"[^"]*\.eopkg"' | cut -d'"' -f4 | sort -V | tail -1) && curl -fLO "$url" && curl -fLO "$url.asc" && curl -fsSLo linuxtweaks-key.gpg https://raw.githubusercontent.com/tolgaerok/linuxtweaks/main/LINUXTWEAKS/KEYS/linuxtweaks-key.gpg && gpgv --keyring ./linuxtweaks-key.gpg linuxtweaks-updater-*.eopkg.asc linuxtweaks-updater-*.eopkg && sudo eopkg it ./linuxtweaks-updater-*.eopkg
```

`Good signature from "Tolga Erok (LinuxTweaks RPM Signing)"` means it's mine and nobody changed it. Anything else and it stops before installing. Then start it:

```bash
linuxtweaks-updater
```

From then on it starts by itself when you log in. New versions come from **About → Check for LinuxTweaks updates**: it finds the newest eopkg in my GitHub folder, checks its signature against the key that comes with the app, and installs it with one password box. One that isn't signed by me never gets installed. A new one pops up once in the LinuxTweaks look with what's new on it, within a few minutes of it going up.

The NVIDIA driver, codecs and the rest of your system stay the Solus way: from the Solus repo, and apps from outside through Flatpak, as [Solus recommends](https://help.getsol.us/docs/user/software/third-party/).

### 🪨 AerynOS

LinuxTweaks for AerynOS is a signed `.stone` in my GitHub folder, built with boulder from a `stone.yaml` like the [AerynOS recipes](https://github.com/AerynOS/recipes). The folder's a moss repo too, so moss installs it and pulls in what it needs.

The [one line](#-one-line-any-distro) asks if you want the volatile repo too, then adds mine and installs it. Or by hand:

```bash
sudo moss repo add linuxtweaks https://raw.githubusercontent.com/tolgaerok/linuxtweaks/main/LINUXTWEAKS/STONE/AERYNOS/stone.index -p 10 -c linuxtweaks
sudo moss install linuxtweaks-updater    # moss 0.26.10 and up: sudo moss pkg add linuxtweaks-updater
```

Every `.stone` has a `.asc` next to it, signed with the same key as the RPMs. New versions come from **About → Check for LinuxTweaks updates**, same as Solus, and one that isn't signed by me never gets installed. Old LinuxTweaks builds stay on your pc in `/var/lib/linuxtweaks-updater/repo-old`, so moss can still read and go back to your older states after an update.

### 🌅 Aurora and Bluefin

Image based, so there's no package. It's a signed tarball, the app goes in your home folder and the root helpers in `/var/usrlocal`. The [one line](#-one-line-any-distro) does it. If something's missing from your image it gets layered, then you reboot and run the line again. Bluefin hasn't been tried on a real box yet. More on the [wiki page](docs/aurora.md). Fedora Silverblue, Kinoite and COSMIC Atomic take the same build, not tried on a real box yet.

### 📋 Installed? Uninstall? What's new?

| | Fedora | Solus | Aurora and Bluefin |
|---|---|---|---|
| **Is it installed?** | `dnf info linuxtweaks-updater`, or run the [one line](#-one-line-any-distro), it says what's on here | `eopkg info linuxtweaks-updater`, or the one line | Run the one line, it says what's on here |
| **Which build?** | A blue **Fedora** tag next to the name | A blue **Solus** tag next to the name | A blue tag next to the name, **Aurora**, **Bluefin**, **Silverblue**, **Kinoite** or **COSMIC** |
| **Uninstall** | **About → Uninstall…**, or `sudo dnf remove linuxtweaks-updater` | **About → Uninstall…**, it clears your settings first | **About → Uninstall…** |
| **Changelog** | **What's new**, or `rpm -q --changelog linuxtweaks-updater` | **What's new**, or `less /usr/share/doc/linuxtweaks-updater/CHANGELOG` | **What's new** |

Uninstalling takes the app, its timers, the menu launcher and its settings. Your installed packages stay as they are, and so do the tweaks you made. They're your system settings, not part of the app. To undo one by hand, see [Undo a tweak](docs/troubleshooting.md#undo-a-tweak).

## 📖 The wiki

Everything else, one page per tab, with what's different on each distro and what I read to build it:

- [🫟 Updates](docs/updates.md) · [💽 Drives](docs/drives.md) · [🧠 Memory](docs/memory.md) · [🌐 Network](docs/network.md) · [🐧 Kernels](docs/kernels.md) · [🎮 GPU](docs/gpu.md) · [📦 Boxes](docs/boxes.md) · [❄️ Nix](docs/nix.md) · [🧩 Extras](docs/extras.md) · [🩺 Health](docs/health.md) · [📊 Usage sharing](docs/usage-sharing.md) · [⚙️ Under the hood](docs/under-the-hood.md) · [🛠️ Troubleshooting](docs/troubleshooting.md)
- Each distro's own stuff: [🎩 Fedora](docs/fedora.md) · [🌀 Solus](docs/solus.md) · [🪨 AerynOS](docs/aerynos.md) · [🌅 Aurora and Bluefin](docs/aurora.md)

## Built for

| | |
|---|---|
| **OS** | Fedora 44+, Solus 4.9, AerynOS, Aurora and Bluefin |
| **Packages** | RPM (dnf), eopkg (built with solbuild) and stone (built with boulder) |
| **Desktop** | KDE Plasma 6 |
| **Language** | Python (PyQt5) and Bash |
| **Init** | systemd |

## Author

**Tolga Erok**
Hamilton Hill, Perth, Western Australia
📧 kingtolga@gmail.com
🐙 [My other GitHub repos](https://github.com/tolgaerok)

### Other repositories

<div align="center">
  <table>
    <tr>
      <td align="center">
        <a href="https://github.com/tolgaerok/fedora-tolga">
          <img src="https://flathub.org/img/distro/fedora.svg" alt="Fedora" width="160">
          <br>Fedora
        </a>
      </td>
      <td align="center">
        <a href="https://github.com/tolgaerok/Debian-tolga">
          <img src="https://flathub.org/img/distro/debian.svg" alt="Debian" width="160">
          <br>Debian
        </a>
      </td>
    </tr>
  </table>
</div>

### Stats

<div align="center">
  <a href="https://git.io/streak-stats" target="_blank">
    <img src="http://github-readme-streak-stats.herokuapp.com?user=tolgaerok&theme=dark&background=000000" alt="GitHub Streak">
  </a>
</div>

---

<div align="center">

**Made for my own systems, Fedora and Solus. Works great on yours too.**

[⬆ Back to top](#top)

</div>
