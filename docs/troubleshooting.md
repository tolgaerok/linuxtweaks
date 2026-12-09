<a id="top"></a>

# 🛠️ Troubleshooting

[🏠 Wiki home](Home.md) · [⬅ README](../README.md)

<details>
<summary><b>No tray icon?</b></summary>

```bash
linuxtweaks-updater
```
It tells you if it just started or was already running. To see what it prints while it runs:
```bash
linuxtweaks-updater --foreground
```
</details>

<details>
<summary><b>Checks not running?</b></summary>

```bash
systemctl --user --no-pager status linuxtweaks-updater-check.timer
journalctl --user --no-pager -u linuxtweaks-updater-check.service
```
</details>

<details>
<summary><b>Weekly maintenance not running?</b></summary>

It's a system timer, so no `--user`:
```bash
systemctl --no-pager status linuxtweaks-updater-maintenance.timer
```
</details>

<details>
<summary><b>Want to see everything it did?</b></summary>

**Logs** in the window, or check by hand:
```bash
linuxtweaks-updater-check
```
</details>

<details>
<summary><b>Says no internet, but I'm online?</b></summary>

It goes by NetworkManager. Online for real is State 70, check yours:
```bash
nmcli networking connectivity
```
`full` is online. `limited` or `portal` means NetworkManager can't reach the internet from here, a hotel or cafe login page does that. Log in there and it checks by itself.
</details>

<details>
<summary><b>A change says "the password box was cancelled"</b></summary>

Nothing changed. Try again and type your password. It's remembered for about 5 minutes after.
</details>

<details>
<summary><b>Memory won't restart zram</b></summary>

What's in swap wouldn't fit in your free RAM. Close a few big apps, or change it right after a reboot. Swappiness on its own always works.
</details>

## Using it
**Left click** the tray icon for the LinuxTweaks window, click again to close it. Drag it to any size, the tabs scroll when they don't fit, and the scrollbar always shows so you know there's more. Top right on every tab: **What's new**, **Logs** and **About**, which has **Check for LinuxTweaks updates** and the full guide under **Help**. Dots spin next to the name while anything is busy.

| Tab | What's in it |
|---|---|
| **🫟 Updates** | What's waiting with Install updates…, See them and Check now. Reboot needed or not. 🧹 Not needed any more when there's something to tidy: packages nothing needs, Flatpak runtimes nothing uses and old pinned ones, with Remove them. Settings: check every, popups, weekly maintenance, keep logs up to, share anonymous usage, and the 📊 card with what went out last. Closing Available updates brings you back here |
| **💽 Drives** | A card per drive: scheduler and read-ahead dropdowns, 🔒 *kept at boot* when your pick is saved. Scheduler info explains each one |
| **🧠 Memory** | What zram and swappiness are now, change them, Recommended for this pc, What these mean. Desktop tweaks switches under it |
| **🌐 Network** | Your connection right now, switches for BBR, buffers, CAKE, Wi-Fi power saving, IPv6 and network shares |
| **🐧 Kernels** | Every kernel, Show which one boots, Boot by default, Remove, and on Fedora which new kernels take over. Under them the CPU scheduler: scx scheduler and mode, Apply, Keep it after a reboot, Back to the default |
| **🎮 GPU** | Fedora: where the driver comes from, the branch, multimedia, and the tweaks with Apply all tweaks. All 3 with NVIDIA: NVIDIA VRAM limit, its switch, the list, on the GPU right now with + Add, Apply |
| **📦 Boxes** | Distrobox: what's set up, My boxes with their logos and Open terminal, Update, Stop and Delete, New box. On Fedora, Apps like LumineCapture |
| **❄️ Nix** | Install a program for good or try it without installing, Look it up, what's installed with Remove, Update them, Free up space, and nix-shell with your ~/default.nix. Refreshes by itself, Fix Nix when part of it's missing |
| **🧩 Extras** | One switch per fix, with what it does and how. WPS Office's cloud helper, samba sharing on Fedora and AerynOS, and on Solus LumineCapture, MEGAsync and eopkg 6 |
| **🩺 Health** | Fourteen checks on cards (the newest are Firmware, Wake from sleep and Clock), Check again, Count from now, 📋 Report…, and a fix button where there is one |

**Right click** the tray icon for the short menu, each line has its own little Nord icon:

