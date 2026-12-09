<a id="top"></a>

# ⚙️ Under the hood

[🏠 Wiki home](Home.md) · [⬅ README](../README.md)

1. **Timer.** `linuxtweaks-updater-check.timer` is a user timer, it runs the check as you. It skips its turn when nobody's logged in to a desktop on that account, Check for updates always goes ahead
2. **Check.** Fedora: `dnf check-update`, `dnf advisory` for the security fixes and `dnf needs-restarting` for a reboot. Solus: the eopkg repo index and install database, read as you. Then `flatpak remote-ls --updates`. No root needed. A list older than an hour gets downloaded again, Check for updates always gets a fresh one
3. **State.** The results go in `~/.local/state/linuxtweaks-updater/`
4. **Tray.** Watches that folder and redraws the icon, tooltip and window. It hears from systemd when the PC wakes up, and from NetworkManager the second the internet's back, and checks again straight away. Every 30 seconds it takes a tiny look for a new LinuxTweaks
5. **Upgrade.** The popup opens Available updates, and you start the install window from there. dnf or eopkg runs as root through a small helper and one polkit password box, Flatpak runs as you. Both run in a pretend terminal (`linuxtweaks-updater-pty`) so their progress bars move live, and the window redraws them in place. With the tray closed, clicking the popup starts it first
6. **Updating itself.** Fedora: About checks my GitHub folder, and the RPM is checked against my key twice, once by the app in a keyring of its own and once by the root helper, before dnf installs it. Solus: About checks my GitHub folder and the eopkg's `.asc` signature is checked with `gpgv` against my key only, before eopkg installs it
7. **A clean start.** Every install or upgrade clears a snooze, popup clicks nobody picked up and Health's Count from now. Your settings stay
8. **Tweaks.** Every tab that changes something has its own small root helper in `/usr/lib/linuxtweaks-updater/bin/` (`/usr/lib64/` on Solus) and its own polkit password box. Each helper does only its job and refuses anything it didn't expect
9. **Maintenance.** `linuxtweaks-updater-maintenance.timer` is a system timer that runs as root once a week, only if you switched it on
10. **Usage hello.** Only if you said yes: once a week, from the tray, one small POST to my Cloudflare Worker, and one more when LinuxTweaks or the distro moves up that changes the week's hello. What went out is saved in your state folder for the Settings card

Everything I read and leaned on to build it is on its own pages: **[Sources and references](Home.md)**, split into [Fedora](fedora.md), [Solus](solus.md) and [AerynOS](aerynos.md).

## 🎩 On Fedora

