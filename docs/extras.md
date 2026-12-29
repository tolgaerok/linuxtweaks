<a id="top"></a>

# 🧩 Extras

[🏠 Wiki home](Home.md) · [⬅ README](../README.md) · Jump to: [Fedora](#-on-fedora) · [Solus](#-on-solus) · [AerynOS](#-on-aerynos)

Fixes for one app or one problem, each with its own switch, and off always puts it back. First one: **Stop WPS Office's cloud helper crashing**. wpscloudsvr in the WPS flatpak keeps segfaulting, so /dev/null goes in its place and it never starts. WPS works fine, you only lose its cloud sync, and it's put back by itself after a reboot or a WPS update.

On Fedora there's **Samba sharing** too. One switch shares this PC so Windows and Dolphin's Network can see it: samba, wsdd, the firewall, the usershares group so Dolphin's Share tab works, and SELinux labels in your home put back (files written from another distro on the same disk come up unlabeled and samba can't touch them). It shows a ✓ or ✗ for each bit, **Fix these** sorts the ✗ ones in one password box, and **Samba password…** sets the password other PCs log in with. Off only takes back what it turned on.

Solus and AerynOS have the same card. On Solus the package already does most of it, the card also lets Tailscale PCs in. AerynOS AerynOS ships samba with no services and no wsdd, so the switch writes its own `smb.conf` and services, gets wsdd from its GitHub (checked against a fixed sha256) so Windows sees you, and adds **Share on network** to the right click menu on folders in Dolphin. If firewalld is on, it opens it for samba.

On Solus, Extras has two apps as well:

- **LumineCapture**, screenshots with OCR, installed straight on your system so KWin lets it capture, with Install, Update and Remove
- **MEGAsync**, in its own Debian 13 box with MEGA's own repo, so Solus stays clean and **Update all** in Boxes keeps it current. It shows up in your app menu like a normal app. Remove takes the box away, your MEGA folder and login stay

And **eopkg 6** while stable's still on 5. eopkg 6 downloads and installs in parallel, way quicker, but it's only in unstable so far. It's one bundled package, so **Try eopkg 6** swaps just eopkg and the rest of your box stays on stable. The download gets checked against the unstable index before it goes in. **Back to eopkg 5** reinstalls stable's own. LinuxTweaks works the same on both, and the card goes quiet once 6 is in stable

All three have a **Package list backup** card, like the one in Mint. **Export…** saves what you installed yourself, your flatpaks and the extra repos to one text file. On a new box **Import…** reads it, shows what's missing and you tick what goes on. Nothing installs till you press Install. GPU drivers for a card this box hasn't got are greyed out, so an NVIDIA list doesn't drag NVIDIA onto an AMD box. Extra repos with an address come up as unticked rows, tick one and it gets added before the packages, then import again for what that repo brings. A file only imports on the same distro it came from. Packages go on in one password box, then the flatpaks.

All three also have these cards (19 Dec), each with its own switch and off puts it back:

