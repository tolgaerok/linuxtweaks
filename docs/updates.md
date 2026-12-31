<a id="top"></a>

# 🫟 Updates

[🏠 Wiki home](Home.md) · [⬅ README](../README.md) · Jump to: [Fedora](#-on-fedora) · [Solus](#-on-solus) · [AerynOS](#-on-aerynos)

- **Checks in the background.** DNF or eopkg and Flatpak, every 30 minutes unless you pick something else, and straight after the PC wakes up. New updates show up within the hour
- **Honest when you're offline.** No internet and it says so, it never says "up to date" off an old list. Wifi back on and it checks straight away, no waiting for the next go
- **Security fixes stand out.** Grouped by how bad they are, the worst first: Critical, Important, Moderate, then Low, each a card filled in its colour. On Fedora it reads the advisories dnf already downloads, on Solus the security releases in the eopkg index. Nothing extra goes online
- **What changed in a package.** Everything waiting is in one window, a card per update, A to Z. The versions read old in yellow, a blue arrow, new in green. Click a DNF or eopkg one for its advisory and its changelog since your version
- **The icon tells you.** Red with a number when updates are waiting, orange when a reboot is needed, green when you're up to date, yellow while it checks
- **Popups that show you first.** *📦 Show updates* opens the list of what's waiting, and you install from there. *Later…* opens a small window to pick when I remind you, 1 hour to 2 days with − and +. It remembers your pick
- **Installs when you say so.** In its own window: the steps, a progress bar and dnf's or eopkg's own live output, its download bars moving like in a terminal. One password box that says what it's for. Afterwards it checks what really went in, so anything the package manager held back shows up with its reason instead of a fake "all done"
- **Spinning dots** whenever it's busy: checking, a password job, Apply, installing
- **Cleans up after.** A card for each thing left: reboot for a new kernel, restart services still running old code, remove packages nothing needs, compare changed config files (`.rpmnew` on Fedora, `.newconfig` on Solus). Each one gets the diff and a pick, keep yours or use the new one (yours saved as `.lt-old` on Solus, `.rpmold` on Fedora), and one Apply does the lot. The network ones aren't restarted after updates on Solus and AerynOS any more, they drop you offline
- **You pick which services restart.** A tick box each. The safe ones are ticked, the ones that cut something off (your internet, bluetooth, VPN, shares, containers) start unticked and say why. Nothing restarts till you press the button
- **Weekly maintenance, if you want it.** Cleans the package cache, trims the journal, runs SSD TRIM if your distro isn't already doing it
- **Keep logs up to.** How much disk the system journal may take. 500 MB holds weeks, out of the box it can grow to 4 GB
- **Quick reboot.** Plasma hangs on the way out sometimes and the reboot sits there 40s. On, it gets killed straight away
- **Sound when updates finish.** A little chime when the install window's done, so you can walk off. On out of the box

Updated somewhere else, a terminal or Discover? The tray watches the package database and checks again a few seconds after, so the dot goes green straight away. **Reboot required** goes as soon as you've rebooted, it doesn't wait for the next check.

## 🎩 On Fedora

### 📡 DNF and Flatpak
The Updates tab is mostly dnf5 and flatpak, run as you, with their output read line by line.

| Source | What I used it for |
|---|---|
| [dnf5 documentation](https://dnf5.readthedocs.io/en/latest/) | The starting point for every dnf command the app runs |
| [dnf5 check-upgrade](https://dnf5.readthedocs.io/en/latest/commands/check-upgrade.8.html) | What's waiting. `check-update` is the same command under its old name |
| [dnf5 advisory](https://dnf5.readthedocs.io/en/latest/commands/advisory.8.html) | Which updates are security fixes and how bad, as JSON |
| [dnf5 needs-restarting](https://dnf5.readthedocs.io/en/latest/dnf5_plugins/needs_restarting.8.html) | Reboot needed or not, and which services still run old code |
| [dnf5.conf](https://dnf5.readthedocs.io/en/latest/dnf5.conf.5.html) | `metadata_expire`, and how a repo decides its list is old |
| [Flatpak command reference](https://docs.flatpak.org/en/latest/flatpak-command-reference.html) | `flatpak remote-ls --updates` and `flatpak update` |
| [Bodhi](https://bodhi.fedoraproject.org/) | Fedora's update system, where the advisories come from |

The check. Fedora's updates list only counts as old after 6 hours, so I tell dnf an hour is enough, and a check you ask for always gets a fresh list:

```bash
dnf_fresh=(--setopt='*.metadata_expire=1h')
[ "$LINUXTWEAKS_UPDATER_MANUAL" = "1" ] && dnf_fresh=(--refresh)
dnf -y "${dnf_fresh[@]}" check-update </dev/null
```

The `-y` and `</dev/null` are there because dnf run as you keeps its own copy of repo keys and can stop to ask about one. Nobody sees that question in a background check.

#### Try it yourself

The same questions the app asks, by hand:

```bash
dnf check-upgrade                  # what's waiting
dnf advisory list --security       # which of those are security fixes
dnf needs-restarting -r            # does the last update need a reboot
flatpak remote-ls --updates        # Flatpak apps with an update
rpm -q --changelog firefox | head  # what changed in a package you have
```

### 🧱 Updates that don't go in
dnf can finish happily, exit code 0, and still not install something. It prints `Skipping packages with conflicts` and `Nothing to do`, and the update sits there "waiting" forever. Mine did on the laptop: an old RPM Fusion package (`vlc-plugins-freeworld`) needed x265 4.1, Negativo17 had 4.2, so dnf skipped x265 and everything that needed it. Since 8.2.31 the update window checks with rpm what really went in, and shows what dnf held back and dnf's own reason.

The other half: the count was 2 too many. Under `Obsoleting packages` dnf lists what an update *replaces* (gdk-pixbuf2 under libheif, the same version both sides). Those aren't updates.

| Source | What I used it for |
|---|---|
| [dnf5 upgrade](https://dnf5.readthedocs.io/en/latest/commands/upgrade.8.html) | `--best`, `--skip-broken` and why a skipped package isn't an error |
| [dnf5 check-upgrade](https://dnf5.readthedocs.io/en/latest/commands/check-upgrade.8.html) | The "Obsoleting packages" list and what it means |
| [dnf5 history](https://dnf5.readthedocs.io/en/latest/commands/history.8.html) | What a transaction really did |
| [dnf5 swap](https://dnf5.readthedocs.io/en/latest/commands/swap.8.html) and [distro-sync](https://dnf5.readthedocs.io/en/latest/commands/distro-sync.8.html) | Moving packages from one repo's build to another's |
| [RPM query formats](https://rpm-software-management.github.io/rpm/manual/queryformat.html) | `%{EPOCH}:%{VERSION}-%{RELEASE}`, so the app can compare versions properly |

The check after the install, in the update window. A package that's gone was replaced, that counts as done:

```python
out = subprocess.run(["rpm", "-q", "--qf", "%{NAME} %{EPOCH}:%{VERSION}-%{RELEASE}\n", *names], ...)
held = [r for r in rows if r[0] in have and bare(r[2]) not in have[r[0]]]
```

And in `check.sh`, stop counting at dnf's obsoletes list:

```awk
/^Obsoleting/ { obs = 1 } obs { next }
```

#### Try it yourself

Did your last update really install everything? What dnf did, then what's still waiting:

```bash
dnf history list | head -3                 # the last few transactions
dnf history info last | head -20           # what the last one really changed
dnf check-upgrade                          # anything still waiting?
```

What replaces what. Empty means nothing's being swapped:

```bash
dnf check-upgrade | sed -n '/Obsoleting/,$p'
```

Before and after, the way the app checks one package:

```bash
rpm -q --qf '%{NAME} %{EPOCH}:%{VERSION}-%{RELEASE}\n' bash
```

`(none):` means the package has no epoch. Most don't.

### 📶 Offline, and checking the second it's back
A check with no internet used to say "up to date". dnf couldn't reach a single repo, fell back on the old list, and the tray went green. Wrong, and the worst kind of wrong, because you stop looking. Now the check asks NetworkManager first, the way Discover does: State 70 is online for real, wifi off leaves it on 50 while Tailscale and `lo` still look up. Not 70 and it doesn't even try, it says no internet and the old lists stay.

The other half is coming back. The tray listens to NetworkManager on D-Bus, and the moment State goes back to 70 it checks straight away, after a good check too. Only a check under 2 minutes ago counts as enough, NM's own internet test every 5 minutes can flick it off and on. No sitting out the 5 minute retry. Fedora's own connectivity check (`NetworkManager-config-connectivity-fedora`) is what makes "wifi up but no internet" drop to 60 too, so that comes back right as well.

| Source | What I used it for |
|---|---|
| [NetworkManager D-Bus types: NMState](https://networkmanager.dev/docs/api/latest/nm-dbus-types.html) | 70 is `CONNECTED_GLOBAL`, 60 is `CONNECTED_SITE`, 50 is `CONNECTED_LOCAL` |
| [NetworkManager.conf: connectivity](https://networkmanager.dev/docs/api/latest/NetworkManager.conf.html) | How NM checks it can really reach the internet, and how often |
| [dnf5.conf](https://dnf5.readthedocs.io/en/latest/dnf5.conf.5.html) | `retries=2` and `timeout=15`, so a flaky line gets a second go but a dead one doesn't hang the check |
| [QDBusConnection](https://doc.qt.io/qt-5/qdbusconnection.html) | The tray hearing NM's `StateChanged` |
| [org.freedesktop.NetworkManager](https://networkmanager.dev/docs/api/latest/gdbus-org.freedesktop.NetworkManager.html) | `State` is the one to go by for "is the internet there", `StateChanged` isn't deprecated |

The check, before dnf goes anywhere near the internet:

```bash
st=$(busctl get-property org.freedesktop.NetworkManager /org/freedesktop/NetworkManager \
	org.freedesktop.NetworkManager State 2>/dev/null) || return 0
[ "$st" = "u 70" ]
```

#### Try it yourself

```bash
busctl get-property org.freedesktop.NetworkManager /org/freedesktop/NetworkManager org.freedesktop.NetworkManager State
nmcli networking connectivity        # full, limited, portal or none
```

Turn the wifi off and run the first one again, it drops from `u 70`. That's all the tray waits for.

### 🔁 Restarting services after an update
After an update some services still run the old code from before it. The upgrade window lists them under **Still running old code**, with a tick box each. The safe ones are ticked. The ones that cut something off start unticked with an orange line saying why: your internet, bluetooth, VPNs and Tailscale, network shares, docker, podman and VMs. Nothing restarts by itself, you press **Restart ticked** or **Restart all**. Your login screen, dbus, logind and polkit never show up at all, restarting those logs you out or worse.

I looked at how the others do it first. Fedora's own `needs-restarting` only lists them. needrestart asks by default, and its `override_rc` list of "don't restart these" is where most of my careful list comes from. arch-update on CachyOS asks with numbers.

| Source | What I used it for |
|---|---|
| [dnf5 needs-restarting](https://dnf5.readthedocs.io/en/latest/dnf5_plugins/needs_restarting.8.html) | `-s`, which services still run old code |
| [needrestart](https://github.com/liske/needrestart) | Its `override_rc` list in `needrestart.conf`, the services it won't touch without asking |
| [arch-update](https://github.com/Antiz96/arch-update) | How CachyOS asks, numbers, 0 for all, Enter for none |
| [systemctl](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html) | `restart` for each one you ticked, as root through my helper and one password box |

#### Try it yourself

```bash
dnf needs-restarting -s        # services still running old code
dnf needs-restarting -r        # does the PC itself need a reboot
```

### 🆕 A new LinuxTweaks within seconds
A new version used to show up at the next update check, and with checks once a week that could be days. Now the tray takes one tiny look every 30 seconds, whatever your check interval. On my tailnet it reads my repo's file list, 538 bytes. Off it, the version badge in this README on raw GitHub. Only when that says something newer does the real check run, with downloads and signatures.

Why not the GitHub API every 30 seconds? It's 60 requests an hour without a login, and a "not modified" answer still counts. Raw GitHub has no limit like that but caches for 5 minutes (`max-age=300`), so worst case it's 5 minutes behind. It gives an ETag, so when nothing changed the answer is a 304 with no body at all.

| Source | What I used it for |
|---|---|
| [GitHub REST API: rate limits](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api) | 60 an hour unauthenticated, why the 30 second look stays off the API |
| [MDN: conditional requests](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Conditional_requests) | ETag, `If-None-Match` and the 304 |
| [nginx autoindex](https://nginx.org/en/docs/http/ngx_http_autoindex_module.html) | My repo's plain file list, the cheapest thing to read |

#### Try it yourself

The badge, then the same again with its ETag. The second one comes back `304` and empty:

```bash
url=https://raw.githubusercontent.com/tolgaerok/linuxtweaks/main/README.md
etag=$(curl -sI "$url" | grep -i '^etag' | cut -d' ' -f2 | tr -d '\r')
curl -s "$url" | grep -o 'badge/Version-[0-9.]*'
curl -s -o /dev/null -w '%{http_code}\n' -H "If-None-Match: $etag" "$url"
```

### 🔔 Sound when updates finish
A little chime when the install window's done, so you can walk off and still know. On by default, a switch in Settings, switching it on plays it once so you hear what you'll get. Not when you cancel the password box.

| Source | What I took from it |
|---|---|
| [Zulip THIRDPARTY](https://github.com/zulip/zulip/blob/main/docs/THIRDPARTY) | `stairs` is Stefan Mertens' from Zulip's notification sounds, CC0, so it can go in a GPL package |
| [pw-cat(1)](https://docs.pipewire.org/page_man_pw-cat_1.html) | `pw-play` plays what libsndfile plays, `--media-role=Notification` so it goes with your other notification sounds |
| [pipewire-utils, Fedora 44](https://packages.fedoraproject.org/pkgs/pipewire/pipewire-utils/fedora-44.html) | where `pw-play` comes from on Fedora |
| [paplay(1)](https://man.archlinux.org/man/paplay.1) | the fallback when there's no `pw-play` |
| [QSoundEffect](https://doc.qt.io/qt-6/qsoundeffect.html) | Qt's own player is for wav, so not that |
| [freedesktop sound naming](http://specifications.freedesktop.org/sound-naming/latest/) | no plain "complete" sound in the theme, so I ship my own file |

### 📝 Changed config files, Fedora (7 Dec)
The Solus Compare window on Fedora: each `.rpmnew` gets the diff, a pick made for you and keep yours / use the new one / later, one Apply for the lot. Use the new one keeps yours as `.rpmold`.

| Source | What I took from it |
|---|---|
| [RPM spec, %config(noreplace)](https://rpm-software-management.github.io/rpm/manual/spec.html) | rpm only leaves an `.rpmnew` when you changed the file, so lines only yours have are your own change |

## 🌀 On Solus

### 🛠️ eopkg: updates and history
| Source | What I used it for |
|---|---|
| [Package management basics](https://help.getsol.us/docs/user/package-management/basics) | `eopkg up`, `lu`, `it`, `rm`, `history` |
| [Repository management](https://help.getsol.us/docs/user/package-management/repo-management) | The Solus repo and its index |
| [eopkg](https://github.com/getsolus/eopkg) | How it works inside, and `/var/lib/eopkg/package`, its install database |
| [systemd.unit: StartLimitBurst=](https://www.freedesktop.org/software/systemd/man/latest/systemd.unit.html#StartLimitIntervalSec=interval) | Why the index refresh lost its `Restart=` and start limit. Start limits count the starts you ask for too, so the 4th Check for updates in 5 minutes on flaky wifi got refused |

The tray reads the repo index and the install database as you, no root and no eopkg on every click. Since 8.2.33 the update window checks that database after an install, and shows anything that didn't get its new version instead of saying it all went in.

#### Try it yourself

```bash
eopkg lu                         # what's waiting
eopkg history -l 3               # the last 3 things eopkg did
eopkg list-pending               # anything installed but not set up yet
eopkg info linuxtweaks-updater   # version and release you have
```

**Count your packages** and see how eopkg remembers each one, a folder named `name-version-release`:

```bash
ls /var/lib/eopkg/package | wc -l
ls /var/lib/eopkg/package | grep -E '^(bash|linux-current)-'
```

### 📶 Offline on Solus
Same idea as Fedora, done eopkg's way. The Solus journal showed it plain: `eopkg update-repo` with no internet exits 1 with `Failed to resolve 'cdn.getsol.us'`, and the old check said "using the one on disk" and worked out new lists from the old index. Now:

- **NetworkManager not at State 70?** The check doesn't even start, says no internet, and the old lists stay
- **The refresh fails with a getsol.us network error while NM says online?** One more go after 5 seconds, then "the internet dropped out" and it tries again in a minute
- **New lists only when everything answered.** They're written to `.check.new` first and only moved in when eopkg and Flatpak both gave a real answer
- **polkit says no to the refresh** (not at the desktop, not an admin)? It still reads the index on disk, failing every check for that helps nobody
- **Back online** checks straight away, the tray hears NetworkManager go back to 70. After a good check too, unless one finished under 2 minutes ago

Solus has NetworkManager's own internet check on out of the box, it asks getsol.us every 5 minutes. So wifi still up but the internet gone drops State to 60 too, and coming back sets off the check.

| Source | What I used it for |
|---|---|
| [NetworkManager D-Bus types: NMState](https://networkmanager.dev/docs/api/latest/nm-dbus-types.html) | 70 online, 60 site only, 50 local only |
| [NetworkManager.conf: connectivity](https://networkmanager.dev/docs/api/latest/NetworkManager.conf.html) | `uri`, `response` and `interval`, what Solus sets in its own conf file |
| [Flatpak command reference](https://docs.flatpak.org/en/latest/flatpak-command-reference.html) | `remote-ls --updates`, the honest answer offline. `flatpak update` said "Nothing to update" with no internet |

#### Try it yourself

```bash
cat /usr/lib/NetworkManager/conf.d/20-connectivity-solus.conf   # Solus's own internet check
nmcli networking connectivity                                    # full, limited, portal or none
busctl get-property org.freedesktop.NetworkManager /org/freedesktop/NetworkManager org.freedesktop.NetworkManager State
```

### 🔔 Sound when updates finish

Same as on Fedora, see above.

### 📝 Changed config files
The Compare window after updates and on Health. Keep yours or use the new one for each `.newconfig`, one Apply.

| Source | What I took from it |
|---|---|
| [eopkg atomicoperations.py](https://github.com/getsolus/eopkg/blob/main/pisi/atomicoperations.py) | `rename_configs()` only makes a `.newconfig` when you changed the file, yours stays put. nothing ever cleans them up, so the tray offers it |
| [Solus configuration files](https://help.getsol.us/docs/user/software/configuration_files/) | your `/etc` changes are kept through updates, defaults live in `/usr/share/defaults` |
| [systemd.service(5), TimeoutStopFailureMode](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) | `abort` sends SIGABRT when a stop times out, that's why a slow NetworkManager restart showed up as a crash. the network ones are out of the restart list now |

## 🪨 On AerynOS

### 🛠️ moss: updates and states
| Source | What I used it for |
|---|---|
| [moss state management](https://aerynos.com/users/system-management/moss-state-management/) | sync, states and going back to one |
| [General FAQ](https://aerynos.com/faq/general-faq/) | A new kernel needs a reboot |
| [os-tools: cli/pkg/list.rs](https://raw.githubusercontent.com/aerynOS/os-tools/7630acf727195fba7cac4bdb76cbe8bdb25aad73/moss/src/cli/pkg/list.rs) | What `moss list sync` prints: `name ver-rel => ver-rel - summary`, that's the line the tray reads |
| [os-tools: client/install.rs](https://raw.githubusercontent.com/AerynOS/os-tools/3d9f9fa58075e01270587296181dc96f7c3fb94a/moss/src/client/install.rs) | moss only installs names from a repo, never a file you hand it |

The check is split in two. A root unit does `moss repo update`, and my polkit rule lets you start just that unit. Then the tray runs `moss list sync` as you to see what's waiting. Installing is `sudo moss sync -u -y`, which refreshes the index first and does the lot in one new state.

moss has no orphan list like eopkg did. Every sync is a new state instead, so the Kernels tab has a **States** card: go back to an older one, or tidy away everything past the newest 5. **Reboot needed** compares the state you booted with the one that's active now, because moss doesn't keep an install date per package. After an update the clean step runs `moss cache prune`, which only drops downloads no state uses any more.

Two things checked for the state names: moss never reuses a state number once it's gone, so a name can't land on a new state. The state table uses SQLite AUTOINCREMENT, source [moss/src/db/state/mod.rs](https://raw.githubusercontent.com/AerynOS/os-tools/main/moss/src/db/state/mod.rs) (checked on main, not the 0.26.10 tag). And `moss state list` doesn't always show every state in the database, so the tray only drops names for states it saw before a tidy and that are gone after.

#### Try it yourself

```bash
moss list sync               # what's waiting
moss state list              # every state, newest first
moss state active            # the one you're on   (0.26.10: moss state get-active)
moss info linuxtweaks-updater   # version and release you have, and any others moss can see
```

**Go back to an older state.** This one changes things. You can go forward again the same way, and a kernel change still needs a reboot:

```bash
sudo moss state activate 35
```

### 🔀 The new moss commands (0.26.10)
moss 0.26.10 renamed most of its commands and kept no aliases. LinuxTweaks asks `moss pkg --help` once: if it works it's the new moss, if it errors it's the old one. `lib/moss.sh` and `tray/moss_cli.py` hand out the right words for either, so the same build works on both.

| Old (0.26.8) | New (0.26.10) |
|---|---|
| `moss install` | `moss pkg add` |
| `moss remove --dry-run` | `moss pkg remove --dry-run` |
| `moss info` | `moss pkg info` (one name only) |
| `moss extract -o` | `moss pkg extract --output-dir` |
| `moss state active` | `moss state get-active` (just a number) |
| `moss state query` | `moss state info` |
| `moss state prune -k 10` | `moss state remove -k 10` |
| `moss index <folder>` | `moss index -i <folder>` |

| Source | What I took from it |
|---|---|
| [aerynOS/recipes#2982](https://github.com/aerynOS/recipes/pull/2982) | moss 0.26.8 to 0.26.10, merged 23 Oct, and it says it breaks `moss index` and `moss inspect` |
| [aerynOS/os-tools#196](https://github.com/aerynOS/os-tools/issues/196) | Why: the system model, and `state prune` turned into `state remove -k` |
| [cli.rs @ 7630acf](https://raw.githubusercontent.com/aerynOS/os-tools/7630acf727195fba7cac4bdb76cbe8bdb25aad73/moss/src/cli.rs) | The old names are gone. `-y` is still global, `--yes-all` isn't |
| [cli/pkg.rs @ 7630acf](https://raw.githubusercontent.com/aerynOS/os-tools/7630acf727195fba7cac4bdb76cbe8bdb25aad73/moss/src/cli/pkg.rs) | `pkg add`, `pkg remove --dry-run`, `pkg info`, `pkg extract --output-dir` with no `-o` |
| [cli/state.rs @ 7630acf](https://raw.githubusercontent.com/aerynOS/os-tools/7630acf727195fba7cac4bdb76cbe8bdb25aad73/moss/src/cli/state.rs) | `state get-active`, `state info <id>`, `state remove -k`, and `state list` shows the active one twice |
| [cli/index.rs @ 7630acf](https://raw.githubusercontent.com/aerynOS/os-tools/7630acf727195fba7cac4bdb76cbe8bdb25aad73/moss/src/cli/index.rs) | `moss index -i <dir>`, a plain folder doesn't work any more |
| [os-tools 7630acf...3b6dd70](https://github.com/aerynOS/os-tools/compare/7630acf727195fba7cac4bdb76cbe8bdb25aad73...3b6dd701f3c0293fba8e027eac51d5c97abf6775) | The recipe moved on to 3b6dd70. One commit, `pkg inspect` is just `inspect` again, nothing LinuxTweaks uses |

#### Try it yourself

Which moss have you got?

```bash
moss version
moss pkg --help >/dev/null 2>&1 && echo "new moss" || echo "old moss"
```

### 🧱 Old states that won't read
This one bit me on 24 Oct. I was rebuilding LinuxTweaks a lot on my own box and half my states started saying

```
Error: state: client: No metadata found for package "f6aa63dd..."
```

Every Install state was broken and every Remove state was fine. My install takes the old LinuxTweaks out and puts the new one in, so each go makes two states. The Remove one doesn't have LinuxTweaks in it at all, the Install one does.

Here's why. moss knows every package in a state by the stone's sha256, not by its name. That hash is the package id. For the active state it reads the install db, for any other state it looks the hash up in the repo indexes. If the stone isn't in any index any more, you get "No metadata found". I was breaking it two ways:

1. My install deleted the old stone from my local repo before running `moss index`, so the old hash was gone straight away
2. I kept rebuilding on the same version and release, so every build was `linuxtweaks-updater-1.0.8-9-1-x86_64.stone` with different insides and a new hash

Pruning down to 3 states every update only hides it. Bumping by 10 doesn't do anything special either, the release just has to change on every build, so a bump of 1 does it. The old stones have to stay in an index somewhere too, one build per index, and that's the next section.

| Source | What I took from it |
|---|---|
| [cli/state.rs @ 3d9f9fa](https://raw.githubusercontent.com/AerynOS/os-tools/3d9f9fa58075e01270587296181dc96f7c3fb94a/moss/src/cli/state.rs) | `state query` looks every package up with `resolve_package` |
| [client/mod.rs @ 3d9f9fa](https://raw.githubusercontent.com/AerynOS/os-tools/3d9f9fa58075e01270587296181dc96f7c3fb94a/moss/src/client/mod.rs) | Only the active state gets the install db, old states go to the repos |
| [registry/plugin/active.rs @ 3d9f9fa](https://raw.githubusercontent.com/AerynOS/os-tools/3d9f9fa58075e01270587296181dc96f7c3fb94a/moss/src/registry/plugin/active.rs) | The install db only answers for what's in the active state |
| [registry/mod.rs @ 3d9f9fa](https://raw.githubusercontent.com/AerynOS/os-tools/3d9f9fa58075e01270587296181dc96f7c3fb94a/moss/src/registry/mod.rs) | Repos get sorted by priority, and `MissingMetadata` is the "No metadata found" error |
| On my box | `/.moss/db/install` (table `meta`) and `/.moss/db/state` (table `state_selections`) are sqlite. `package_id` in a state is the stone's sha256 |

3d9f9fa is the commit my moss 0.26.8 was built from (`moss version` says so).

#### Try it yourself

**Find any broken states.** Only reads:

```bash
for s in $(moss state list | awk '/^State/ {print $2}' | tr -d '#'); do
    if moss state query "$s" 2>&1 | grep -q "No metadata found"; then
        echo "state $s: broken"
    else
        echo "state $s: ok"
    fi
done
```

(on 0.26.10 swap `state query` for `state info`)

**Throw the broken ones out.** This one changes things and you can't undo it, so check the numbers first. It's what I did:

```bash
sudo moss state remove 24 26 28 30 32 33
```

**See the hash moss uses for a package.** Needs `sqlite3`, reads only:

```bash
sqlite3 -readonly "file:/.moss/db/install?immutable=1" \
  "select package, version_identifier, source_release from meta where name = 'linuxtweaks-updater'"
```

### 🏠 My own moss repo on your pc
moss only installs by name from a repo, never a file. So LinuxTweaks has its own little repo on the pc, `/var/lib/linuxtweaks-updater/repo`, called `linuxtweaks-local` at priority 100. An update from the tray checks my signature first, then `lib/local_repo.sh` drops the stone in there, runs `moss index`, and moss takes the old one out and puts the new one in. If the new one won't go in, it goes back to the state from before.

The old builds have to stay readable too, and here's the catch: one index only ever holds one build of a package. `moss index` keeps the newest release and quietly drops the rest. I found that the hard way, my first go put all the old ones in one `repo-old` and the oldest states broke again after the next release. So now every old build gets its own folder, `/var/lib/linuxtweaks-updater/repo-old/1.0.9-10/` and so on, and its own repo, `linuxtweaks-old-1_0_9-10` at priority 1. moss turns anything in a repo name that isn't a letter, a number or `-` into `_` ([repository/mod.rs](https://raw.githubusercontent.com/AerynOS/os-tools/3d9f9fa58075e01270587296181dc96f7c3fb94a/moss/src/repository/mod.rs)), so the dots go. They're only there so old states still read, the newest at 100 always wins.

An old build goes once no state uses it any more. `local_repo.sh` reads that out of moss's own dbs, so when you prune states their old LinuxTweaks builds and repos go with them. The root refresh that runs before every check does `local_repo.sh --old-only` first, so it all comes right on the next check, whatever LinuxTweaks did the last install.

A new pc gets its first LinuxTweaks straight from my GitHub repo, and that only keeps the newest. So on an update `local_repo.sh` also looks in moss's download cache for any of my stones a state still uses and copies them into repo-old. moss keeps them there named by their sha256, `/.moss/cache/downloads/v1/<first 5>/<last 5>/<sha256>`, and `moss cache prune` leaves alone anything a state still needs.

Two more guards: my build script puts the release up by itself if that version and release was built already, and `local_repo.sh` won't take a different build under a name it already has.

| Source | What I took from it |
|---|---|
| [Basic workflow](https://aerynos.com/packaging/workflow/basic-workflow/) | A local repo is just a folder of stones with a `stone.index` from `moss index` |
| [client/index.rs @ 3d9f9fa](https://raw.githubusercontent.com/AerynOS/os-tools/3d9f9fa58075e01270587296181dc96f7c3fb94a/moss/src/client/index.rs) | "dupes by keeping the latest release", one build per package in an index, so one repo per old build |
| [client/sync.rs @ 3d9f9fa](https://raw.githubusercontent.com/AerynOS/os-tools/3d9f9fa58075e01270587296181dc96f7c3fb94a/moss/src/client/sync.rs) | sync takes `by_name(...).next()` with no release compare, the repo priority decides |
| [client/install.rs @ 3d9f9fa](https://raw.githubusercontent.com/AerynOS/os-tools/3d9f9fa58075e01270587296181dc96f7c3fb94a/moss/src/client/install.rs) | Install takes the first hit too, "First only, pre-sorted" |
| [registry/mod.rs @ 3d9f9fa](https://raw.githubusercontent.com/AerynOS/os-tools/3d9f9fa58075e01270587296181dc96f7c3fb94a/moss/src/registry/mod.rs) | Repos get sorted by priority, highest first |

#### Try it yourself

```bash
moss repo list                             # linuxtweaks-local [100] and a linuxtweaks-old-1_0_9-10 style [1] for each old build
ls /var/lib/linuxtweaks-updater/repo       # only the newest
ls /var/lib/linuxtweaks-updater/repo-old   # a folder for every old build a state still uses
```

**Doing the same for your own app.** Changes things, it adds a repo. Bump the release every build, keep the newest alone, and give every old build its own folder and repo, one build per index:

```bash
sudo mkdir -p /var/lib/myapp/repo-old/1.0.8-9
sudo mv /var/lib/myapp/repo/myapp-1.0.8-9-1-x86_64.stone /var/lib/myapp/repo-old/1.0.8-9/
sudo moss index -i /var/lib/myapp/repo-old/1.0.8-9      # 0.26.8: sudo moss index <folder>
sudo moss repo add myapp-old-1_0_8-9 file:///var/lib/myapp/repo-old/1.0.8-9/stone.index -p 1
```

---

[🏠 Wiki home](Home.md) · [⬆ Top](#top)

## 🟢 Green dot on the download bar

the live output bar had a hole in it where done meets not done, so there's a green dot there now that moves along. eopkg on Solus, dnf5 and flatpak on Fedora, moss and flatpak on AerynOS, flatpak only on Aurora (its image update draws no bar).

- [rich progress_bar.py](https://github.com/Textualize/rich/blob/master/rich/progress_bar.py), the half bar eopkg draws
- [dnf5 progress.cpp](https://github.com/rpm-software-management/dnf5/blob/5.4.10.0/libdnf5-cli/progressbar/widgets/progress.cpp)
- [flatpak-cli-transaction.c](https://github.com/flatpak/flatpak/blob/1.18.6/app/flatpak-cli-transaction.c)
- [moss fetch.rs](https://github.com/AerynOS/os-tools/blob/main/moss/src/client/fetch.rs)
