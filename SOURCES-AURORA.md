<a id="top"></a>

# 🌅 Sources and references: Aurora and Bluefin

This lives in the [LinuxTweaks wiki](docs/Home.md). Each bit below says where to look.

## 📏 The rules I follow

See [🌅 Aurora and Bluefin](docs/aurora.md#-the-rules-i-follow).

## ❄️ Nix

See [🌅 Aurora and Bluefin](docs/aurora.md#-nix).

## 📚 What I read

See [🌅 Aurora and Bluefin](docs/aurora.md#-what-i-read).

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