- **Dolphin search and tags**, turns Baloo on at login for your user. Aeryn ships it off, so tags and search go stale
- **After suspend**, two switches. One wakes the screens on the first tap, one restarts the panel 25 s after a wake once the lock screen is gone, for plasmashell losing its graphics after resume. Small user services, no password
- **Shut down faster**, stop timeout 5 s for the system and your session, written to `/etc/systemd/system.conf.d` and `user.conf.d`. A service with its own `TimeoutStopSec` keeps it. Shows after a reboot. The second switch gives flatpak-session-helper 1 s in your own `~/.config`
- **WordCraft**, a paste fix (x11 as well, so the clipboard goes through XWayland), and printers (two small `lp` and `lpstat` wrappers that run the host's). It's not on Flathub, so **Download the launcher** gets the ArtCraft launcher flatpak from its GitHub, asks first (16 MB), and WordCraft installs from inside it. **Install from a file…** takes a .flatpak you already have
- **virt-manager**, one button. Fedora uses dnf (virt-manager, libvirt-daemon-kvm, libvirt-daemon-config-network, edk2-ovmf, swtpm, virt-viewer), Solus uses eopkg (virt-manager, libvirt, qemu, edk2-ovmf, swtpm, virt-viewer, dnsmasq, iptables) and puts you in the libvirt group, so log out and in once, AerynOS uses moss and it comes in as one new state. Then libvirt's sockets are switched on and the default network is started, on 192.168.123 if the PC already sits on 192.168.122

| Source | What I took from it |
|---|---|
| [systemd-system.conf](https://www.freedesktop.org/software/systemd/man/latest/systemd-system.conf.html) | `DefaultTimeoutStopSec=` in a drop-in |
| [systemd.service](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) | a unit's own `TimeoutStopSec=` wins over the default |
| [logind D-Bus API](https://www.freedesktop.org/software/systemd/man/latest/org.freedesktop.login1.html) | `PrepareForSleep`, what the wake watchers listen for |
| [KDE bug 525886](https://bugs.kde.org/show_bug.cgi?id=525886) | plasmashell "context is lost" after suspend |
| [libvirt daemons](https://libvirt.org/daemons.html) | split sockets (virtqemud) against libvirtd.socket |
| [libvirt network XML](https://libvirt.org/formatnetwork.html) | the default NAT network on 192.168.122 |
| [Flatpak command reference](https://docs.flatpak.org/en/latest/flatpak-command-reference.html) | `override` for the paste fix, `install --bundle` for the launcher |
| [Fedora repo metadata](https://dl.fedoraproject.org/pub/fedora/linux/releases/44/Everything/x86_64/os/repodata/) | virt-manager package names checked against it |
| [Solus libvirt package](https://github.com/getsolus/packages/tree/main/packages/l/libvirt) | libvirtd sockets in its preset, polkit rule for the libvirt group |
| [ArtCraft WordCraft page](https://getartcraft.com/apps/wordcraft) | where the launcher flatpak comes from |

## 🎩 On Fedora

### 🧩 Extras: WPS Office
wpscloudsvr in the WPS Office flatpak keeps segfaulting (a null pointer in `libqingbangong.so`), and Health counted it every time. The Extras switch bind mounts `/dev/null` over it so it never starts. Flatpak updates move WPS to a new folder, so a `.path` unit watches for that and masks the new one, and a boot unit does it again after a restart. From my mask-wps-cloudsvr.sh.

| Source | What I used it for |
|---|---|
| [mount: bind mounts](https://man7.org/linux/man-pages/man8/mount.8.html) | `/dev/null` over one file, gone again with umount or a reboot |
| [systemd.path](https://www.freedesktop.org/software/systemd/man/latest/systemd.path.html) | `PathChanged=` on the WPS flatpak folder, to catch updates |
| [flatpak info](https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-info) | `--show-location`, where this WPS lives right now |

#### Try it yourself

```bash
flatpak info --show-location com.wps.Office
findmnt | grep wpscloudsvr                               # masked if it's listed
systemctl status linuxtweaks-wps-mask.path --no-pager    # the update watcher
```

### 📋 Package list backup (18 Dec)
On the 🧩 Extras tab. The list is `dnf repoquery --userinstalled`, so what you asked for and not the dependencies. dnf5 counts packages with an unknown reason as yours too, so it can run a bit long. Import goes on with `dnf install --skip-unavailable`, after checking each name against `dnf repoquery --available`.

Since 9.1.1 (20 Dec) the export also saves your extra repos from `/etc/yum.repos.d` with their address and key, https only, Fedora's own left out. RPM Fusion's http mirrorlist doesn't make it, add that one yourself. Ticked repos go on with `dnf config-manager addrepo` before the packages. The GPU check reads `/sys/bus/pci/devices/*/class` and `vendor`, display cards only (class starts `0x03`), so no lspci. It goes by the package name (nvidia, amdgpu/radeon/rocm, intel-media and the like). If it can't tell what card you've got, nothing gets greyed.

| Source | What I took from it |
|---|---|
| [dnf5 repoquery](https://dnf5.readthedocs.io/en/latest/commands/repoquery.8.html) | `--userinstalled` is "not installed as dependencies", `--queryformat` needs the `\n` yourself |
| [dnf5 install](https://dnf5.readthedocs.io/en/latest/commands/install.8.html) | `--skip-unavailable` skips names no repo has, `--skip-broken` is a different thing |
| [dnf5 repo](https://dnf5.readthedocs.io/en/latest/commands/repo.8.html) | `repo list --enabled --json` for the repo ids |
| [Changes from dnf4](https://dnf5.readthedocs.io/en/latest/changes_from_dnf4.7.html) | `history userinstalled` is gone, `repoquery --userinstalled` replaces it |
| [Flatpak command reference](https://docs.flatpak.org/en/latest/flatpak-command-reference.html) | `list --app --columns=application,origin`, `remotes --columns=name`, `install -y --noninteractive <remote> <app>`, `--user` and `--system` kept apart |
| [sysfs PCI](https://docs.kernel.org/PCI/sysfs-pci.html) | each device has a `class` and `vendor` file |
| [pci-ids, class 03](https://admin.pci-ids.ucw.cz/read/PD/03) | 03 is a display controller, the file says `0x030000` so only the first two digits count |
| [pci-ids, 10de](https://admin.pci-ids.ucw.cz/read/PC/10de), [1002](https://raw.githubusercontent.com/pciutils/pciids/master/pci.ids), [8086](https://admin.pci-ids.ucw.cz/read/PC/8086) | NVIDIA, AMD/ATI and Intel |
| [dnf5 config-manager](https://dnf5.readthedocs.io/en/latest/dnf5_plugins/config-manager.8.html) | `addrepo --id=<name> --set=key=value`, needs one of baseurl, mirrorlist or metalink, writes to /etc/yum.repos.d |
| [dnf4 config-manager](https://dnf-plugins-core.readthedocs.io/en/latest/config_manager.html) | dnf4 only has `--add-repo=URL`, no addrepo, so repo import is dnf5 only |
| [dnf5.conf(5)](https://dnf5.readthedocs.io/en/latest/dnf5.conf.5.html) | baseurl, metalink, mirrorlist and gpgkey are the keys saved from each .repo |

### 🗂️ Samba sharing (7 Dec)
On the 🧩 Extras tab. One switch shares the PC: samba, nmb, wsdd, avahi, the firewall, the usershares group for Dolphin's Share tab, `samba_enable_home_dirs`, and `restorecon` on your home. Files another distro on the same disk wrote come up `unlabeled_t` and smbd gets denied on them, that's what broke making folders on my G4.

| Source | What I took from it |
|---|---|
| [Fedora quick docs, samba](https://docs.fedoraproject.org/en-US/quick-docs/samba/) | `dnf install samba`, `systemctl enable --now smb`, firewalld `samba` service, `smbpasswd -a`, `samba_share_t` and `restorecon -R`. It's old (F32), says nothing on wsdd, nmb or usershares |
| [samba.spec on Fedora dist-git](https://src.fedoraproject.org/rpms/samba) | samba-usershares makes the `usershares` group and `/var/lib/samba/usershares` as 1770 root:usershares, so anyone in the group can add a share |
| [wsdd](https://github.com/christgau/wsdd) | what makes Windows see the box, Fedora's package ships the firewalld `wsdd` (udp 3702) and `wsdd-http` (tcp 5357) services |
| [smb.conf(5)](https://www.samba.org/samba/docs/current/man-html/smb.conf.5.html) | `multicast dns register` is on by default and goes through avahi, so avahi-daemon has to run. NetBIOS off means old clients can't see you, so nmb stays |
| [kdenetwork-filesharing](https://invent.kde.org/network/kdenetwork-filesharing) | the Share tab takes the group from the usershares folder and wants you in it, then a log out |
| [KDE bug 516229](https://bugs.kde.org/show_bug.cgi?id=516229) | Fedora 43 Share tab failing with `cannot convert name "FEDORA\(null)" to a SID`, still open |
| [restorecon(8)](https://man7.org/linux/man-pages/man8/restorecon.8.html) | puts the default labels back, `-R` goes down the folders |
| [sg(1)](https://man7.org/linux/man-pages/man1/sg.1.html) | run Dolphin with the new group right now, no log out |

### ⚡ Quick reboot
Plasma hangs on the way out sometimes and its own unit gives it 40s before systemd kills it, so the reboot sat on "a stop job is running for user 1000". The **Quick reboot, don't wait on Plasma** switch in Settings writes `~/.config/systemd/user/plasma-plasmashell.service.d/10-stop-timeout.conf` with `KillSignal=SIGKILL`, so plasmashell gets killed straight off. Off takes the file out. Only your user, no password. Same on Fedora, Solus and AerynOS.

| Source | What I took from it |
|---|---|
| [plasma-plasmashell.service.in](https://invent.kde.org/plasma/plasma-workspace/-/raw/master/shell/plasma-plasmashell.service.in) | Plasma's own unit sets `TimeoutSec=40sec`, that's the 40s |
| [systemd.unit(5)](https://www.freedesktop.org/software/systemd/man/latest/systemd.unit.html) | `~/.config/systemd/user` drop-ins go on top of the unit in `/usr/lib`, updates don't touch them |
| [systemd.kill(5)](https://www.freedesktop.org/software/systemd/man/latest/systemd.kill.html) | `KillSignal=` is the signal sent when the unit stops |
| [systemd.service(5)](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) | `TimeoutStopSec=`, and `TimeoutSec=` sets both start and stop |
| [Arch forum, 40s on reboot](https://bbs.archlinux.org/viewtopic.php?id=314567) | plasmashell stuck in the Wayland clipboard code till it got killed |

### 🔧 Firmware, wake from sleep, clock and pinned Flatpaks
Four cards that came out of my own old scripts, same on Fedora and Solus. Health asks fwupd for firmware updates with `fwupdmgr get-updates --json`, as you and without going online, and **Update in a terminal** runs `fwupdmgr update`. **Wake from sleep** lists every USB thing whose `power/wakeup` is on, and its button writes `/etc/udev/rules.d/90-linuxtweaks-wake.rules` so only keyboards and mice (and the hubs they hang off) can wake the PC. What was on before gets kept so it can all go back. **Clock** reads `timedatectl show` and **Turn it on** is `timedatectl set-ntp true`, timedated asks for the password itself. On the Updates tab, the 🧹 Not needed any more card unpins `.Platform` runtimes that no app runs on with `flatpak pin --remove`, then `flatpak uninstall --unused` takes them.

| Source | What I took from it |
|---|---|
| [fwupdmgr(1)](https://man.archlinux.org/man/fwupdmgr.1) | `get-updates` and `update`, and use `--json` in scripts because the normal output can change |
| [sysfs-devices-power](https://kernel.org/doc/Documentation/ABI/testing/sysfs-devices-power) | `power/wakeup` takes `enabled` or `disabled`, and devices that can't wake the PC don't have it |
| [udev(7)](https://www.freedesktop.org/software/systemd/man/latest/udev.html) | `RUN+=`, `$$` for a `$` and `%%` for a `%` in a rule, `%p` is the device path |
| [timedatectl(1)](https://www.freedesktop.org/software/systemd/man/latest/timedatectl.html) | `show` gives CanNTP, NTP and NTPSynchronized, `set-ntp` switches sync on |
| [flatpak-pin(1)](https://www.mankier.com/1/flatpak-pin) | runtimes you install by hand get pinned and pinned ones never go by themselves, `pin --remove` |
| [flatpak-uninstall(1)](https://www.mankier.com/1/flatpak-uninstall) | `--unused` |

## 🌀 On Solus

### 📋 Package list backup (18 Dec)
On the 🧩 Extras tab. Solus doesn't hand you a "what I installed" list, so this one is worked out and the card says so. eopkg keeps the names it pulled in as dependencies in `/var/lib/eopkg/info/autoinstalled`, everything not on it counts as yours. That's still about a thousand packages on a normal box (the install's own), so anything another package needs and the `system.base` ones are left out too. Close, not exact. The names and what needs what are read from the files under `/var/lib/eopkg/package`, so it doesn't depend on how eopkg 5 or 6 print their lists. Import goes on with `eopkg install -y` after checking each name is in the repo.

Since 9.1.1-95 (20 Dec) the export also saves your extra repos from `eopkg list-repo`, and ticked ones go on with `eopkg add-repo <name> <url>` before the packages. Not tried on a real box yet. The GPU check reads `/sys/bus/pci/devices/*/class` and `vendor`, display cards only (class starts `0x03`), so no lspci. It goes by the package name (nvidia, amdgpu/radeon/rocm, intel-media and the like). If it can't tell what card you've got, nothing gets greyed.

| Source | What I took from it |
|---|---|
| [eopkg installdb.py](https://github.com/getsolus/eopkg/blob/main/pisi/db/installdb.py) | the auto installed list, a package not on it is explicit, no reason stored per package |
| [eopkg listinstalled.py](https://github.com/getsolus/eopkg/blob/main/pisi/cli/listinstalled.py) | `-e` and `-a` split the two, they can't be used together |
| [eopkg itembyrepo.py](https://github.com/getsolus/eopkg/blob/main/pisi/db/itembyrepo.py) | a name no repo has stops the whole install, so each name is checked first |
| [eopkg listrepo.py](https://github.com/getsolus/eopkg/blob/main/pisi/cli/listrepo.py) | `list-repo` prints `name [active]` with the address on the next line |
| [eopkg addrepo.py](https://github.com/getsolus/eopkg/blob/main/pisi/cli/addrepo.py) | `add-repo <repo> <indexuri>`, alias `ar` |
| [sysfs PCI](https://docs.kernel.org/PCI/sysfs-pci.html) | each device has a `class` and `vendor` file |
| [pci-ids, class 03](https://admin.pci-ids.ucw.cz/read/PD/03) | 03 is a display controller, the file says `0x030000` so only the first two digits count |
| [pci-ids, 10de](https://admin.pci-ids.ucw.cz/read/PC/10de), [1002](https://raw.githubusercontent.com/pciutils/pciids/master/pci.ids), [8086](https://admin.pci-ids.ucw.cz/read/PC/8086) | NVIDIA, AMD/ATI and Intel |
| [Flatpak command reference](https://docs.flatpak.org/en/latest/flatpak-command-reference.html) | same flatpak commands as Fedora |

### 📦 eopkg 6
On the 🧩 Extras tab. Swaps just eopkg for unstable's eopkg 6 while stable's still on 5, and back again. `lib/eopkg6.sh` does it.

| Source | What I took from it |
|---|---|
| [eopkg v6.0.0 released](https://getsol.us/2026/12/eopkg-6/) | parallel downloads and installs, all checks before anything on disk changes |
| [eopkg recipe](https://github.com/getsolus/packages/blob/main/packages/e/eopkg/package.yml) | unstable has 6.0.1 release 57, one bundled package that only needs glibc |
| [Repo management](https://help.getsol.us/docs/user/package-management/repo-management/) | unstable is for testing before stable, updating the whole box from it is risky, so I only take eopkg |
| [eopkg index.py](https://github.com/getsolus/eopkg/blob/main/pisi/index.py) and [util.py](https://github.com/getsolus/eopkg/blob/main/pisi/util.py) | every package in the index has a sha1 `PackageHash` and a `PackageURI`, the index has its own `.sha1sum` next to it |
| [eopkg install.py](https://github.com/getsolus/eopkg/blob/main/pisi/operations/install.py) | a repo download gets its hash checked, `eopkg it <file>` doesn't, so I check the sha1 myself first. `--reinstall` skips the already installed check, that's how Back to eopkg 5 gets stable's one back |
| [eopkg issues](https://github.com/getsolus/eopkg/issues) | where eopkg bugs go |

**Try eopkg 6** grabs unstable's eopkg, checks its sha1 against the unstable index and puts just that in. **Back to eopkg 5** reinstalls stable's own one. I pressed both for real on my Solus box on 7 Dec and both swap fine. In 8.2.95 Try finished with a "dir: unbound variable" moan after it had already worked, that's fixed in 8.2.96. The card goes once eopkg 6 is in stable.

#### Try it yourself

```bash
eopkg --version          # 6.x after Try, 5.x after Back
eopkg history | head -20 # the swap shows up here
```

### 🗂️ Samba sharing card (9 Dec)
Extras tab. Solus's own samba package already does most of it: the config, the `sambashares` group and the usershare folder. The card installs what's missing, puts you in `sambashares`, starts smb, nmb, wsdd and avahi, and opens the ports in firewalld or ufw if you've got one (on or off). Solus's stock `hosts allow` only lets the lan in, so Tailscale PCs and even `smb://yourpc.local/` from your own Dolphin got turned away (avahi hands out the Tailscale address). If you haven't got an `/etc/samba/smb.conf` the card writes one that adds Tailscale. Off only takes back what it did.

| Source | What it says |
|---|---|
| [Solus help, samba](https://help.getsol.us/docs/user/software/networking/samba) | `systemctl enable --now smb` and `wsdd`, your own settings go in /etc/samba/smb.conf |
| [getsolus/packages, samba](https://github.com/getsolus/packages/tree/main/packages/s/samba) | smb.conf.solus, sysusers makes `sambashares`, tmpfiles makes /var/lib/samba/usershare 1770 |
| [getsolus/packages, kdsoap-ws-discovery-client](https://github.com/getsolus/packages/tree/main/packages/k/kdsoap-ws-discovery-client) | what Dolphin's Network uses to find Windows PCs |
| [getsolus/packages, nss-mdns](https://github.com/getsolus/packages/tree/main/packages/n/nss-mdns) | so `name.local` works |
| [kio-extras smb CMakeLists](https://invent.kde.org/network/kio-extras/-/raw/master/smb/CMakeLists.txt) | smb:/ needs KDSoapWSDiscoveryClient and KDNSSD |
| [smb.conf(5)](https://www.samba.org/samba/docs/current/man-html/smb.conf.5.html) | `hosts allow` in [global] counts for every share |
| [Tailscale 100.x addresses](https://tailscale.com/kb/1015/100.x-addresses) | Tailscale is 100.64.0.0/10 |
| [Tailscale IPv6](https://tailscale.com/kb/1033/ip-and-dns-addresses) | and fd7a:115c:a1e0::/48 |

#### Try it yourself
```bash
testparm -s --parameter-name="hosts allow"
systemctl is-active smb nmb wsdd avahi-daemon
sudo smbpasswd -a $USER
smbclient -L localhost -U $USER
```

### ⚡ Quick reboot

Same as on Fedora, see above.

### 🔧 Firmware, wake from sleep, clock and pinned Flatpaks

Same as on Fedora, see above.

## 🪨 On AerynOS

### 📋 Package list backup (18 Dec)
Extras tab. `moss pkg list --explicit` is the list, and that's the whole system model, base packages included, so on AerynOS the card says "what's in your system". Import checks each name against `moss pkg list --available` first, because one name moss doesn't know makes the whole `moss pkg add` fail. It goes on as one new state, so you can roll it back. I left `moss state export` and `moss sync --import` alone, the import makes the file the only truth and exports carry `file://` repos from the box they came from.

Since 2.6.2 (20 Dec) the export also saves your extra repos from `/etc/moss/repo.d/*.kdl`, `file://` and disabled ones left out. Ticked ones go on with `moss repo add <name> <url> -p <priority>`, or `--root-index channel=..,version=..` for volatile and unstable, before the packages. The GPU check reads `/sys/bus/pci/devices/*/class` and `vendor`, display cards only (class starts `0x03`), so no lspci. It goes by the package name (nvidia, amdgpu/radeon/rocm, intel-media and the like). If it can't tell what card you've got, nothing gets greyed.

| Source | What it says |
|---|---|
| `moss pkg list --help` | `--explicit` is "explicitly added packages in the system-model", `--installed` and `--available` too |
| `moss pkg add --dry-run <names>` | one unknown name fails the lot, nothing gets added |
| [os-tools sync.rs](https://raw.githubusercontent.com/AerynOS/os-tools/main/moss/src/cli/sync.rs) | `--import` only uses the repositories and packages from the file |
| `moss repo add --help` | `<NAME> <URL>`, `-p` priority, `--root-index` takes the base uri plus `channel=` and `version=` |
| [sysfs PCI](https://docs.kernel.org/PCI/sysfs-pci.html) | each device has a `class` and `vendor` file |
| [pci-ids, class 03](https://admin.pci-ids.ucw.cz/read/PD/03) | 03 is a display controller, the file says `0x030000` so only the first two digits count |
| [pci-ids, 10de](https://admin.pci-ids.ucw.cz/read/PC/10de), [1002](https://raw.githubusercontent.com/pciutils/pciids/master/pci.ids), [8086](https://admin.pci-ids.ucw.cz/read/PC/8086) | NVIDIA, AMD/ATI and Intel |
| [Flatpak command reference](https://docs.flatpak.org/en/latest/flatpak-command-reference.html) | same flatpak commands as Fedora |

### 🗂️ Samba sharing card (7 Dec)
Extras tab. Checked on the AerynOS desktop (moss 0.26.10) and the recipes:

- `samba` 4.22 is in the repo but ships no smb/nmb units, so the card writes its own
- no `wsdd`, `kdenetwork-filesharing` or `ufw` in the repo. `firewalld` is (since Oct), the card opens it only if it's running
- wsdd v0.9 comes from its GitHub, sha256 pinned

| Source | What it says |
|---|---|
| [smbpasswd(8)](https://www.samba.org/samba/docs/current/man-html/smbpasswd.8.html) | `-s` reads the password from stdin, `-a` needs root, `-c` picks the smb.conf |
| [smb.conf(5), usershares](https://www.samba.org/samba/docs/current/man-html/smb.conf.5.html) | the usershare dir's permissions say who can share, example is 1770 |
| [wsdd releases](https://github.com/christgau/wsdd/releases) | v0.9 is the newest |
| [AerynOS recipes, samba](https://github.com/AerynOS/recipes) | systemd units are commented out of the build |
| [More choice and developing tooling](https://aerynos.com/blog/2026/11/02/more-choice-and-developing-tooling/) | `moss pkg add` / `pkg remove` |

### ⚡ Quick reboot and the chime
Both the same as on Solus.

Plasma hangs on the way out sometimes, and its own unit gives it 40s before systemd kills it, so the reboot sat on "a stop job is running for user 1000". The **Quick reboot, don't wait on Plasma** switch in Settings writes `~/.config/systemd/user/plasma-plasmashell.service.d/10-stop-timeout.conf` with `KillSignal=SIGKILL`. Only your user, no password, and off takes the file out.

The chime is a little sound when the install window's done, so you can walk off and still know. A switch in Settings, and switching it on plays it once.

| Source | What I took from it |
|---|---|
| [plasma-plasmashell.service.in](https://invent.kde.org/plasma/plasma-workspace/-/raw/master/shell/plasma-plasmashell.service.in) | Plasma's own unit sets `TimeoutSec=40sec`, that's the 40s |
| [systemd.unit(5)](https://www.freedesktop.org/software/systemd/man/latest/systemd.unit.html) | `~/.config/systemd/user` drop-ins go on top of the unit in `/usr/lib`, updates don't touch them |
| [systemd.kill(5)](https://www.freedesktop.org/software/systemd/man/latest/systemd.kill.html) | `KillSignal=` is what gets sent when the unit stops |
| [systemd.service(5)](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) | `TimeoutSec=` sets both start and stop |
| [Arch forum, 40s on reboot](https://bbs.archlinux.org/viewtopic.php?id=314567) | plasmashell stuck in the Wayland clipboard code till it got killed |
| [Zulip THIRDPARTY](https://github.com/zulip/zulip/blob/main/docs/THIRDPARTY) | `stairs` is Stefan Mertens' from Zulip, CC0, so it can go in a GPL package |
| [pw-cat(1)](https://docs.pipewire.org/page_man_pw-cat_1.html) | `pw-play --media-role=Notification` so it goes with your other notification sounds |
| [paplay(1)](https://man.archlinux.org/man/paplay.1) | The fallback when there's no `pw-play` |

---

[🏠 Wiki home](Home.md) · [⬆ Top](#top)

## 👀 What will this run? (29 Dec)

The little `</>` next to a switch shows what it does before you flick it: a few plain lines, and under them the real script off your own box, with a copy button. It's on the switches in Extras, Network, Memory and a few others.

Checked against:

- [QPlainTextEdit](https://doc.qt.io/qt-6/qplaintextedit.html), no line wrap and read only
- [QToolButton](https://doc.qt.io/qt-6/qtoolbutton.html)
- [QClipboard](https://doc.qt.io/qt-6/qclipboard.html)
- [PyQt6 vs PyQt5](https://www.riverbankcomputing.com/static/Docs/PyQt6/pyqt5_differences.html)
