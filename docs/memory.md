<a id="top"></a>

# 🧠 Memory

[🏠 Wiki home](Home.md) · [⬅ README](../README.md) · Jump to: [Fedora](#-on-fedora) · [Solus](#-on-solus) · [AerynOS](#-on-aerynos)

Compressed swap in RAM (zram) and how eagerly Linux uses it: size, compression and swappiness, with **Recommended** and a **What these mean** button that explains every setting in plain words. Under it, **Desktop tweaks**: smooth big file copies, more file watchers for big projects, a safety net for kernel crashes, and **No freeze when RAM runs out**, which keeps what you used in the last second in RAM so a full RAM closes the biggest app instead of locking up the PC. At the bottom, **Browser in RAM**: one switch moves your Firefox or LibreWolf profile into RAM, so cookies, history and tabs stop hitting the disk. It's saved back the moment you close the browser, every minute while it's open and when you log out, no password, and turning it off puts the profile back where it was. Flatpak Firefox and LibreWolf work too, it gives them access to /dev/shm and takes it back off when you switch off. **Cache in RAM too**, under a browser that's in RAM, keeps its page cache in RAM and saves open tabs every minute instead of every 15 seconds, so even less hits the disk. The card shows what's been written to disk this week.

## 🎩 On Fedora

### 🧠 Memory: zram and sysctl
| Source | What I used it for |
|---|---|
| [Kernel: zram](https://docs.kernel.org/admin-guide/blockdev/zram.html) | What zram is and how compression works |
| [zram-generator](https://github.com/systemd/zram-generator) | The config file Fedora uses for zram |
| [Fedora: SwapOnZRAM](https://fedoraproject.org/wiki/Changes/SwapOnZRAM) | Why Fedora went with zram, and its defaults |
| [Kernel: vm sysctl](https://docs.kernel.org/admin-guide/sysctl/vm.html) | `swappiness`, `page-cluster`, `dirty_bytes`, `vfs_cache_pressure`, the watermarks |
| [Kernel: fs sysctl](https://docs.kernel.org/admin-guide/sysctl/fs.html) | `inotify` file watchers |
| [Kernel: kernel sysctl](https://docs.kernel.org/admin-guide/sysctl/kernel.html) | `panic` and `sysrq`, the safety net |
| [Kernel: transparent hugepages](https://docs.kernel.org/admin-guide/mm/transhuge.html) | `always` vs `madvise`, for the GPU tab's hugepages switch |
| [Kernel: multi-gen LRU](https://docs.kernel.org/admin-guide/mm/multigen_lru.html) | `min_ttl_ms`. 1000 keeps what you used in the last second in RAM, the kernel docs say it stops the freezes when RAM runs out. That's **No freeze when RAM runs out** |
| [tmpfiles.d](https://www.freedesktop.org/software/systemd/man/latest/tmpfiles.d.html) | It's sysfs, gone at reboot, so a `w-` line sets it again every boot |
| [AI-2](https://github.com/ProWoos-Devs/ai-2) | Where the multi-gen LRU idea came from, its boot-tuning.sh. MIT |
| [Arch Wiki: zram](https://wiki.archlinux.org/title/Zram) | Why swappiness above 100 makes sense with zram |
| [Arch Wiki: sysctl](https://wiki.archlinux.org/title/Sysctl) | Sensible values and what they cost |

What the Memory tab writes for zram:

```ini
[zram0]
zram-size = ram * 50 / 100
compression-algorithm = zstd
```

#### Try it yourself

```bash
zramctl                          # your zram: size, compression, how much is in it
swapon --show                    # every swap you have
sysctl vm.swappiness             # how keen Linux is to swap
sudo sysctl vm.swappiness=150    # change it till the next boot
free -h                          # memory and swap in use
cat /sys/kernel/mm/transparent_hugepage/enabled   # hugepages: the one in brackets is on
cat /sys/kernel/mm/lru_gen/enabled               # 0x0007 means the multi-gen LRU is fully on
cat /sys/kernel/mm/lru_gen/min_ttl_ms            # 1000 with No freeze on, 0 without
```

### 🦊 Browser in RAM (9 Nov)
New card at the bottom of the Memory tab, one switch for Firefox and one for LibreWolf. It moves the profile into `/dev/shm`, leaves a link where it was and renames the real one to `<profile>.disk`. `linuxtweaks-updater-browser-ram@<browser>.service` (a user unit, oneshot that stays up) brings it in at login and saves one last time at logout, `linuxtweaks-updater-browser-ram-save@<browser>.timer` saves every minute (5 at first, too long to lose), and `linuxtweaks-updater-browser-ram-watch@<browser>.service` saves, moves in or puts it back the second the browser closes. All as you, no password. Saving is plain rsync like profile-sync-daemon, the `-wal` files go with their databases. I tried `sqlite3 .backup` first, but Firefox opens its databases with SQLite's unix-excl locking, so on my box 12 of them (places, cookies and the rest) were locked to everyone else, each one waited 5s and failed, a save took 30s+. Now it's under a second. It won't switch on under 4 GB of RAM or without twice the profile free in /dev/shm, never touches an open profile, and after a reboot only fills /dev/shm when it's empty. Flatpak browsers are left alone, they get their own /dev/shm. Idea from Odyssey Linux's [odyssey-browser-ram](https://code.odysseylinux.org/nobody/odyssey-browser-ram) (GPL-3.0), theirs is runit and Zen only.

**21 Dec:** if the browser got killed between the move and the link, the profile folder could go missing. Now the move takes a lock and a recover step puts the `.disk` folder back under its own name at start. Same file on all 3.

| Source | What I took from it |
|---|---|
| [odyssey-browser-ram](https://code.odysseylinux.org/nobody/odyssey-browser-ram) | the idea, link + disk copy, the low RAM check. Their `sqlite3 .backup` save doesn't work on Firefox while it's open |
| [profile-sync-daemon](https://github.com/graysky2/profile-sync-daemon) | the same thing done with a link and rsync, Firefox 147+ uses the XDG folder, back up before first use |
| [systemd.service(5)](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) | `Type=oneshot` with `RemainAfterExit=yes` stays active, `ExecStop=` only runs if it started fine |
| [systemd.timer(5)](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html) | `OnActiveSec=` and `OnUnitActiveSec=`, a timer starts the service with its own name |
| [systemd.special(7)](https://www.freedesktop.org/software/systemd/man/latest/systemd.special.html) | `default.target` is what the user manager starts at login |
| [logind.conf(5)](https://www.freedesktop.org/software/systemd/man/latest/logind.conf.html) | `RuntimeDirectorySize` is 10% of RAM, too small for a profile, so /dev/shm. `UserStopDelaySec` is when the logout save runs |
| [tmpfs](https://www.kernel.org/doc/html/latest/filesystems/tmpfs.html) | a tmpfs is half the RAM unless told otherwise |
| [Mozilla bug 1650201](https://bugzilla.mozilla.org/show_bug.cgi?id=1650201) | mozStorage uses the unix-excl VFS, why `.backup` from outside waited and failed on Firefox's databases |
| [SQLite locking_mode](https://www.sqlite.org/pragma.html#pragma_locking_mode) | an exclusive lock is held till the connection closes |
| [SQLite WAL](https://www.sqlite.org/wal.html) | the `-wal` file is part of the database and has to go with it, `-shm` is only a lookup index that's deleted when the last connection closes |
| [rsync(1)](https://man.archlinux.org/man/rsync.1) | `--delay-updates` puts all the changed files in place at the end |
| [Mozilla bug 259356](https://bugzilla.mozilla.org/show_bug.cgi?id=259356) | Firefox 147 puts new profiles in `~/.config/mozilla/firefox`, old ones stay in `~/.mozilla` |
| [flatpak-metadata(5)](https://man7.org/linux/man-pages/man5/flatpak-metadata.5.html) | `shm` is what gives an app the host's /dev/shm, so a flatpak doesn't see it |
| [systemd.special(7)](https://www.freedesktop.org/software/systemd/man/latest/systemd.special.html) | `graphical-session-pre.target` is for setting things up before the desktop session starts |
| [plasma-core.target](https://lxr.kde.org/source/plasma/plasma-workspace/startkde/systemd/plasma-core.target) | Plasma waits for `graphical-session-pre.target` first, so the profile's in RAM before Firefox comes back with the session (10 Nov, Alex's never moved in) |
| [org.freedesktop.systemd1(5)](https://www.freedesktop.org/software/systemd/man/latest/org.freedesktop.systemd1.html) | `NeedDaemonReload` says a unit's file changed on disk, so after a LinuxTweaks upgrade it reloads and restarts the watcher and timer by itself |
| [systemctl(1)](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html) | `try-restart` only restarts units that are already running, the Fedora RPM uses it after an upgrade |
| [flatpak-override(1)](https://docs.flatpak.org/en/latest/flatpak-command-reference.html) | `--device=shm` gives a flatpak the host's /dev/shm (1.6.1 and up), `--nodevice=shm` takes it back, only if I set it |
| [LibreWolf settings](https://librewolf.net/docs/settings/) | `librewolf.overrides.cfg` next to profiles.ini, read at every start, flatpak profile in `~/.var/app/io.gitlab.librewolf-community/.librewolf` |
| [StaticPrefList.yaml](https://raw.githubusercontent.com/mozilla-firefox/firefox/main/modules/libpref/init/StaticPrefList.yaml) | the 4 Cache in RAM too prefs and their defaults, memory cache size is in KB, session interval in ms (15000) |
| [Mozilla bug 77975](https://bugzilla.mozilla.org/show_bug.cgi?id=77975) | user.js values land in prefs.js and stay, so off takes them out of prefs.js too |
| [rsync(1)](https://download.samba.org/pub/rsync/rsync.1) | `--inplace` leaves a half written file if it's cut off and clashes with `--delay-updates`, so saves stay whole files |

## 🌀 On Solus

### 🧠 Memory: no freeze when RAM runs out
The Memory tab's **No freeze when RAM runs out** works on Solus too. Its kernel has the multi-gen LRU fully on (`0x0007`), and systemd-tmpfiles sets `min_ttl_ms` again every boot. The only change from Fedora: no `restorecon`, Solus has no SELinux. The sources are on the [Fedora page](#-memory-zram-and-sysctl).

```bash
cat /sys/kernel/mm/lru_gen/enabled       # 0x0007 on Solus out of the box
cat /sys/kernel/mm/lru_gen/min_ttl_ms    # 1000 with the switch on
```

### 🦊 Browser in RAM (9 Nov)

Same as on Fedora, see above.

## 🪨 On AerynOS

### 🦊 Browser in RAM (9 Nov)

Same as on Fedora, see above.

---

[🏠 Wiki home](Home.md) · [⬆ Top](#top)
