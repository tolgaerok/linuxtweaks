<a id="top"></a>

# 🪨 Sources and references: AerynOS

This moved into the [LinuxTweaks wiki](docs/Home.md), one page per tab, with Fedora, Solus and AerynOS side by side. Each bit below says where it went.

## 📏 The AerynOS rules I follow

Moved to [🪨 AerynOS](docs/aerynos.md#-the-aerynos-rules-i-follow).

## 📦 Packaging: stone.yaml and boulder

Moved to [🪨 AerynOS](docs/aerynos.md#-packaging-stoneyaml-and-boulder).

## 🛠️ moss: updates and states

Moved to [🫟 Updates](docs/updates.md#%EF%B8%8F-moss-updates-and-states).

## 🔀 The new moss commands (0.26.10)

Moved to [🫟 Updates](docs/updates.md#-the-new-moss-commands-02610).

## 📥 Quick install and the volatile repo

Moved to [🪨 AerynOS](docs/aerynos.md#-quick-install-and-the-volatile-repo).

## 🧱 Old states that won't read

Moved to [🫟 Updates](docs/updates.md#-old-states-that-wont-read).

## 🏠 My own moss repo on your pc

Moved to [🫟 Updates](docs/updates.md#-my-own-moss-repo-on-your-pc).

## 🐧 Kernels and the boot menu

Moved to [🐧 Kernels](docs/kernels.md#-kernels-and-the-boot-menu).

## 🧭 What AerynOS does its own way

Moved to [🪨 AerynOS](docs/aerynos.md#-what-aerynos-does-its-own-way).

## 🔐 Signed stones on GitHub

Moved to [🪨 AerynOS](docs/aerynos.md#-signed-stones-on-github).

## ⚡ Quick reboot and the chime

Moved to [🧩 Extras](docs/extras.md#-quick-reboot-and-the-chime).

## 🖨️ Scrambled printing and the blank test page

Moved to [🪨 AerynOS](docs/aerynos.md#%EF%B8%8F-scrambled-printing-and-the-blank-test-page).

## 📡 Samba share that shows up on the lan

Moved to [🌐 Network](docs/network.md#-samba-share-that-shows-up-on-the-lan).

## ❄️ Nix in login shells and KRunner (31 Oct)

Moved to [❄️ Nix](docs/nix.md#%EF%B8%8F-nix-in-login-shells-and-krunner-31-oct).

## 🔗 Shared with Fedora

Moved to [🪨 AerynOS](docs/aerynos.md#-shared-with-fedora).

## 🟩 NVIDIA VRAM limit

Moved to [🎮 GPU](docs/gpu.md#-nvidia-vram-limit).

## 📡 Drop network shares before the network goes (2 Nov)

Moved to [🌐 Network](docs/network.md#-drop-network-shares-before-the-network-goes-2-nov).

## 📊 Disk space and 📶 Traffic tabs (6 Nov)

Moved to [🩺 Health](docs/health.md#-disk-space-and--traffic-tabs-6-nov).

## 🦊 Browser in RAM (9 Nov)

Moved to [🧠 Memory](docs/memory.md#-browser-in-ram-9-nov).

## 🗂️ Samba sharing card (7 Dec)

Moved to [🧩 Extras](docs/extras.md#%EF%B8%8F-samba-sharing-card-7-dec).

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