### ⚙️ systemd: timers, services and sleep
| Source | What I used it for |
|---|---|
| [systemd.timer](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html) | `OnBootSec`, `OnUnitActiveSec`, `Persistent` and `RandomizedDelaySec` for the check timer |
| [systemd.service](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) | Oneshot services for the check and the weekly maintenance |
| [systemd-run](https://www.freedesktop.org/software/systemd/man/latest/systemd-run.html) | Starting the upgrade window and the tray in their own units, so closing one doesn't take the other with it |
| [org.freedesktop.login1](https://www.freedesktop.org/software/systemd/man/latest/org.freedesktop.login1.html) | The `PrepareForSleep` signal, so the tray checks again after the PC wakes up |
| [loginctl](https://www.freedesktop.org/software/systemd/man/latest/loginctl.html) | Linger. Up to 8.2.65 the RPM switched it on for every user, which keeps a user's systemd running from boot even with nobody logged in, so other accounts ran the update check every 30 minutes for no one. Since 8.2.66 it switches it back off for the users it turned on, and the check asks `loginctl show-session` for an x11 or wayland session first |
| [journald.conf](https://www.freedesktop.org/software/systemd/man/latest/journald.conf.html) | `SystemMaxUse` for Keep logs up to |
| [sysctl.d](https://www.freedesktop.org/software/systemd/man/latest/sysctl.d.html) | Where my sysctl files go and why they're named `99-zz-` |
| [Arch Wiki: systemd/Timers](https://wiki.archlinux.org/title/Systemd/Timers) | The clearest explanation of timers I found |
| [Arch Wiki: systemd/User](https://wiki.archlinux.org/title/Systemd/User) | User units and how they start |

The check timer:

```ini
[Timer]
OnBootSec=30s
OnUnitActiveSec=30min
Persistent=true
RandomizedDelaySec=5s
```

Hearing the PC wake up, in the tray:

```python
QDBusConnection.systemBus().connect(
    "org.freedesktop.login1", "/org/freedesktop/login1",
    "org.freedesktop.login1.Manager", "PrepareForSleep", self.prepare_for_sleep,
)
```

#### Try it yourself

```bash
systemctl --user list-timers                        # my check timer and when it runs next
systemctl --user status linuxtweaks-updater-check.timer
journalctl --user -u linuxtweaks-updater-check.service -n 20   # its last runs
```

Run anything in its own little unit, so closing the terminal doesn't stop it:

```bash
systemd-run --user --collect sleep 60
systemctl --user list-units 'run-*'
```

The smallest service file there is, `~/.config/systemd/user/hello.service`:

```ini
[Unit]
Description=Says hello

[Service]
Type=oneshot
ExecStart=/usr/bin/notify-send "Hello" "from systemd"
```

```bash
systemctl --user daemon-reload && systemctl --user start hello
```

### 🔐 Root without sudo rules: polkit
Older versions of my updater used sudo rules with no password. That's gone. Now every change that needs root goes through a small helper and one polkit password box. The GPU tab got its own helper, `linuxtweaks-updater-gpu`, that only knows its few jobs.

| Source | What I used it for |
|---|---|
| [polkit](https://www.freedesktop.org/software/polkit/docs/latest/polkit.8.html) | How actions and the password box work |
| [pkexec](https://www.freedesktop.org/software/polkit/docs/latest/pkexec.1.html) | Running one helper as root, after the password box |
| [Arch Wiki: Polkit](https://wiki.archlinux.org/title/Polkit) | Writing the `.policy` file, with examples |
| [pkexec.c](https://github.com/polkit-org/polkit/blob/main/src/programs/pkexec.c) | How pkexec picks the action, it takes the first one with the right path |
| [polkitbackendactionpool.c](https://github.com/polkit-org/polkit/blob/main/src/polkitbackend/polkitbackendactionpool.c) | Why two actions on one helper is luck: they come out of a hash table, no set order |
| [polkitbackendinteractiveauthority.c](https://github.com/polkit-org/polkit/blob/main/src/polkitbackend/polkitbackendinteractiveauthority.c) | auth_admin_keep is remembered per action, so a new action means a new password box |

The password box says what it's for. polkit picks the box by the helper's path, so updating LinuxTweaks itself, removing packages nothing needs and (AerynOS) tidying or going back a state each got their own little helper. They just hand the job to the upgrade helper. An update still runs on one action, so it only asks once.

Each helper only does its one job and checks everything it's handed. The Drives helper won't write a rule unless it matches exactly what it expects:

```bash
rule='^ACTION=="add\|change", SUBSYSTEM=="block", ENV\{DEVTYPE\}=="disk", ...'
```

#### Try it yourself

One command as root, after the normal password box:

```bash
pkexec whoami    # prints root, after the password box
```

A minimal polkit action, it's what lets one of my helpers run without a sudo rule. In `/usr/share/polkit-1/actions/`:

```xml
<action id="org.example.hello">
  <description>Say hello as root</description>
  <message>Hello wants to run as root</message>
  <defaults>
    <allow_active>auth_admin_keep</allow_active>
  </defaults>
  <annotate key="org.freedesktop.policykit.exec.path">/usr/local/bin/hello-helper</annotate>
</action>
```

`auth_admin_keep` remembers your password for a few minutes, so two changes in a row only ask once. That's how Same as Solus turns six things on with one password.

### 🖥️ Desktop standards
| Source | What I used it for |
|---|---|
| [Desktop Notifications spec](https://specifications.freedesktop.org/notification-spec/latest/) | Popups with buttons, and closing an old popup when a newer one comes |
| [notify-send](https://man.archlinux.org/man/notify-send.1) | Sending them from Bash, `-r` to replace one that's still on screen |
| [Desktop Entry spec](https://specifications.freedesktop.org/desktop-entry-spec/latest/) | The menu launcher |
| [Autostart spec](https://specifications.freedesktop.org/autostart-spec/latest/) | Starting the tray when you log in |
| [XDG Base Directory spec](https://specifications.freedesktop.org/basedir-spec/latest/) | Why the results live in `~/.local/state/linuxtweaks-updater/` |

#### Try it yourself

A popup with buttons. notify-send waits and prints the one you clicked:

```bash
choice=$(notify-send -A install="Install now" -A later="Later" "3 updates waiting" "Pick one")
echo "you clicked: $choice"
```

`-t 0` keeps it up till you click, `-p` prints its number so you can close it from a script later.

### 🐍 The tray and window: Python and Qt
| Source | What I used it for |
|---|---|
| [PyQt5 reference](https://www.riverbankcomputing.com/static/Docs/PyQt5/) | How the Qt classes look from Python |
| [QSystemTrayIcon](https://doc.qt.io/qt-5/qsystemtrayicon.html) | The tray icon, its tooltip and its menu |
| [QProcess](https://doc.qt.io/qt-5/qprocess.html) | Running dnf and the helpers without freezing the window |
| [QFileSystemWatcher](https://doc.qt.io/qt-5/qfilesystemwatcher.html) | Redrawing the moment a check writes new results. Since 8.2.47 it watches the rpm or eopkg database and Flatpak too, an update done anywhere gets a check a few seconds after. The folders alone missed updates, Qt only says `directoryChanged` when a file is added or gone, so it watches `rpmdb.sqlite`, `rpmdb.sqlite-wal` and Flatpak's `.changed` as files too. The Nix tab watches its profile folder and ~/default.nix |
| [rpm's sqlite backend](https://github.com/rpm-software-management/rpm/blob/master/lib/backend/sqlite.cc) | rpm keeps `rpmdb.sqlite-wal` on purpose (`SQLITE_FCNTL_PERSIST_WAL`), so an update writes into the files there and the folder never changes |
| [flatpak-dir.c](https://github.com/flatpak/flatpak/blob/main/common/flatpak-dir.c) | `flatpak_dir_mark_changed` touches `.changed` after every install, update and remove. An update leaves `app/` alone |
| [QSvgRenderer](https://doc.qt.io/qt-5/qsvgrenderer.html) | The small Fedora, Debian, Arch and Ubuntu logos on the Boxes tab, drawn in the app so every desktop has them |
| [proc(5): /proc/stat btime](https://man7.org/linux/man-pages/man5/proc_stat.5.html) | When this boot started. A Reboot required written before it is about the boot before, so it doesn't show |
| [QDBusConnection](https://doc.qt.io/qt-5/qdbusconnection.html) | Listening to logind |
| [QTimer](https://doc.qt.io/qt-5/qtimer.html) | The countdown to the next check |
| [Qt Style Sheets](https://doc.qt.io/qt-5/stylesheet-reference.html) | The cards, buttons, tabs and the GPU tab's radio buttons |
| [Python subprocess](https://docs.python.org/3/library/subprocess.html), [json](https://docs.python.org/3/library/json.html), [pathlib](https://docs.python.org/3/library/pathlib.html), [re](https://docs.python.org/3/library/re.html) | The small jobs around it |
| [QThread](https://doc.qt.io/qt-5/qthread.html) | Checking for LinuxTweaks updates and downloading them without freezing About |
| [QPainter](https://doc.qt.io/qt-5/qpainter.html) | Drawing the on/off switches and the spinning dots |
| [Python pty](https://docs.python.org/3/library/pty.html) | A pretend terminal, so dnf5 draws its live progress bars in the install window |
| [console_codes](https://man7.org/linux/man-pages/man4/console_codes.4.html) | What `\r`, `ESC[1A` and `ESC[0J` mean, so the window can redraw dnf's bars in place |
| [Python urllib](https://docs.python.org/3/library/urllib.request.html) | Downloading the new RPM from my repo or GitHub |
| [GitHub REST API: contents](https://docs.github.com/en/rest/repos/contents) | Finding the newest RPM in my GitHub folder |
| [QDialog](https://doc.qt.io/qt-5/qdialog.html) and [Qt::WindowFlags](https://doc.qt.io/qt-5/qt.html#WindowType-enum) | The new version popup since 8.2.35, my own window on top with what's new on it, not Plasma's bubble that was gone in 3 seconds |
| [QLayout::SetFixedSize](https://doc.qt.io/qt-5/qlayout.html#SizeConstraint-enum) | So that popup is exactly as tall as what's in it |

The tray doesn't ask for anything, it watches the state folder and redraws when a check is done:

```python
self.file_watcher = QFileSystemWatcher([str(STATE_DIR)])
```

#### Try it yourself

The smallest tray icon, save it as `tray.py` and run `python3 tray.py`:

```python
import sys
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QApplication, QMenu, QSystemTrayIcon

app = QApplication(sys.argv)
tray = QSystemTrayIcon(QIcon.fromTheme("system-software-update"))
menu = QMenu()
menu.addAction("Quit", app.quit)
tray.setContextMenu(menu)
tray.setToolTip("Hello from my tray")
tray.show()
app.exec_()
```

Run a command without freezing the window, and read its output as it comes:

```python
from PyQt5.QtCore import QProcess

proc = QProcess()
proc.readyReadStandardOutput.connect(lambda: print(bytes(proc.readAllStandardOutput()).decode()))
proc.finished.connect(lambda code, _: print("done, exit code", code))
proc.start("dnf", ["check-upgrade"])
```

Something every second, like my countdown:

```python
from PyQt5.QtCore import QTimer

timer = QTimer()
timer.timeout.connect(lambda: print("tick"))
timer.start(1000)
```

Why dnf's bars only move in a terminal. Into a pipe it prints a line per finished package, in a pretend terminal it draws its bars:

```python
import pty
pty.spawn(["dnf", "makecache", "--refresh"])
```

A Copy button, like the Health report's. Paste somewhere after running it:

```python
import sys
from PyQt5.QtWidgets import QApplication

app = QApplication(sys.argv)
QApplication.clipboard().setText("hello from my clipboard")
input("copied, paste it somewhere, then press Enter")
```

The newest RPM in my GitHub folder, the same way About looks for it:

```python
import json, urllib.request

url = "https://api.github.com/repos/tolgaerok/linuxtweaks/contents/LINUXTWEAKS/RPM/linuxtweaks-updater%20v7x"
files = json.load(urllib.request.urlopen(url))
print([f["name"] for f in files if f["name"].endswith(".rpm")])
```

### 🐚 Bash
| Source | What I used it for |
|---|---|
| [Bash manual](https://www.gnu.org/software/bash/manual/bash.html) | Everything, more than once |
| [flock](https://man7.org/linux/man-pages/man1/flock.1.html) | One check at a time, so the tray and the timer don't run over each other |
| [ShellCheck](https://www.shellcheck.net/) | Catching my mistakes before they ship |

```bash
exec {check_lock}>"$STATE_DIR/.check.lock"
flock -n "$check_lock" || exit 0
```

#### Try it yourself

Only one copy of a script at a time:

```bash
exec {lock}>/tmp/my-script.lock
flock -n "$lock" || { echo "already running"; exit 0; }
echo "working…"; sleep 10
```

Check what you're handed before using it, like every one of my root helpers does:

```bash
size="$1"
[[ $size =~ ^[0-9]+$ ]] && ((size >= 10 && size <= 150)) || { echo "not a size: $size"; exit 2; }
echo "ok, $size"
```

Read `key=value` lines into variables:

```bash
while IFS='=' read -r key value; do
    echo "$key is $value"
done < <(printf 'swappiness=180\nsize=50\n')
```

Count how often each line shows up, the trick behind the Health card's ×N:

```bash
printf 'apple\npear\napple\napple\n' | sort | uniq -c | sort -rn
```

### 🎨 The look
| Source | What I used it for |
|---|---|
| [Nord](https://www.nordtheme.com/docs/colors-and-palettes) | Every colour in the window |
| [Shields.io](https://shields.io/) | The badges at the top of the README. Since 8.2.36 the Fedora and Solus tags next to the name in the window use the same two blues |
| [Qt Style Sheets: border-radius](https://doc.qt.io/qt-5/stylesheet-reference.html#border-radius) | Rounding a plain QLabel into that tag, no picture needed |

---

[🏠 Wiki home](Home.md) · [⬆ Top](#top)
