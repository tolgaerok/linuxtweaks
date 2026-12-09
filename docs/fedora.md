<a id="top"></a>

# 🎩 Fedora

[🏠 Wiki home](Home.md) · [⬅ README](../README.md)

**Everything I read, borrowed ideas from and kept open in a tab while building LinuxTweaks for Fedora.**


</div>

---

LinuxTweaks is built from a lot of reading. Man pages, the Fedora packaging guidelines, the kernel docs, the Arch Wiki (still the best Linux manual there is, even on Fedora) and plenty of trial and error on my own PCs: a G4 desktop with a GTX 1650 and an old ASUS laptop with a GTX 950M. This page lists the lot, grouped by what it helped with, with a small piece of the app next to it so you can see where it ended up.

The **Try it yourself** boxes are safe to paste. Most only read. The few that change something say so, and how to put it back.

If something here helped you too, the people who wrote it deserve the thanks.

## 📦 Packaging the RPM
The spec file is where I spent the most time reading. Getting scriptlets right matters, a bad `%preun` can leave a timer running after the app is gone.

| Source | What I used it for |
|---|---|
| [Fedora Packaging Guidelines](https://docs.fedoraproject.org/en-US/packaging-guidelines/) | The rules for the whole spec: naming, `Obsoletes` when an app is renamed, file ownership |
| [Fedora: Scriptlets](https://docs.fedoraproject.org/en-US/packaging-guidelines/Scriptlets/) | `%post`, `%preun`, `%postun`, `%posttrans`, and telling an install from an upgrade from a removal |
| [Fedora: Systemd](https://docs.fedoraproject.org/en-US/packaging-guidelines/Systemd/) | The `%systemd_post` and `%systemd_preun` macros, and why a package shouldn't switch units on by itself |
| [Fedora: Python](https://docs.fedoraproject.org/en-US/packaging-guidelines/Python/) | `python3dist(...)` style requires |
| [Fedora: Versioning](https://docs.fedoraproject.org/en-US/packaging-guidelines/Versioning/) | Version and Release, and keeping upgrades going forward |
| [Fedora: Packaging tutorial](https://docs.fedoraproject.org/en-US/package-maintainers/Packaging_Tutorial_GNU_Hello/) | Where I started, a whole spec from nothing |
| [RPM spec file reference](https://rpm-software-management.github.io/rpm/manual/spec.html) | Every section and tag |
| [RPM dependencies](https://rpm-software-management.github.io/rpm/manual/dependencies.html) | `Requires(post)` and friends, so a scriptlet's tools are there when it runs |
| [RPM man pages](https://rpm-software-management.github.io/rpm/man/) | `rpmsign` for signing, `rpm -q --changelog` for the What's new window |
| [rpmkeys](https://rpm-software-management.github.io/rpm/man/rpmkeys.8) | Checking a download is signed with my key, in a keyring of its own so the system's keys stay as they are |

How it looks in my spec. The weekly maintenance timer is handled by Fedora's own macros, and the renamed apps are swapped out with `Obsoletes`:

```spec
Requires:       dnf5-command(needs-restarting)
Requires(post): systemd
Obsoletes:      linuxtweaks-io < 2.0

%post
%systemd_post %{name}-maintenance.timer

%preun
%systemd_preun %{name}-maintenance.timer %{name}-maintenance.service
```

### Try it yourself

What's in an RPM, before you install it:

```bash
rpm -qip linuxtweaks-updater-8.2.67-1.fc44.noarch.rpm      # name, version, summary
rpm -qlp linuxtweaks-updater-8.2.67-1.fc44.noarch.rpm      # every file it puts on your PC
rpm -qp --scripts linuxtweaks-updater-8.2.67-1.fc44.noarch.rpm   # what it runs when it installs
rpm -qp --changelog linuxtweaks-updater-8.2.67-1.fc44.noarch.rpm | head   # what's new in it
```

Is it really signed by me? A throwaway keyring, so nothing on your system changes:

```bash
mkdir -p /tmp/keys
rpmkeys --dbpath /tmp/keys --import /usr/share/linuxtweaks-updater/RPM-GPG-KEY-linuxtweaks
rpmkeys --dbpath /tmp/keys --checksig linuxtweaks-updater-8.2.67-1.fc44.noarch.rpm
```

`digests signatures OK` means it's mine and nobody changed it.

## 🔗 My own repo, releases and Tailscale
Each release is built and signed on my Fedora laptop, uploaded to my repo server, and the signed RPM goes into this GitHub repo too, so About can find it. When I release from the desktop on Solus, which has no rpmbuild, my release window tars the project over to the laptop and builds it there over `ssh -t`. gpg asks with `--pinentry-mode loopback`, a plain passphrase line my window can catch, not its full screen box.

| Source | What I used it for |
|---|---|
| [createrepo_c](https://github.com/rpm-software-management/createrepo_c) | Turning a folder of RPMs into a repo dnf can read |
| [RPM man pages](https://rpm-software-management.github.io/rpm/man/) | `rpmsign`, signing every package with my key |
| [rpmbuild](https://rpm-software-management.github.io/rpm/man/rpmbuild.1) | Building it, with a throwaway `_topdir` for test builds |
| [gpg: pinentry-mode](https://www.gnupg.org/documentation/manuals/gnupg/GPG-Esoteric-Options.html) | `loopback`, signing over ssh with the passphrase asked in my own window |
| [Tailscale: sharing](https://tailscale.com/kb/1084/sharing) | Sharing only my repo server with friends, nothing else |

### Try it yourself

A test build that doesn't touch your real `~/rpmbuild`:

```bash
rpmbuild --define "_topdir /tmp/test-rpm" -bb my.spec
```

Is the repo serving what I think it is? Fresh metadata, the way a client sees it:

```bash
dnf -q --refresh --repo linuxtweaks repoquery --qf '%{version}-%{release}\n' linuxtweaks-updater
```

## 📥 One line installer (10 Nov)
`LINUXTWEAKS/POST-INSTALL/install-linuxtweaks.sh` is one installer for Fedora, Solus and AerynOS, it took over from the old Fedora one and the AerynOS one. It reads `/etc/os-release`, gets the newest RPM from my GitHub folder and checks it before dnf sees it. dnf doesn't check a local RPM's signature by itself, so the script does: GitHub has my key as a binary file, rpm 6 only takes an armored one, so it gets armored in a throwaway gpg home and checked with `rpmkeys --dbpath` in a throwaway rpm db. Your own keys never change. Then one password, `dnf install` of that file, and the tray starts. Off my tailnet, no Tailscale needed. The old cleanup of dnf-updater and 6.x is gone, nobody runs those now. On a desktop with PyQt it opens a window (`install-linuxtweaks-gui.py`) that runs the same script, without PyQt it's the same steps in the terminal.

| Source | What I took from it |
|---|---|
| [rpmkeys(8)](https://rpm-software-management.github.io/rpm/man/rpmkeys.8) | `--import` wants an armored key, `--checksig` exits 0 only when every check passes |
| [dnf5.conf(5)](https://dnf5.readthedocs.io/en/latest/dnf5.conf.5.html) | `localpkg_gpgcheck` is off by default, so `dnf install ./file.rpm` doesn't check the signature |
| [Fedora: enforcing signature checking](https://fedoraproject.org/wiki/Changes/Enforcing_signature_checking_by_default) | rpm only starts refusing unsigned packages in Fedora 45, so till then it's on me |
| [os-release(5)](https://www.freedesktop.org/software/systemd/man/latest/os-release.html) | `ID=` says which distro, read `/etc/os-release` and only fall back to `/usr/lib/os-release` |
| [pkexec(1)](https://www.freedesktop.org/software/polkit/docs/latest/pkexec.1.html) | the one password box from the window, full paths only, 126 is the box closed, 127 a wrong password |
| [GitHub contents API](https://docs.github.com/en/rest/repos/contents) | a folder comes back as a list with name, size and download_url, 60 asks an hour without logging in |

---

[🏠 Wiki home](Home.md) · [⬆ Top](#top)
