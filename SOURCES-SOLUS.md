<a id="top"></a>

# 🌀 Sources and references: Solus

This moved into the [LinuxTweaks wiki](docs/Home.md), one page per tab, with Fedora, Solus and AerynOS side by side. Each bit below says where it went.

## 📏 The Solus rules I follow

Moved to [🌀 Solus](docs/solus.md#-the-solus-rules-i-follow).

## 📦 Packaging: package.yml and solbuild

Moved to [🌀 Solus](docs/solus.md#-packaging-packageyml-and-solbuild).

## 🛠️ eopkg: updates and history

Moved to [🫟 Updates](docs/updates.md#%EF%B8%8F-eopkg-updates-and-history).

## 📶 Offline on Solus

Moved to [🫟 Updates](docs/updates.md#-offline-on-solus).

## 🎮 NVIDIA on Solus

Moved to [🎮 GPU](docs/gpu.md#-nvidia-on-solus).

## 🐧 Kernels and boot

Moved to [🐧 Kernels](docs/kernels.md#-kernels-and-boot).

## 🛡️ Health: AppArmor and the report

Moved to [🩺 Health](docs/health.md#%EF%B8%8F-health-apparmor-and-the-report).

## 🧠 Memory: no freeze when RAM runs out

Moved to [🧠 Memory](docs/memory.md#-memory-no-freeze-when-ram-runs-out).

## 📦 Boxes and Extras on Solus

Moved to [📦 Boxes](docs/boxes.md#-boxes-and-extras-on-solus).

## 🔏 Signed eopkgs on GitHub

Moved to [🌀 Solus](docs/solus.md#-signed-eopkgs-on-github).

## 🔗 Shared with Fedora

Moved to [🌀 Solus](docs/solus.md#-shared-with-fedora).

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

Moved to [🌀 Solus](docs/solus.md#-one-line-installer-10-nov).

## 🟩 NVIDIA VRAM limit

Moved to [🎮 GPU](docs/gpu.md#-nvidia-vram-limit).

## 📦 eopkg 6

Moved to [🧩 Extras](docs/extras.md#-eopkg-6).

## 📝 Changed config files

Moved to [🫟 Updates](docs/updates.md#-changed-config-files).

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
