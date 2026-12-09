<a id="top"></a>

# 📦 Boxes

[🏠 Wiki home](Home.md) · [⬅ README](../README.md) · Jump to: [Fedora](#-on-fedora) · [Solus](#-on-solus)

My lt-boxes window as a tab. Distrobox runs other Linux distros in a box that shares your home folder: make a Fedora 44, Debian 13 or Arch box, open a terminal in it, update it, stop it or delete it, or **Update all** of them. **Set up distrobox** installs distrobox and podman, gives you a uid and gid range nobody else on the PC has and adds `box-update` to `~/.bashrc.d`, all with one password. Then it tests podman for real. If podman can't start because `newuidmap` has setuid and capabilities both (Fedora's kernel says no to that, it broke every box on Alex's PC), it fixes that and tests again. It leaves a PC where podman already works alone. A uid or gid range shorter than 65536 gets made 65536, apt in Debian and Ubuntu boxes needs gid 65534 in it, but never over another user's range. It also clears out layers podman can't read or delete any more, and if your router stops answering name lookups it adds Cloudflare and Quad9 next to it, so boxes can still download. A box whose first setup fails gets taken away again, with why.

Boxes and images made under an old id range can't be opened, made or deleted any more. **Start boxes fresh…** clears podman out and starts again clean: every box and downloaded image goes, your home folder stays. It asks first, and Create tells you when that's what you need. A chip says when podman can't read its boxes. The chip at the top says **podman ready** or **podman can't start**, and **Create** runs the setup first, so a broken PC fixes itself. Debian and Arch boxes get your language built in first, Solus spells it differently and distrobox chokes on that.

Each box shows its distro's logo. Making and updating boxes, Update all, Set up and Start fresh run in a real terminal, so you see everything and type your password there. It says Done or what went wrong, and the tab refreshes when you close it.

**🧰 Apps** (Fedora) is for apps that have to live on the real system, not in a box. On Solus these moved to Extras. First one: **LumineCapture**, screenshots with OCR, installed straight on your system so KWin lets it capture. One row with what you have, what's newest and if KWin allows it, **Copy shortcut** for System Settings, and Install, Update or Remove. More apps go here later.

## 🎩 On Fedora

### 📦 Boxes: distrobox and LumineCapture
My lt-boxes and solus-distrobox.sh as a tab. On Fedora LumineCapture sits under Boxes in **🧰 Apps**. On Solus it moved to Extras along with MEGAsync, see the [Solus page](#-boxes-and-extras-on-solus). Distrobox runs another distro in a podman container that shares your home folder, your screen and your sound, so a Debian app feels like it's on your PC. Rootless podman needs your own uid range in `/etc/subuid` and `/etc/subgid`, that's the one bit that asks for a password.

| Source | What I used it for |
|---|---|
| [Distrobox](https://distrobox.it/) and [its GitHub](https://github.com/89luca89/distrobox) | create, enter, stop, rm, and `--pre-init-hooks` |
| [Podman: rootless](https://github.com/containers/podman/blob/main/docs/tutorials/rootless_tutorial.md) | Why boxes need a subuid and subgid range |
| [newuidmap](https://man7.org/linux/man-pages/man1/newuidmap.1.html) and [capabilities](https://man7.org/linux/man-pages/man7/capabilities.7.html) | Fedora gives newuidmap a file capability, not setuid. Both at once and the kernel logs "has both setuid-root and effective capabilities" and podman dies with "open of uid_map failed". Set up distrobox takes the setuid off, only when podman really fails |
| [Toolbx images](https://github.com/toolbx-images/images) | The Debian and Arch images made for this, Fedora's comes from quay.io/fedora |
| [podman system reset](https://docs.podman.io/en/latest/markdown/podman-system-reset.1.html) | Start boxes fresh. Files from an old id range can't be deleted by you any more, so the folder goes as root after |
| [resolved.conf](https://www.freedesktop.org/software/systemd/man/latest/resolved.conf.html) | `DNS=` and `Domains=~.`, extra DNS next to the router. resolved asks both and takes the first answer, home network names still work |
| [locale-gen](https://manpages.debian.org/bookworm/locales/locale-gen.8.en.html) | Solus writes `en_AU.utf8`, Debian and Arch want `en_AU.UTF-8`, so the box builds yours first |
| [LumineCapture](https://github.com/Netflate/LumineCapture) | Screenshots with OCR. Only a .deb, unpacked into /usr/local |
| [KWin: restricted interfaces](https://invent.kde.org/plasma/kwin) | KWin only lets an app take screenshots when its real path matches a .desktop file that asks for `org.kde.KWin.ScreenShot2`, so LumineCapture can't live in a box |

#### Try it yourself

```bash
distrobox list                          # your boxes
grep "^$USER:" /etc/subuid /etc/subgid  # the uid range podman needs
podman unshare cat /proc/self/uid_map  # podman can start boxes if this prints your range
ls -l /usr/bin/newuidmap; getcap /usr/bin/newuidmap   # an s in -rwsr AND a cap_setuid is the broken mix on Fedora
distrobox enter fedora -- cat /etc/os-release | head -2   # run one thing in a box
type box-update                         # what box-update does, once Boxes set it up
```

## 🌀 On Solus

### 📦 Boxes and Extras on Solus
Boxes is just distrobox on Solus. The apps that live outside a box moved to **🧩 Extras**: WPS Office's cloud helper fix, **LumineCapture** installed straight on the system so KWin lets it take screenshots, and **MEGAsync** in its own Debian 13 box with MEGA's own repo. That last one keeps Solus clean, and **Update all** in Boxes keeps MEGAsync current with everything else. Removing it deletes the box, your MEGA folder and login stay.

| Source | What I used it for |
|---|---|
| [MEGA desktop app](https://mega.io/desktop) | MEGA's own Debian package and repo, the one that goes in the box |
| [Distrobox](https://distrobox.it/) | `distrobox-export --app` puts MEGAsync in your app menu like it's installed |
| [Solus: third-party software](https://help.getsol.us/docs/user/software/third-party/) | Why apps from outside go in a box or a flatpak, not on Solus itself |

#### Try it yourself

```bash
distrobox list                                          # MEGAsync's box shows here once it's in
ls ~/.local/share/applications | grep -i mega           # the menu entry distrobox made
```

---

[🏠 Wiki home](Home.md) · [⬆ Top](#top)