| Menu item | What it does |
|---|---|
| **Status line** | Updates waiting or up to date, and the security fixes |
| **Reboot now** | Only there when an update needs a reboot |
| **Install 7 updates…** | Only there when something's waiting, with the count. Opens Available updates, pick Install all, DNF (or eopkg) only or Flatpak only |
| **Check for updates** | Checks right now with a fresh list, you always get a popup with the answer |
| **Settings…** | The LinuxTweaks window, same as a left click on the icon |
| **Exit** | Closes the tray until you log in again |

## From the terminal
```bash
linuxtweaks-updater                     # start the tray, you can close the terminal after
linuxtweaks-updater --foreground        # start it and keep its output in the terminal
linuxtweaks-updater-check               # check and list what's waiting
linuxtweaks-updater-upgrade             # install everything
linuxtweaks-updater-upgrade --dnf       # DNF only (Fedora)
linuxtweaks-updater-upgrade --eopkg     # eopkg only (Solus)
linuxtweaks-updater-upgrade --flatpak   # Flatpak only
```

## Undo a tweak
Turning a switch off in the app is the easy way. By hand, delete the file and reboot:

| Tweak | File |
|---|---|
| Drive schedulers and read-ahead | `/etc/udev/rules.d/99-linuxtweaks-io-schedulers.rules` |
| zram size and compression | `/etc/systemd/zram-generator.conf` (a `.bak` copy of your old one sits next to it) |
| Swappiness and memory | `/etc/sysctl.d/99-zz-memtune.conf` |
| Network and Desktop tweaks | `/etc/sysctl.d/99-zz-desktop-performance.conf` |
| No freeze when RAM runs out | `/etc/tmpfiles.d/linuxtweaks-mglru.conf` |
| Browser in RAM | no file, the profile is `<profile>` (a link) and `<profile>.disk`. Flick it off, or with the browser closed: `rm <profile> && mv <profile>.disk <profile>`, then `systemctl --user disable --now linuxtweaks-updater-browser-ram@firefox.service linuxtweaks-updater-browser-ram-save@firefox.timer` |
| CAKE | `/etc/NetworkManager/dispatcher.d/90-cake` |
| Drop network shares | `/etc/NetworkManager/dispatcher.d/50-linuxtweaks-netmounts` (and its link in `pre-down.d`), short timeouts on sshfs lines in `/etc/fstab`, your old one is `/etc/fstab.bak-linuxtweaks` |
| Keep Wi-Fi awake | `/etc/NetworkManager/conf.d/wifi-powersave-off.conf` |
| Keep logs up to | `/etc/systemd/journald.conf.d/10-size.conf` |
| Quick reboot | `~/.config/systemd/user/plasma-plasmashell.service.d/10-stop-timeout.conf`, delete it and run `systemctl --user daemon-reload` |
| CPU scheduler kept after a reboot | `/etc/scx_loader/config.toml` |
| Extra DNS for boxes | `/etc/systemd/resolved.conf.d/90-linuxtweaks-dns.conf`, then `sudo systemctl restart systemd-resolved` |
| WPS Office's cloud helper | `linuxtweaks-wps-mask-boot.service` and `linuxtweaks-wps-mask.path` in `/etc/systemd/system`, `sudo systemctl disable --now` them first |
| Samba sharing (Fedora, AerynOS) | what it turned on is listed in `/etc/samba/.lt-samba-setup`. Switch it off in Extras first |
| Background extras (Fedora) | Undo on the Health card. By hand: `sudo systemctl enable --now dnf-makecache.timer` (or `abrtd`, `pmcd`), and delete `~/.config/autostart/org.kde.discover.notifier.desktop` for Discover's notifier. KMail, on both: Put it back on the card, or `sudo dnf install kmail kontact` / `sudo eopkg it kmail kontact` |
| Wake from sleep | **Let everything wake it again** on the Health card. By hand: `sudo rm /etc/udev/rules.d/90-linuxtweaks-wake.rules` and reboot |
| NVIDIA VRAM limit | `/etc/nvidia/nvidia-application-profiles-rc.d/linuxtweaks-vram-limit`, delete it and restart the apps |
| GPU tweaks (Fedora) | `/etc/modprobe.d/linuxtweaks-nvidia.conf`, and `preempt=full` / `transparent_hugepage=always` come off with `sudo grubby --update-kernel=ALL --remove-args="preempt transparent_hugepage"` |

The same files on Fedora and Solus.

Check what each drive uses with `grep "" /sys/block/*/queue/scheduler`, the one in `[brackets]` is in use.

---

[🏠 Wiki home](Home.md) · [⬆ Top](#top)
