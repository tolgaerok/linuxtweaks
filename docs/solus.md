<a id="top"></a>

# 🌀 Solus

[🏠 Wiki home](Home.md) · [⬅ README](../README.md)

**What I read to bring LinuxTweaks to Solus, and the Solus rules it sticks to.**


</div>

---

The Solus build is the same app with eopkg in place of dnf, packaged the Solus way with `package.yml` and solbuild. The tray, the window, systemd, polkit, the desktop standards and the Health report are shared with Fedora, so they're written up once on the [Fedora page](fedora.md). This page is what's different on Solus.

The **Try it yourself** boxes are safe to paste. They only read unless they say otherwise.

## 📏 The Solus rules I follow
- **Packages follow the [Solus packaging practices](https://help.getsol.us/docs/packaging/packaging-practices).** `release` goes up by 1 for every new version or fix and never resets, the generated `pspec_x86_64.xml` goes in with `package.yml`, SPDX licence names, `%install_license` for the licence file, and every build tested in a clean solbuild chroot.
- **Drivers come from the Solus repo**, the way the [Solus NVIDIA guide](https://help.getsol.us/docs/user/hardware/nvidia-gpu-drivers) says. No Fedora repos, no Negativo17, no RPM Fusion, no NVIDIA `.run` installer. That's why there's no GPU tab on Solus.
- **Apps from outside go through Flatpak.** Solus's own [third-party repo](https://help.getsol.us/docs/user/software/third-party/) is being phased out and Solus says Flatpak is preferred.
- **Stateless where Solus is.** The app lives under `/usr`, autostart in `/usr/share/xdg/autostart`, and the background check is switched on with a systemd preset, not by writing into `/etc`.

## 📦 Packaging: package.yml and solbuild
| Source | What I used it for |
|---|---|
| [Solus packaging docs](https://help.getsol.us/docs/packaging/) | Where it all starts |
| [package.yml](https://help.getsol.us/docs/packaging/package.yml) | Every key: `source`, `rundeps`, `install`, `check`, and the `%make_install` and `%install_file` macros |
| [Creating a new package](https://help.getsol.us/docs/packaging/creating-a-new-package) | My first `package.yml` |
| [Packaging practices](https://help.getsol.us/docs/packaging/packaging-practices) | Release bumps, pspec, licences, `rundeps` |
| [monitoring.yaml](https://help.getsol.us/docs/packaging/monitoring.yaml) | Release monitoring and CVE tracking for a package |
| [Testing a package](https://help.getsol.us/docs/packaging/testing-a-package) | Installing your build before anyone else does |
| [Local repository](https://help.getsol.us/docs/packaging/advanced-config/local-repository) | Building against your own packages |
| [solbuild](https://github.com/getsolus/solbuild) | The clean chroot every package is built in |
| [getsolus/packages](https://github.com/getsolus/packages) | Hundreds of real `package.yml` files to learn from |

The install part of my `package.yml`. One Makefile for both distros, told it's Solus:

```yaml
install    : |
    %make_install DISTRO=solus LIBDIR=%libdir%
    %install_file -t $installdir/usr/lib/systemd/user-preset/ $pkgfiles/90-linuxtweaks-updater.preset
    %install_license LICENSE
```

### Try it yourself

**An eopkg is just a zip.** Look inside one without installing it:

```bash
unzip -l linuxtweaks-updater-8.2.59-44-1-x86_64.eopkg
unzip -p linuxtweaks-updater-8.2.59-44-1-x86_64.eopkg metadata.xml | less
```

`metadata.xml` is the package info, `files.xml` lists every file, `install.tar.xz` is the files themselves.

**Learn from a real package.** Any `package.yml` in the Solus repo, `nano` here:

```bash
curl -s https://raw.githubusercontent.com/getsolus/packages/main/packages/n/nano/package.yml
```

## 🔏 Signed eopkgs on GitHub
LinuxTweaks for Solus isn't in the Solus repo, so it updates itself from my GitHub folder. eopkgs aren't signed like RPMs, so each one has a `.asc` signature next to it, made with the same key as my RPMs, and About only installs one that checks out against the key the app ships.

| Source | What I used it for |
|---|---|
| [gpgv](https://www.gnupg.org/documentation/manuals/gnupg/gpgv.html) | Checking a signature against one key only, nothing from your own keyring |
| [GitHub REST API: contents](https://docs.github.com/en/rest/repos/contents) | Finding the newest eopkg and its `.asc` |

### Try it yourself

Check an eopkg the way the app does, against my key only:

```bash
gpgv --keyring /usr/share/linuxtweaks-updater/linuxtweaks-key.gpg \
     linuxtweaks-updater-8.2.59-44-1-x86_64.eopkg.asc linuxtweaks-updater-8.2.59-44-1-x86_64.eopkg
```

`Good signature from "Tolga Erok (LinuxTweaks RPM Signing)"` means it's mine and nobody changed it.

## 📥 One line installer (10 Nov)
`LINUXTWEAKS/POST-INSTALL/install-linuxtweaks.sh` does Solus now too, same as the long one-liner in the README: newest eopkg and its `.asc` from my GitHub folder, `gpgv` against my key, then one password and `eopkg it`. It goes by `ID=solus` in os-release, and if that ever says something else, eopkg being there is enough. On a desktop with PyQt it opens a window, without it the same steps in the terminal.

| Source | What I took from it |
|---|---|
| [gpgv(1)](https://gnupg.org/documentation/manuals/gnupg/gpgv.html) | `--keyring` with a full path, exit 0 only for a good signature |
| [Solus package basics](https://help.getsol.us/docs/user/package-management/basics) | `eopkg install` and `eopkg remove` |
| [os-release(5)](https://www.freedesktop.org/software/systemd/man/latest/os-release.html) | `ID=` says which distro, read `/etc/os-release` and only fall back to `/usr/lib/os-release` |
| [pkexec(1)](https://www.freedesktop.org/software/polkit/docs/latest/pkexec.1.html) | the one password box from the window, full paths only, 126 is the box closed, 127 a wrong password |
| [GitHub contents API](https://docs.github.com/en/rest/repos/contents) | a folder comes back as a list with name, size and download_url, 60 asks an hour without logging in |

## 🔗 Shared with Fedora
These are written up once, on the [Fedora page](fedora.md):

- [systemd: timers, services and sleep](under-the-hood.md#%EF%B8%8F-systemd-timers-services-and-sleep)
- [Root without sudo rules: polkit](under-the-hood.md#-root-without-sudo-rules-polkit)
- [Desktop standards](under-the-hood.md#%EF%B8%8F-desktop-standards)
- [The tray and window: Python and Qt](under-the-hood.md#-the-tray-and-window-python-and-qt)
- [Health and the report](health.md#-health-and-the-report)
- [Drives](drives.md#-drives-schedulers-and-read-ahead), [Memory](memory.md#-memory-zram-and-sysctl) and [Network](network.md#-network-bbr-cake-and-networkmanager)
- [Bash](under-the-hood.md#-bash) and [the look](under-the-hood.md#-the-look)
- [CPU scheduler: sched_ext](kernels.md#-cpu-scheduler-sched_ext), flash in auto is what Solus starts
- [Boxes: distrobox and LumineCapture](boxes.md#-boxes-distrobox-and-luminecapture), where the `.utf8` language fix comes from
- [Nix](nix.md#%EF%B8%8F-nix) and [Extras: WPS Office](extras.md#-extras-wps-office)
- [Restarting services after an update](updates.md#-restarting-services-after-an-update), same window and same careful list
- [A new LinuxTweaks within seconds](updates.md#-a-new-linuxtweaks-within-seconds), on Solus it reads the `Solus` badge on raw GitHub
- [Usage sharing, only if you say yes](usage-sharing.md#-usage-sharing-only-if-you-say-yes), same popup and same Worker, the About this PC and What LinuxTweaks does here tick boxes too

---

[🏠 Wiki home](Home.md) · [⬆ Top](#top)
