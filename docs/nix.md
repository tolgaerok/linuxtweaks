<a id="top"></a>

# ❄️ Nix

[🏠 Wiki home](Home.md) · [⬅ README](../README.md) · Jump to: [Fedora](#-on-fedora) · [AerynOS](#-on-aerynos)

The Nix package manager, single user, next to eopkg or dnf. Thousands of extra programs your distro doesn't have, all in your home folder, nothing in /usr. **Install Nix** sets it up in a terminal so you can watch.

Then type a program's name, like `btop`:

- **Install for good** runs `nix-env -iA nixpkgs.btop` in a terminal, and it's there in every new terminal after
- **Try without installing** gets it for one terminal only, tells you when it's ready, and it's gone again when you close that terminal
- **🔍 Look it up** opens the NixOS package search in a new browser window, for when you're not sure of the name

**Installed for good** lists what you kept with its version and a **Remove** button, plus **Update them** and **Free up space**. Nix and glibc-locales have no Remove, Nix needs them. **🐚 nix-shell** shows what's in your `~/default.nix`, a set you use together, with **Edit default.nix** and **Open nix-shell**. The tab refreshes by itself when Nix installs, or a program goes in or out. Save `~/default.nix` and it builds straight away, with a line saying it's ready or what's wrong. A **nixpkgs channel** chip, and **🔧 Fix Nix** shows up when part of Nix is missing. Once Nix is in, that terminal closes and a new one opens straight in nix-shell, Nix works there straight away. On AerynOS it goes in `~/.bashrc.d` and Plasma's env instead of `.bashrc`, so ssh, a tty, KRunner and the app menu see Nix too, after you log in again.

## 🎩 On Fedora

### ❄️ Nix
The Nix package manager in single user mode, everything under `/nix` and `~/.nix-profile`, next to dnf or eopkg and never in their way. The Nix tab runs my install-nix-package-manager.sh in a terminal so you can watch it.

Install Nix finishes in its own terminal, then that one closes and a new one opens straight in `nix-shell ~/default.nix`, started with `setsid -f` so the old window closing doesn't take it along. A fresh `bash -i` in the old window didn't give a working nix on either distro.

Try without installing fetches first, then opens nix-shell's own shell. A fresh bash after it read `.bashrc` again, and Solus's resets PATH, so the program was gone. nix-shell puts it back after `.bashrc`. Look it up opens `--new-window` in Vivaldi, Chrome, Firefox and friends, a tab behind LinuxTweaks looked like nothing happened.

| Source | What I used it for |
|---|---|
| [Nix: download](https://nixos.org/download/) | The `--no-daemon` single user install |
| [nix-shell](https://nix.dev/manual/nix/latest/command-ref/nix-shell) | `-p` to try one program, or your whole `~/default.nix`, without installing |
| [nix-env](https://nix.dev/manual/nix/latest/command-ref/nix-env) | `-iA` to keep one, `-q` for what you kept, `-e` to remove, `-u` to update them |
| [xdg-settings](https://portland.freedesktop.org/doc/xdg-settings.html) | Which browser is yours, so Look it up opens a new window of it |
| [nix-collect-garbage](https://nix.dev/manual/nix/latest/command-ref/nix-collect-garbage) | Free up space |
| [NixOS packages search](https://search.nixos.org/packages) | Finding the right name |
| [setsid](https://man7.org/linux/man-pages/man1/setsid.1.html) | The new nix-shell terminal in its own session, so it outlives the install one |
| [glibcLocales](https://wiki.nixos.org/wiki/Locales) | Nix programs can't read the system's locales, `LOCALE_ARCHIVE` points them at Nix's own |

#### Try it yourself

```bash
nix --version
nix-env -q                        # what you kept for good
nix-env -qaP btop                 # find a package's name
nix-shell -p cowsay --run "cowsay hi"   # try one, gone again after
```

## 🪨 On AerynOS

### ❄️ Nix in login shells and KRunner (31 Oct)
Nix only worked in konsole on aeryn. aeryn's bash never reads ~/.bashrc for a login (tty, ssh, `bash -l`) and plasma doesn't read it at all, so KRunner and the app menu never saw Nix. Install Nix and Fix Nix put the lines in `~/.bashrc.d/nix.sh` and `~/.config/plasma-workspace/env/nix.sh` now, and take the old ones out of ~/.bashrc.

| Source | What I took from it |
|---|---|
| [aerynOS bash recipe](https://github.com/aerynOS/recipes/tree/main/b/bash) | stateless.patch points bash at /usr/share/defaults/profile and bashrc, both source aeryn-stateless-shell-conf.sh, that reads ~/.bashrc.d/*sh for every shell and never ~/.bashrc. No skel, no ~/.bash_profile |
| [Bash Startup Files](https://www.gnu.org/software/bash/manual/html_node/Bash-Startup-Files.html) | A login shell only reads ~/.bashrc if ~/.bash_profile tells it to |
| [install-nix-from-closure.sh](https://raw.githubusercontent.com/NixOS/nix/2.24-maintenance/scripts/install-nix-from-closure.sh) | Nix's own installer puts nix.sh in ~/.bash_profile, never .bashrc |
| [nix-profile.sh.in](https://raw.githubusercontent.com/NixOS/nix/master/scripts/nix-profile.sh.in) | nix.sh sets PATH, NIX_PROFILES and adds ~/.nix-profile/share to XDG_DATA_DIRS, that's what the app menu needs |
| [Session Environment Variables](https://userbase.kde.org/Session_Environment_Variables) and [startplasma.cpp](https://invent.kde.org/plasma/plasma-workspace/-/blob/master/startkde/startplasma.cpp) | Plasma runs ~/.config/plasma-workspace/env/*.sh through sh at login. aeryn's own ksshaskpass uses the same spot |
| [environment.d(5)](https://www.freedesktop.org/software/systemd/man/latest/environment.d.html) | Not used, it doesn't say $HOME works there |

---

[🏠 Wiki home](Home.md) · [⬆ Top](#top)
