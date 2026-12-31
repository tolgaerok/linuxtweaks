<a id="top"></a>

# 🩺 Health

[🏠 Wiki home](Home.md) · [⬅ README](../README.md) · Jump to: [Fedora](#-on-fedora) · [Solus](#-on-solus) · [AerynOS](#-on-aerynos)

A quick look over the whole PC: failed services, errors, disk space, memory, crashes, SELinux on Fedora or AppArmor on Solus, packages, the kernel, the logs and autostart, each green, orange or red. Where there's a fix the card has a button for it. On all 3 each check is one line, click it for the details and the buttons. Known noise that every desktop logs is left out, so are the apps that fall over when you log out, and the disk card only looks at your own drives, never a network share. Crashes say when each one happened. Apps you've since uninstalled (rpm, Flatpak or Nix) don't go on the card at all. **✓ Clear** takes the crashes off the card and they stay off after a reboot, anything new shows up straight away, and **📖 Crash log** keeps everything you cleared for 90 days, for troubleshooting later. **Remove them** on the Autostart card moves dead login entries aside instead of deleting them, and **Put back** brings them back.

**Background extras** (Fedora) lists stuff running all day that LinuxTweaks or KDE already does: dnf-makecache refreshing every 3 hours when LinuxTweaks checks every 30 minutes, Discover's update notifier checking at login too, abrt catching every crash DrKonqi already catches, and PCP if someone put it there. Only what's really on your PC shows up. Each one says why it's there and what you'd lose, with **Switch off**, **Keep it** and **Undo**. Switch off only stops it, nothing gets removed. Whatever LinuxTweaks switched off keeps its Undo row for as long as it's still off, and what you kept gets **Ask again**. Found on my own PC when it felt slow.

**Firmware**, **Wake from sleep** and **Clock** (both builds). Firmware shows the updates fwupd has for your BIOS, drives and docks, with **Update in a terminal**. Wake from sleep lists every USB thing that can wake the PC, and one button makes it keyboard and mouse only, handy when a controller or a dongle keeps waking it up. **Let everything wake it again** puts it back. Clock goes orange when time sync is off, **Turn it on** fixes it.

On both builds it also spots **KMail** when you've never set up mail. KMail comes with Fedora KDE and Solus Plasma, and its 6 mail agents start with Akonadi at every login anyway. On my PC and a mate's they locked Akonadi up at login and froze the panel. **Remove KMail…** is the one row that removes a package: it shows what dnf or eopkg would take out first, KOrganizer and your calendars stay, and it won't go ahead if they wouldn't. **Put it back** installs it again.

**📋 Report…** puts it all in plain text, worst first, with the real error lines behind the red and orange cards. Copy it into a message or save it, nothing leaves the PC unless you send it. Brian's idea, thanks Brian.

## 🎩 On Fedora

### 🩺 Health and the report
The Health tab is a quick look over the whole PC, read only and no password: failed services, errors, disk, drive health, memory, crashes, SELinux, packages, the kernel, logs, autostart and since 8.2.67 Background extras. Since 8.2.26 it has a **📋 Report…** button, Brian's idea: everything it found as plain text, worst first, with the real error lines behind the red and orange cards, to copy into a message or save. Nothing leaves the PC unless you send it.

**Drives** is one line per drive with its temp, hours and how it's going, straight from udisks2, so no password and no smartctl. Bad sectors or wear goes orange, about to die goes red. USB sticks mostly won't say. **Memory** also goes orange when stuff was stuck waiting on RAM 10% or more of the last 5 minutes, free memory alone can look fine while that's happening. Both ideas came from [singularity-desktop](https://github.com/singularityos-lab/singularity-desktop).

| Source | What it says |
|---|---|
| [UDisks2 Drive.Ata](http://storaged.org/doc/udisks2-api/latest/gdbus-org.freedesktop.UDisks2.Drive.Ata.html) | SMART for SATA drives, temps are Kelvin |
| [UDisks2 NVMe.Controller](http://storaged.org/doc/udisks2-api/latest/gdbus-org.freedesktop.UDisks2.NVMe.Controller.html) | NVMe health is a list of warnings, empty is good, needs udisks 2.10 |
| [PSI](https://docs.kernel.org/accounting/psi.html) | what `some avg300` in `/proc/pressure/memory` means |

The hard part is noise. Every desktop logs errors that mean nothing, and a report full of them hides the one that matters. Brian's first report had the same plasmashell line 39 times and his real errors pushed off the end. So the card and the report share one list of known noise, repeats show once with ×N, and the report just says how many it left out.

Started from ssh or sudo there's no screen, Qt gave up and Health counted every one as a crash, 5 in a week on my PC. Now the tray borrows your desktop session's screen from `systemctl --user show-environment`, and says so plainly when there's none.

**Background extras** came from my G4 feeling slow. Nothing was wrong with it, it was just doing things twice: dnf-makecache refreshing every 3 hours while LinuxTweaks checks every 30 minutes, Discover's notifier checking at login, abrt and DrKonqi both catching every crash, and PCP I'd forgotten about. The card only lists what's really there. Switch off disables, never removes, and Undo puts it back. Discover's notifier goes the way KDE's own Autostart settings do it, a copy in `~/.config/autostart` with `Hidden=true`, no password. The rest goes through the tweaks helper, which only knows a fixed list of units for each one. The tab writes what it switched off to `~/.local/state/linuxtweaks-updater/extras-off`, and health.sh keeps an Undo row for each one while it's really still off, so the way back doesn't vanish at the next check.

Since 8.2.68 it also has a **KMail** row. Fedora's KDE install pulls in the whole KDE PIM group, KMail included, and KMail's 6 mail agents start with Akonadi at every login even with no mail account. On my G4 and Alex's PC two of them deadlocked Akonadi at login (two 25 second D-Bus timeouts), the panel froze and Plasma's tray crashed on the way out. The row only shows when there's no IMAP, POP3, EWS or Kolab account in Akonadi. Remove KMail… runs dnf's dry run as you first and lists what goes, and if that list has KOrganizer, kdepim-addons, kdepim-runtime or akonadi-server in it, it stops. The helper checks the same thing again as root. Afterwards the 6 agents get taken out of Akonadi over D-Bus, otherwise it keeps logging "unknown agent type" at every login.

Logging out was the other one. Plasma stops KWin, and everything still on the desktop (kwallet, the portal, tray apps) falls over with it and dumps core. Those aren't crashes, so since 8.2.34 any dump within 15 seconds of `org.kde.Shutdown` starting is left out.

| Source | What I used it for |
|---|---|
| [journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html) | `-b -p err` for this boot's errors, `--since` for Count from now. `--vacuum-time` and `--vacuum-size` only drop whole old journal files, you can't take one crash out, so Clear on the Crashes card only remembers the time |
| [systemd-coredump](https://www.freedesktop.org/software/systemd/man/latest/systemd-coredump.html) | Every crash lands in the journal as "dumped core". Since 8.2.34 the Crashes card and the report read those lines, Solus doesn't have coredumpctl. The page says the journal and the core files get cleaned up on their own, nothing about packages, so uninstalling doesn't clear a crash. The card reads `COREDUMP_EXE`, `COREDUMP_CGROUP` and `COREDUMP_CONTAINER_CMDLINE` to leave out programs that are gone, a Flatpak runs in bwrap so its app id gets checked first. The crash log gets the signal and the first stack lines from `COREDUMP_SIGNAL_NAME` and `MESSAGE` (`journalctl -o json MESSAGE_ID=fc2e22bc6ee647b6b90729ab34a250b1`) |
| [nixpkgs make-wrapper.sh](https://github.com/NixOS/nixpkgs/blob/master/pkgs/build-support/setup-hooks/make-wrapper.sh) | Nix hides a wrapped program as `.name-wrapped`, that's why Falkon from Nix crashes as `.falkon-wrapped` |
| [systemd: Desktop Environments](https://systemd.io/DESKTOP_ENVIRONMENTS/) | Apps run in `app-<launcher>-<id>-<random>.scope`, so a Flatpak's crash carries its app id in `app-flatpak-<id>-...` and `flatpak info` says if it's still there |
| [coredumpctl](https://www.freedesktop.org/software/systemd/man/latest/coredumpctl.html) | Looking at a crash yourself, where your distro has it |
| [df](https://man7.org/linux/man-pages/man1/df.1.html) | The disk card. `-l` for your own drives only, and `timeout 10`: df used to wait on every NFS and SMB share behind it, and my sshfs mount showed the server's disk as mine |
| [systemctl](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html) | `--failed`, `status` for the report, and `reset-failed` behind the Forget them button |
| [sudo](https://www.sudo.ws/docs/man/sudo.man/) | Why `sudo -n true` logs "a password is required" every time it says no, so it counts as noise |
| [DrKonqi](https://invent.kde.org/plasma/drkonqi) | KDE's crash pickup, which times out after 30 minutes on every KDE desktop and isn't a real failed service |
| [ddcutil](https://www.ddcutil.com/) and [its i2c permissions page](https://www.ddcutil.com/i2c_permissions/) | KDE's monitor brightness over DDC, and why powerdevil logs "Permission denied" when screens change |
| [Kernel: i2c-dev](https://docs.kernel.org/i2c/dev-interface.html) | What `/dev/i2c-*` are |
| [Fedora: SELinux](https://docs.fedoraproject.org/en-US/quick-docs/selinux-getting-started/) | The SELinux card and what "denied" means |
| [QClipboard](https://doc.qt.io/qt-5/qclipboard.html) and [QFileDialog](https://doc.qt.io/qt-5/qfiledialog.html) | The report's Copy and Save buttons |
| [freedesktop: Autostart spec](https://specifications.freedesktop.org/autostart-spec/latest/) | Background extras: a file in your own autostart folder wins over the system one, and `Hidden=true` there means it doesn't start |
| [Fedora bug 1187111](https://bugzilla.redhat.com/show_bug.cgi?id=1187111) and [bug 1120368](https://bugzilla.redhat.com/show_bug.cgi?id=1120368) | dnf-makecache stays in Fedora on purpose, and switching it off is fine, dnf gets its lists when it needs them |
| [Fedora Discussion: dnf metadata](https://discussion.fedoraproject.org/t/dnf-cant-be-prevented-from-trying-to-update-metadata/29841) | `systemctl disable --now dnf-makecache.timer`, and that `metadata_expire` decides the rest |
| [Fedora comps](https://pagure.io/fedora-comps) | Why everyone on Fedora KDE has KMail: `kde-pim` is a required group of the KDE install, `dnf group info kde-pim` lists it |
| [Akonadi](https://invent.kde.org/pim/akonadi) | The AgentManager's `removeAgentInstance`, how the KMail row clears the 6 agents |
| [KDE bug 526360](https://bugs.kde.org/show_bug.cgi?id=526360) | The tray crash that came after the Akonadi freeze on my G4. Fixed for Plasma 6.8 |

The report reads the noise list straight out of `health.sh`, so the card and the report can never disagree:

```python
m = re.search(r"^noise='(.*)'$", _read(f"{LIBDIR}/health.sh"), re.M)
noise = re.compile(m.group(1))
```

#### Try it yourself

**The top 5 things your PC complains about this boot.** Numbers are swapped for N so the same message counts once:

```bash
journalctl -b -p err -o cat --no-pager | sed -E 's/[0-9]+/N/g' | sort | uniq -c | sort -rn | head -5
```

**Count from now, by hand.** Only the errors since you sat down:

```bash
journalctl --since "10 min ago" -p err --no-pager
```

**Was that crash while you were using it, or at shutdown?** Compare the crash times with when each boot ended:

```bash
coredumpctl list --no-pager | tail -5
journalctl --list-boots --no-pager | tail -2
```

Crashes a few seconds before a boot's last line are apps getting killed on the way down. Nothing to fix.

**Crashes from the journal, the way the card reads them.** Works on Solus too, no coredumpctl needed. A logout shows up as `org.kde.Shutdown` right before a bunch of dumps:

```bash
journalctl --since "-7 days" -t systemd-coredump -t systemd -o short --no-pager | grep -E 'dumped core|org\.kde\.Shutdown@'
```

**Your disks without the network ones**, what the disk card looks at:

```bash
df -h -l -x tmpfs -x devtmpfs -x squashfs -x overlay -x efivarfs -x fuse.sshfs -x autofs
```

**Watch sudo log a "no".** This is what used to show up as an error after my release window ran:

```bash
sudo -k; sudo -n true; journalctl -t sudo -n 1 --no-pager -o cat
```

**Forget failed services.** What the Forget them button does. Only clears the red mark, it doesn't change the service:

```bash
systemctl --user --failed
systemctl --user reset-failed
```

**Change your monitor's brightness from the terminal.** The same DDC that KDE's brightness slider uses (install `ddcutil` first, it needs a monitor with DDC/CI on):

```bash
ddcutil detect --brief
ddcutil getvcp 10              # brightness now, 0 to 100
ddcutil setvcp 10 60           # set it to 60
```

### 📊 Disk space and 📶 Traffic tabs (6 Nov)
Same two tabs as AerynOS. **Disk space** runs `duf -json` as you and shows each real disk with a bar, network shares behind a switch. duf 0.9.1's `-json` stats every mount whatever paths you give it, so it runs in the background with 10s in case a share is dead. **Traffic** is live: `linuxtweaks-updater-traffic@<interface>.service` runs `bandwhich --raw` as root, the tab shows the last 3 seconds per app, per address and per connection, and my polkit rule lets whoever sits at the desktop start and stop that one unit with no password. Leaving the tab stops it, 10 minutes is the most it runs.

| Source | What I took from it |
|---|---|
| [duf](https://github.com/muesli/duf) | `-json` output, the fields are in [mounts.go](https://github.com/muesli/duf/blob/master/mounts.go) |
| [bandwhich](https://github.com/imsnif/bandwhich) | needs root to sniff, `--raw` for machine friendly output |
| [bandwhich raw mode tests, v0.23.1](https://github.com/imsnif/bandwhich/tree/v0.23.1/src/tests/cases/snapshots) | the `process:`, `connection:` and `remote_address:` lines, a `Refreshing:` block a second |
| [systemd.exec(5)](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html) | `RuntimeDirectory=` and `RuntimeDirectoryPreserve=` for the file in /run |
| [systemd.service(5)](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) | `SuccessExitStatus=`, bandwhich gives 130 on SIGINT and that's the normal stop |
| [polkit(8)](https://www.freedesktop.org/software/polkit/docs/latest/polkit.8.html) | `org.freedesktop.systemd1.manage-units` and `action.lookup("unit")` in a rule |
| [duf in Fedora 44](https://mdapi.fedoraproject.org/f44/pkg/duf) | `duf` 0.9.1-3.fc44 is in Fedora, so it's a Requires |
| [packages.fedoraproject.org bandwhich](https://packages.fedoraproject.org/pkgs/bandwhich/) | 404, bandwhich isn't in Fedora. It's a Recommends, so it comes along when a repo has it |
| [Terra](https://github.com/terrapkg/packages/blob/frawhide/README.md) | Terra 44 has bandwhich 0.23.1-1.fc44. **⬇ Get bandwhich** runs their own install line (`--nogpgcheck` only for terra-release, that brings their key), then `dnf install -y bandwhich`, through my tweaks helper and one password. Only when you press it |
| [atim/bandwhich COPR](https://copr.fedorainfracloud.org/coprs/atim/bandwhich/) | no good, its last builds failed and nothing's built since Oct 2024 |

## 🌀 On Solus

### 🛡️ Health: AppArmor and the report
Solus uses AppArmor where Fedora uses SELinux, and eopkg's pending list where Fedora runs `dnf check`. The rest of Health and the 📋 Report… button are the same file on both, with the same known noise list. That's written up on the [Fedora page](#-health-and-the-report), with more to try.

After 8.2.59 Solus gets the **Background extras** card too, with one row: KMail. Solus Plasma comes with KMail, and its 6 mail agents start with Akonadi at every login even if you never set up mail, the same thing that froze my Fedora G4 at login. `eopkg remove` takes everything that depends on KMail with it, which on Solus is just Kontact. eopkg's dry run wants root, so the card works out that list itself from eopkg's own installed list in `/var/lib/eopkg/package`, no password. The helper then runs `eopkg remove --dry-run` as root before it removes anything, and stops if KOrganizer or the calendar side would go too.

| Source | What I used it for |
|---|---|
| [AppArmor](https://apparmor.net/) | The AppArmor card, and what a `DENIED` line means |
| [systemd-coredump](https://www.freedesktop.org/software/systemd/man/latest/systemd-coredump.html) | Solus has no coredumpctl, so the Crashes card always said none. Since 8.2.35 it reads the "dumped core" lines in the journal instead. Uninstalling doesn't clear a crash, so the card checks `COREDUMP_EXE` and leaves out programs that are gone, same code as Fedora. Clear and the crash log are the same on both too |
| [ddcutil: i2c permissions](https://www.ddcutil.com/i2c_permissions/) | Solus gives the monitor's i2c devices to whoever's logged in (uaccess), there's no `i2c` group to join |
| `man eopkg` | `remove` takes reverse dependencies with it, `--dry-run` only shows what would happen |
| [eopkg: remove.py](https://github.com/getsolus/eopkg/blob/main/pisi/operations/remove.py) | What the dry run prints, the package list on the line after "to satisfy dependencies:" |

#### Try it yourself

```bash
cat /sys/module/apparmor/parameters/enabled                    # Y means it's on
journalctl -b -k -o cat | grep -c 'apparmor="DENIED"'           # how often it blocked something this boot
journalctl --since -7d -t systemd-coredump -o cat | grep 'dumped core'   # crashes, no coredumpctl needed
getfacl -p /dev/i2c-1 | grep user:                              # you, not a group, can talk to the monitor
ddcutil getvcp 10                                               # your monitor's brightness, 0 to 100
```

### 📊 Disk space and 📶 Traffic tabs (6 Nov)
Same two tabs as AerynOS. **Disk space** runs `duf -json` as you and shows each real disk with a bar, network shares behind a switch. duf 0.9.1's `-json` stats every mount whatever paths you give it, so it runs in the background with 10s in case a share is dead. **Traffic** is live: `linuxtweaks-updater-traffic@<interface>.service` runs `bandwhich --raw` as root, the tab shows the last 3 seconds per app, per address and per connection, and my polkit rule lets whoever sits at the desktop start and stop that one unit with no password. Leaving the tab stops it, 10 minutes is the most it runs.

| Source | What I took from it |
|---|---|
| [duf](https://github.com/muesli/duf) | `-json` output, the fields are in [mounts.go](https://github.com/muesli/duf/blob/master/mounts.go) |
| [bandwhich](https://github.com/imsnif/bandwhich) | needs root to sniff, `--raw` for machine friendly output |
| [bandwhich raw mode tests, v0.23.1](https://github.com/imsnif/bandwhich/tree/v0.23.1/src/tests/cases/snapshots) | the `process:`, `connection:` and `remote_address:` lines, a `Refreshing:` block a second |
| [systemd.exec(5)](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html) | `RuntimeDirectory=` and `RuntimeDirectoryPreserve=` for the file in /run |
| [systemd.service(5)](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) | `SuccessExitStatus=`, bandwhich gives 130 on SIGINT and that's the normal stop |
| [polkit(8)](https://www.freedesktop.org/software/polkit/docs/latest/polkit.8.html) | `org.freedesktop.systemd1.manage-units` and `action.lookup("unit")` in a rule |
| [getsolus/packages](https://github.com/getsolus/packages/tree/main/packages) | `duf` 0.9.1 and `bandwhich` 0.23.1 are in the Solus repo, both are rundeps |

## 🪨 On AerynOS

### 📊 Disk space and 📶 Traffic tabs (6 Nov)
Two new tabs, AerynOS first. **Disk space** runs `duf -json` as you and shows each real disk with a bar, network shares behind a switch. duf 0.9.1's `-json` ignores the paths you give it and stats every mount, so it runs in the background and gets 10s in case a share is dead. **Traffic** is live: `linuxtweaks-updater-traffic@<interface>.service` runs `bandwhich --raw`, which writes a block every second, and the tab shows the last 3 seconds per app, per address and per connection. bandwhich sniffs packets so it needs root, my polkit rule lets whoever sits at the desktop start and stop that one unit with no password. Leaving the tab stops it, and it gives up by itself after 10 minutes. Both come in as rundeps, moss has them.

| Source | What it says |
|---|---|
| [duf](https://github.com/muesli/duf) | `-json` output |
| [duf mounts.go](https://github.com/muesli/duf/blob/master/mounts.go) | the json fields: mount_point, fs_type, device, total, free, used, inodes |
| [bandwhich](https://github.com/imsnif/bandwhich) | needs root or caps to sniff, `--raw` for machine friendly output |
| [bandwhich raw mode tests, v0.23.1](https://github.com/imsnif/bandwhich/tree/v0.23.1/src/tests/cases/snapshots) | the `process:`, `connection:` and `remote_address:` lines, one `Refreshing:` block a second |
| [systemd.exec(5)](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html) | `RuntimeDirectory=` and `RuntimeDirectoryPreserve=` for the file in /run |
| [systemd.service(5)](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) | `SuccessExitStatus=`, bandwhich gives 130 on SIGINT and that's the normal stop |
| [polkit(8)](https://www.freedesktop.org/software/polkit/docs/latest/polkit.8.html) | `org.freedesktop.systemd1.manage-units` and `action.lookup("unit")` in a rule |
| [findmnt(8)](https://man.archlinux.org/man/findmnt.8) | `--real` for real filesystems, `-t` for the share types |

---

[🏠 Wiki home](Home.md) · [⬆ Top](#top)
