<a id="top"></a>

# 🪨 AerynOS

[🏠 Wiki home](Home.md) · [⬅ README](../README.md)

**What I read to bring LinuxTweaks to AerynOS, and the moss stuff I had to dig out of the source myself.**


</div>

---

The AerynOS build is the Solus one moved over. Same tray, same tabs, same Nord look, but moss under it instead of eopkg, a `stone.yaml` built with boulder instead of `package.yml` and solbuild, and PyQt6 because AerynOS has no PyQt5 at all. The tray, the window, systemd, polkit, the desktop standards and the Health report are shared, so they're written up once on the [Fedora page](fedora.md). This page is what's different on AerynOS.

AerynOS moves fast and the docs are behind moss in places, so a lot of what's here I checked in the moss source ([os-tools](https://github.com/AerynOS/os-tools)) and on my own box. Where I did, the link goes to the exact commit I read.

The **Try it yourself** boxes are safe to paste. They only read unless they say otherwise.

## 📏 The AerynOS rules I follow
- **Packages follow the [AerynOS packaging docs](https://aerynos.com/packaging/).** A proper `stone.yaml`, the upstream tarball with its sha256, SPDX licence names, and `release` goes up by 1 for every build that goes out. It never resets, not even for a new version.
- **`/usr` is the OS, `/etc` is yours.** AerynOS is [stateless](https://aerynos.com/aerynos/philosophy/): the app lives under `/usr`, its defaults go in `/usr/share/defaults` like [AerynOS says](https://aerynos.com/users/system-management/configuration-locations/), and the background check gets switched on with a systemd preset, not by writing into `/etc`.
- **Every change is a moss state.** Nothing I do gets around that. Updates, removes and kernel changes all go through moss so you can always go back.
- **Every remove does a dry run first.** `moss remove kalk` wanted to take 281 packages with it because the Plasma pkgset needs kalk. So LinuxTweaks only goes ahead when the dry run takes just what you asked for.
- **It stays my own package.** It never goes to the AerynOS recipes repo as a PR, it lives in my GitHub folder as a signed stone.

## 📦 Packaging: stone.yaml and boulder
| Source | What I used it for |
|---|---|
| [AerynOS packaging docs](https://aerynos.com/packaging/) | Where it all starts |
| [Recipe metadata](https://aerynos.com/packaging/recipes/metadata/) | `name`, `version`, `release`, `homepage` and `license` are a must |
| [Upstreams](https://aerynos.com/packaging/recipes/upstreams/) | A tarball upstream with its sha256. boulder takes a `file://` one and still checks the sum |
| [Build deps](https://aerynos.com/packaging/recipes/build-deps/) | `binary()`, `python()`, `pkgconfig()` and the rest |
| [Misc macros](https://aerynos.com/packaging/macros/misc/) | `%make_install`, `%install_file` |
| [Monitoring](https://aerynos.com/packaging/recipes/monitoring/) | `monitoring.yaml` for release and CVE tracking |
| [Basic workflow](https://aerynos.com/packaging/workflow/basic-workflow/) | Building, then a local repo with `moss index` and its `stone.index` |
| [os-tools: boulder/data/macros](https://github.com/AerynOS/os-tools) | Every macro there is, when the docs don't say |
| [AerynOS/recipes README](https://raw.githubusercontent.com/AerynOS/recipes/main/README.md) | `just bump` puts the release up. Nothing says when, so I do it on every build |

boulder runs as you, no sudo. It builds in a clean container with no network, it only needs subuid and subgid set for you, and AerynOS does that already. The install part of my `stone.yaml`, same Makefile as Fedora and Solus:

```yaml
install     : |
    %make_install LIBDIR=%(libdir)

    # the background check is on for every user, moss runs the preset
    %install_file %(pkgdir)/90-linuxtweaks-updater.preset -t %(installroot)%(prefix)/lib/systemd/user-preset/

    %install_file LICENSE -t %(installroot)%(datadir)/licenses/%(name)/
```

The stone it makes is named `name-version-release-build-arch.stone`, so `linuxtweaks-updater-1.0.9-10-1-x86_64.stone` is version 1.0.9, release 10, build 1.

### Try it yourself

**Learn from a real recipe.** Any `stone.yaml` in the AerynOS repo, `nano` here:

```bash
curl -s https://raw.githubusercontent.com/AerynOS/recipes/main/n/nano/stone.yaml
```

**Look inside a stone** without installing it. moss keeps its scratch in `./.moss` of wherever you run it, so do it in a temp folder:

```bash
cd "$(mktemp -d)" && moss extract /path/to/linuxtweaks-updater-1.0.9-10-1-x86_64.stone && ls
```

(on moss 0.26.10 and up it's `moss pkg extract --output-dir . <file>`)

## 🔐 Signed stones on GitHub
Every stone in my GitHub folder has a `.asc` next to it, signed with the same key as the RPMs and eopkgs. The folder's a moss repo too, so a new pc does:

```bash
sudo moss repo add linuxtweaks https://raw.githubusercontent.com/tolgaerok/linuxtweaks/main/LINUXTWEAKS/STONE/AERYNOS/stone.index -p 10
sudo moss install linuxtweaks-updater      # 0.26.10 and up: sudo moss pkg add linuxtweaks-updater
```

After that, **About → Check for LinuxTweaks updates** reads the `AerynOS` badge on raw GitHub, downloads the new stone and its `.asc`, and checks it against the key that comes with the app. One that isn't signed by me never gets installed.

### Try it yourself

```bash
gpgv --keyring /usr/share/linuxtweaks-updater/linuxtweaks-key.gpg \
     linuxtweaks-updater-1.0.9-10-1-x86_64.stone.asc linuxtweaks-updater-1.0.9-10-1-x86_64.stone
```

`Good signature from "Tolga Erok (LinuxTweaks RPM Signing)"` means it's mine and nobody changed it.

## 📥 Quick install and the volatile repo
The [one line installer](../README.md#-one-line-any-distro) (`LINUXTWEAKS/POST-INSTALL/install-linuxtweaks.sh`, it took over from `install-linuxtweaks-aerynos.sh` on 10 Nov) asks if you want volatile, adds my repo and installs it, with `pkg add` or `install` depending on your moss. Some 0.26.10 builds won't `repo add` without `-c`, so it always passes one. Updating goes through LinuxTweaks' own About update, moss can't update one package on its own, a `sync` moves the whole system. Taking it off shows what `moss pkg remove --dry-run` says first, moss takes python-pyqt6-svg along with it.

| Source | What I took from it |
|---|---|
| [cli/repo.rs](https://github.com/AerynOS/os-tools/blob/main/moss/src/cli/repo.rs) | `--root-index version=stream/volatile`, `-p` is 0 if you leave it out, higher wins |
| [repository/manager.rs](https://github.com/AerynOS/os-tools/blob/main/moss/src/repository/manager.rs) | channel `main` is the default, the old `.../stream/volatile/x86_64/stone.index` url still maps to the same thing |
| [cli/sync.rs](https://github.com/AerynOS/os-tools/blob/main/moss/src/cli/sync.rs) | sync takes the highest priority repo, so volatile at 10 beats unstable at 0, `-u` reads the new index first |
| [March 2026 update](https://aerynos.com/blog/2026/03/31/march-2026-project-update/) | volatile moved onto the CDN |
| [os-release(5)](https://www.freedesktop.org/software/systemd/man/latest/os-release.html) | `ID=` says which distro, read `/etc/os-release` and only fall back to `/usr/lib/os-release` |
| [pkexec(1)](https://www.freedesktop.org/software/polkit/docs/latest/pkexec.1.html) | the one password box from the window, full paths only, 126 is the box closed, 127 a wrong password |
| [GitHub contents API](https://docs.github.com/en/rest/repos/contents) | a folder comes back as a list with name, size and download_url, 60 asks an hour without logging in |
| [gpgv(1)](https://gnupg.org/documentation/manuals/gnupg/gpgv.html) | the `.asc` next to the stone, exit 0 only for a good signature |

### Try it yourself

```bash
curl -fsSL https://raw.githubusercontent.com/tolgaerok/linuxtweaks/main/LINUXTWEAKS/POST-INSTALL/install-linuxtweaks.sh | bash
moss repo list    # volatile [10] if you said y, linuxtweaks [10]
```

## 🧭 What AerynOS does its own way
Things I found on the box itself, AerynOS 2026.08 with moss 0.26.8:

- **sched_ext** starts lavd in auto, not flash like Solus. `/usr/share/defaults/scx_loader/config.toml` says so. The loader can list schedulers you haven't got, the card hides those now
- **The clock** syncs with ntpd-rs, not chrony or timesyncd. `/usr/lib/systemd/system-preset/98-ntpd-rs.preset`. Health knows that now
- **No AppArmor.** It isn't in `/sys/kernel/security/lsm`, so Health doesn't go looking for it
- **No security list.** AerynOS has no advisories in its index yet, so there's no Security card
- **PyQt6 only.** No PyQt5 at all, so the AerynOS tray is PyQt6

### Try it yourself

```bash
cat /usr/share/defaults/scx_loader/config.toml
cat /sys/kernel/security/lsm; echo
systemctl status ntpd-rs --no-pager | head -5
```

## 🖨️ Scrambled printing and the blank test page
Not a LinuxTweaks thing, found it on my own box. Printing from wps and firefox came out as junk on a urf only printer, cos aeryn's ghostscript bins its own CMaps and uses poppler-data's, which has no Identity-H. The cups test page also lost its pictures, that's a libcupsfilters bannertopdf bug. Both sent upstream as [aerynOS/recipes#3049](https://github.com/aerynOS/recipes/pull/3049) and [#3050](https://github.com/aerynOS/recipes/pull/3050).

| Source | What I took from it |
|---|---|
| [aerynOS ghostscript stone.yaml](https://github.com/aerynOS/recipes/blob/main/g/ghostscript/stone.yaml) | `rm -rf Resource/CMap` then a symlink to poppler's cMap, the cause |
| [poppler-data 0.4.12](https://poppler.freedesktop.org/poppler-data-0.4.12.tar.gz) | No Identity file anywhere, cMap only has the Adobe-* folders |
| [poppler CMap.cc](https://gitlab.freedesktop.org/poppler/poppler/-/blob/master/poppler/CMap.cc) | Poppler does Identity-H/V in code, so it never needed the file |
| [ghostpdl Resource/CMap/Identity-H](https://github.com/ArtifexSoftware/ghostpdl/blob/master/Resource/CMap/Identity-H) | gs ships its own, keep it and it works |
| [Arch PKGBUILD](https://gitlab.archlinux.org/archlinux/packaging/packages/ghostscript/-/blob/main/PKGBUILD) | Same rm + symlink, masked cos most queues send pdf |
| [Solus package.yml](https://github.com/getsolus/packages/blob/main/packages/g/ghostscript/package.yml) | Same again |
| [Fedora ghostscript.spec](https://src.fedoraproject.org/rpms/ghostscript/blob/rawhide/f/ghostscript.spec) | Swaps gs's cmaps one by one for adobe-mappings-cmap links, so Identity-H stays |
| [libcupsfilters ce65eb7](https://github.com/OpenPrinting/libcupsfilters/commit/ce65eb7455b5dedb08943a6d966f12bc4eaf3caa) | bannertopdf keeps indirect page Resources, not in 2.2.1 or 2.1.2 yet |

## 🔗 Shared with Fedora
These are written up once, on the [Fedora page](fedora.md):

- [systemd: timers, services and sleep](under-the-hood.md#%EF%B8%8F-systemd-timers-services-and-sleep)
- [Root without sudo rules: polkit](under-the-hood.md#-root-without-sudo-rules-polkit)
- [Desktop standards](under-the-hood.md#%EF%B8%8F-desktop-standards)
- [The tray and window: Python and Qt](under-the-hood.md#-the-tray-and-window-python-and-qt)
- [Health and the report](health.md#-health-and-the-report)
- [Drives](drives.md#-drives-schedulers-and-read-ahead), [Memory](memory.md#-memory-zram-and-sysctl) and [Network](network.md#-network-bbr-cake-and-networkmanager)
- [Bash](under-the-hood.md#-bash) and [the look](under-the-hood.md#-the-look)
- [CPU scheduler: sched_ext](kernels.md#-cpu-scheduler-sched_ext), AerynOS starts lavd in auto
- [Boxes: distrobox and LumineCapture](boxes.md#-boxes-distrobox-and-luminecapture), where the `.utf8` language fix comes from
- [Nix](nix.md#%EF%B8%8F-nix) and [Extras: WPS Office](extras.md#-extras-wps-office)
- [Restarting services after an update](updates.md#-restarting-services-after-an-update), same window and same careful list
- [A new LinuxTweaks within seconds](updates.md#-a-new-linuxtweaks-within-seconds), on AerynOS it reads the `AerynOS` badge on raw GitHub
- [Usage sharing, only if you say yes](usage-sharing.md#-usage-sharing-only-if-you-say-yes), same popup and same Worker, the About this PC and What LinuxTweaks does here tick boxes too

---

[🏠 Wiki home](Home.md) · [⬆ Top](#top)
