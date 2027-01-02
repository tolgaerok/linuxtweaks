<a id="top"></a>

# 🎩 Sources and references: Fedora

This moved into the [LinuxTweaks wiki](docs/Home.md), one page per tab, with Fedora, Solus and AerynOS side by side. Each bit below says where it went.

## 📦 Packaging the RPM

Moved to [🎩 Fedora](docs/fedora.md#-packaging-the-rpm).

## 📡 DNF and Flatpak

Moved to [🫟 Updates](docs/updates.md#-dnf-and-flatpak).

## 🧱 Updates that don't go in

Moved to [🫟 Updates](docs/updates.md#-updates-that-dont-go-in).

## 📶 Offline, and checking the second it's back

Moved to [🫟 Updates](docs/updates.md#-offline-and-checking-the-second-its-back).

## 🔁 Restarting services after an update

Moved to [🫟 Updates](docs/updates.md#-restarting-services-after-an-update).

## 🆕 A new LinuxTweaks within seconds

Moved to [🫟 Updates](docs/updates.md#-a-new-linuxtweaks-within-seconds).

## 📊 Usage sharing, only if you say yes

Moved to [📊 Usage sharing](docs/usage-sharing.md#-usage-sharing-only-if-you-say-yes).

## 🎮 The GPU tab: NVIDIA, Negativo17 and RPM Fusion

Moved to [🎮 GPU](docs/gpu.md#-the-gpu-tab-nvidia-negativo17-and-rpm-fusion).

## 🩺 Health and the report

Moved to [🩺 Health](docs/health.md#-health-and-the-report).

## ⚙️ systemd: timers, services and sleep

Moved to [⚙️ Under the hood](docs/under-the-hood.md#%EF%B8%8F-systemd-timers-services-and-sleep).

## 🔐 Root without sudo rules: polkit

Moved to [⚙️ Under the hood](docs/under-the-hood.md#-root-without-sudo-rules-polkit).

## 🖥️ Desktop standards

Moved to [⚙️ Under the hood](docs/under-the-hood.md#%EF%B8%8F-desktop-standards).

## 🐍 The tray and window: Python and Qt

Moved to [⚙️ Under the hood](docs/under-the-hood.md#-the-tray-and-window-python-and-qt).

## 💽 Drives: schedulers and read-ahead

Moved to [💽 Drives](docs/drives.md#-drives-schedulers-and-read-ahead).

## 🧠 Memory: zram and sysctl

Moved to [🧠 Memory](docs/memory.md#-memory-zram-and-sysctl).

## 🌐 Network: BBR, CAKE and NetworkManager

Moved to [🌐 Network](docs/network.md#-network-bbr-cake-and-networkmanager).

## 🐧 Kernels

Moved to [🐧 Kernels](docs/kernels.md#-kernels).

## ⚡ CPU scheduler: sched_ext

Moved to [🐧 Kernels](docs/kernels.md#-cpu-scheduler-sched_ext).

## 📦 Boxes: distrobox and LumineCapture

Moved to [📦 Boxes](docs/boxes.md#-boxes-distrobox-and-luminecapture).

## ❄️ Nix

Moved to [❄️ Nix](docs/nix.md#%EF%B8%8F-nix).

## 🧩 Extras: WPS Office

Moved to [🧩 Extras](docs/extras.md#-extras-wps-office).

## 🐚 Bash

Moved to [⚙️ Under the hood](docs/under-the-hood.md#-bash).

## 🎨 The look

Moved to [⚙️ Under the hood](docs/under-the-hood.md#-the-look).

## 🔗 My own repo, releases and Tailscale

Moved to [🎩 Fedora](docs/fedora.md#-my-own-repo-releases-and-tailscale).

## 🔧 Firmware, wake from sleep, clock and pinned Flatpaks

Moved to [🧩 Extras](docs/extras.md#-firmware-wake-from-sleep-clock-and-pinned-flatpaks).

## ⚡ Quick reboot

Moved to [🧩 Extras](docs/extras.md#-quick-reboot).

## 🔔 Sound when updates finish

Moved to [🫟 Updates](docs/updates.md#-sound-when-updates-finish).

## 📊 Disk space and 📶 Traffic tabs (6 Nov)

Moved to [🩺 Health](docs/health.md#-disk-space-and--traffic-tabs-6-nov).

## 🦊 Browser in RAM (9 Nov)

Moved to [🧠 Memory](docs/memory.md#-browser-in-ram-9-nov).

## 📥 One line installer (10 Nov)

Moved to [🎩 Fedora](docs/fedora.md#-one-line-installer-10-nov).

## 🟩 NVIDIA VRAM limit

Moved to [🎮 GPU](docs/gpu.md#-nvidia-vram-limit).

## 🗂️ Samba sharing (7 Dec)

Moved to [🧩 Extras](docs/extras.md#%EF%B8%8F-samba-sharing-7-dec).

## 📝 Changed config files, Fedora (7 Dec)

Moved to [🫟 Updates](docs/updates.md#-changed-config-files-fedora-7-dec).

## 🔎 DNS card (31 Dec)

| Source | What I used it for |
|---|---|
| [resolved.conf](https://man7.org/linux/man-pages/man5/resolved.conf.5.html) | Drop-ins, `DNS=ip#name`, `Domains=~.`, `DNSOverTLS=` |
| [systemd-resolved](https://man7.org/linux/man-pages/man8/systemd-resolved.service.8.html) | Which server gets a lookup, `.local` |
| [NetworkManager nmcli settings](https://networkmanager.dev/docs/api/latest/nm-settings-nmcli.html) | `ignore-auto-dns`, so the router's DNS isn't asked too |
| [Quad9](https://docs.quad9.net/services/) | Addresses and encrypted name |
| [Cloudflare](https://developers.cloudflare.com/1.1.1.1/ip-addresses/) | Addresses, with the malware blocking pair |
| [AdGuard](https://adguard-dns.io/en/public-dns.html) | Addresses and encrypted name |
| [Control D](https://docs.controld.com/docs/free-dns) | Free ads and trackers profile |
| [DNS4EU](https://www.joindns4.eu/for-public) | Protective addresses |
| [Mullvad](https://mullvad.net/en/blog/shutting-down-our-public-encrypted-dns-servers-and-sponsoring-quad9-instead) | Why it isn't in the list, shut 2 Nov 2026 |
| [dnser](https://github.com/capitan0n/dnser) | Idea: test first, save the old settings (GPL-3.0) |

## 💽 OS on the drive cards (2 Jan)

| Source | What I used it for |
|---|---|
| [os-release](https://www.freedesktop.org/software/systemd/man/latest/os-release.html) | The OS name, `/etc` first then `/usr/lib` |
| [efibootmgr](https://github.com/rhboot/efibootmgr) | What BootOrder means |
| [efivarfs](https://docs.kernel.org/filesystems/efivarfs.html) | Reading the boot entries, first 4 bytes are attributes |
| [EDK2 UefiSpec.h](https://raw.githubusercontent.com/tianocore/edk2/master/MdePkg/Include/Uefi/UefiSpec.h) | Boot entry layout and the active bit |
| [EDK2 DevicePath.h](https://raw.githubusercontent.com/tianocore/edk2/master/MdePkg/Include/Protocol/DevicePath.h) | Which partition an entry points at |
| [lsblk](https://man7.org/linux/man-pages/man8/lsblk.8.html) | Drives, partitions and mount points |
