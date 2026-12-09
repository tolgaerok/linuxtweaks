<a id="top"></a>

# 📊 Usage sharing

[🏠 Wiki home](Home.md) · [⬅ README](../README.md)

A day after you update, a popup asks if you'll send me a tiny anonymous hello once a week, so I can see which versions and distros people run and what to fix next. **No thanks** or closing it means it never asks again and nothing is ever sent.

| Sent once a week | Never sent |
|---|---|
| LinuxTweaks version | Your name, hostname or machine id |
| Distro and release | Your IP, the server doesn't keep it |
| Desktop and graphics make | Package lists, files or logs |
| Roughly how long it's been installed | Anything else |
| How many update checks worked or failed | |
| The country and state, worked out from the connection | Your city or internet provider |

Two more tick boxes, each its own yes. People who said yes before get asked about them once:

| About this PC | What LinuxTweaks does here |
|---|---|
| Graphics driver (i915, amdgpu, nouveau, nvidia 615...) | The names of my switches you've got on |
| Laptop or desktop, Intel or AMD and a thread count | Which Health cards aren't green |
| RAM rounded up, NVMe, SSD or HDD, the file system | |
| UEFI or BIOS, Secure Boot, kernel series, Wayland or X11, swap | |

No exact CPU or card model, no PC make, model or serial, no exact RAM or disk sizes. It tells me who the GPU tab and the egl switch are really for, who's on 8 GB, what nobody uses and what goes wrong most.

**Show me** in the popup has the exact line that goes out. The 📊 card under Settings shows what went out last, each bit on its own little card, and when the next one goes. Change your mind any time with **Share anonymous usage, once a week** in Settings. A thank you pops up for 10 seconds after each one. When LinuxTweaks or your distro updates, it tells my server the new version straight away and that week's hello gets changed, no new one, so the numbers match what's out. There's no id for your PC in it, the same idea as Fedora's own countme. How it works is on the [sources page](#-usage-sharing-only-if-you-say-yes).

## 🎩 On Fedora

### 📊 Usage sharing, only if you say yes
A day after you get 8.2.65 or newer, a popup asks if you'll send me a tiny hello once a week. Say no, or close it, and it never asks again and nothing is ever sent. Say yes and once a week it sends the LinuxTweaks version, distro and release, desktop, graphics make, roughly how long it's been installed, and how many update checks worked or failed. No name, no machine id, no package lists, no files. **Show me** has the exact line, and the card under Settings shows what went out last, each bit on its own little card. One switch turns it off.

There's no id for your PC at all. That's Fedora's countme idea: each PC says hello once a week, so counting the hellos in a week is counting the PCs. The age bucket is countme's too, 1 to 4. An upgrade shows because the hello after it says what it was before. With one hello a week the stats sat on the old version for up to 7 days, so since 8.2.73 the tray also says `/moved` straight after LinuxTweaks or the distro moves up. The Worker finds that week's hello by what it said (distro, release, version, desktop, graphics, country) and changes it, still no id and no extra row, so a PC still counts once a week. Two PCs that look the same are the same in the counts, it doesn't matter which row moves. My stats window takes the newest version from the README badges, what's really out, not from the hellos.

The hellos go to a small Cloudflare Worker of mine with a D1 database behind it. Cloudflare tells the Worker the country and the state, those get stored and the IP doesn't, and the Worker's logs are switched off. Cloudflare could also give it the city, the internet provider and a rough spot on the map, the Worker never asks for those. The ask first, show everything style is how KDE does it with KUserFeedback.

Since 8.2.82 there are two more tick boxes, each its own yes, and people who said yes before get asked once. **About this PC** sends rough bits only: the graphics driver from `/sys/class/drm`, laptop or desktop from hostnamectl, Intel or AMD and the thread count rounded up, RAM rounded up to 4, 8, 16, 32 or 64 GB, NVMe/SSD/HDD and the file system of /, UEFI and Secure Boot, the kernel series, Wayland or X11, and the swap type. **What LinuxTweaks does here** sends the names of my switches that are on (the files LinuxTweaks writes, plus preempt and THP on the boot line) and which Health cards weren't green the last time the tab looked. All read as you, nothing needs root.

| Source | What I used it for |
|---|---|
| [Fedora: DNF better counting](https://fedoraproject.org/wiki/Changes/DNF_Better_Counting) | countme: a weekly hello, no id, age buckets |
| [dnf5.conf: countme](https://dnf5.readthedocs.io/en/latest/dnf5.conf.5.html) | The option itself |
| [Cloudflare D1: prepared statements](https://developers.cloudflare.com/d1/worker-api/prepared-statements/) | `/moved`: `first()` gives the one row or null, then an UPDATE on it |
| [KUserFeedback](https://invent.kde.org/frameworks/kuserfeedback) | KDE's way: off till you say yes, says what it collects, a switch in settings |
| [Cloudflare Workers](https://developers.cloudflare.com/workers/) and [D1](https://developers.cloudflare.com/d1/) | The Worker that takes the hello and the database it goes in |
| [Workers: Request, cf properties](https://developers.cloudflare.com/workers/runtime-apis/request/) | `request.cf.country` and `request.cf.region`, the country and state without keeping the IP |
| [Workers Logs](https://developers.cloudflare.com/workers/observability/logs/workers-logs/) | Switched off, logs can keep request details |
| [ubuntu-report](https://github.com/ubuntu/ubuntu-report) | What not to do: it sends the exact CPU name, PC model, BIOS, disk and screen sizes. Mine stays rough |
| [KUserFeedback provider.h](https://invent.kde.org/frameworks/kuserfeedback/-/raw/master/src/provider/core/provider.h) | "About the system" and "how it's used" are separate levels, so two tick boxes |
| [hostnamectl](https://www.freedesktop.org/software/systemd/man/latest/hostnamectl.html) | `hostnamectl chassis`: desktop, laptop, vm and so on |
| [efivarfs](https://www.kernel.org/doc/html/latest/filesystems/efivarfs.html) and [mokutil.c](https://github.com/lcp/mokutil/blob/master/src/mokutil.c) | Secure Boot as you, no root: 4 bytes of attributes then the value, on = SecureBoot 1 and SetupMode 0 |
| [lsblk](https://man7.org/linux/man-pages/man8/lsblk.8.html) | `-s` walks from / up through LUKS and LVM to the disk, ROTA and TRAN say HDD, SSD or NVMe |

#### Try it yourself

What your PC would send, without sending anything:

```bash
cd /usr/lib/linuxtweaks-updater && python3 -m tray.usage
```

---

[🏠 Wiki home](Home.md) · [⬆ Top](#top)
