<a id="top"></a>

# 🎮 GPU

[🏠 Wiki home](Home.md) · [⬅ README](../README.md) · Jump to: [Fedora](#-on-fedora) · [Solus](#-on-solus) · [AerynOS](#-on-aerynos)

NVIDIA on Fedora comes from a third party repo: Negativo17 or RPM Fusion. Never both, they ship the same things under different names, and the tab warns you with a red box if both are on and moves you over to one cleanly. It picks the right driver branch for your card (the 580 branch for GTX 900 and 10 series, the newest for everything after), switches Negativo17's multimedia repo on or off, and has the tweaks Solus ships in its own NVIDIA package, with **Apply all tweaks** to turn them on with one password. Each one says *Needs reboot* or *Needs log out*, and greys out when your driver doesn't have it.

The **egl-wayland 1** switch keeps your desktop on the older Wayland bridge, the one Solus uses. Up to 8.2.80 it didn't really work: the driver loads every bridge it finds, so both got loaded and egl-wayland2 still came first. Since 8.2.81 it points the driver at a folder with every bridge except egl-wayland2, and updating to 8.2.81 moves you over by itself. A driver update that adds a new bridge gets picked up on its own. Log out and back in, then check: `grep -o 'libnvidia-egl-wayland[^ /]*' /proc/$(pgrep -nx plasmashell)/maps | sort -u` should only show `libnvidia-egl-wayland.so`. Flatpak apps keep their own bridges, the switch doesn't touch them. On the G4 (GTX 1650) the desktop felt quicker after the switch.

Solus doesn't get the driver part. Solus packages its own NVIDIA driver, you install it from the Software Center the way the [Solus NVIDIA guide](https://help.getsol.us/docs/user/hardware/nvidia-gpu-drivers) says, and it already has those tweaks.

**🟩 NVIDIA VRAM limit**, on all 3, only with the NVIDIA driver (Solus and AerynOS get a GPU tab with just this). Browsers, chat apps and terminals stop sitting on spare video memory, so games get more of it. It's the same setting NVIDIA's driver already uses for plasmashell and kwin. Flick it on, take apps off the list or add what's on the GPU right now with **+ Add**, it shows how much each one uses. Restart an app for it to kick in, the card says which ones still need it. OpenGL apps only, Vulkan apps and games ignore it. Got a `limit-vram-usage` file from nvidia-all or aeryn already? The card offers to take its apps over. Idea from Frogging-Family's nvidia-all.

## 🎩 On Fedora

### 🎮 The GPU tab: NVIDIA, Negativo17 and RPM Fusion
Fedora can't ship the NVIDIA driver or full codecs, so they come from a third party repo. There are two good ones, [Negativo17](https://negativo17.org/nvidia-driver/) and [RPM Fusion](https://rpmfusion.org/Howto/NVIDIA), and they **can't be mixed**. They ship the same things under different names: with both on, updates fail or the driver gets swapped half way. The GPU tab lets you pick one, warns when both are on, and moves you over cleanly.

Then which branch. NVIDIA's 590 and up dropped Maxwell, Pascal and Volta (GTX 900, GTX 10, my laptop's GTX 950M). The 580 branch is their last one, both repos have it, and the tab picks it by itself for those cards.

Then the settings Solus ships in its own nvidia package that Fedora doesn't: faster GPU memory (PAT), no memory zeroing, nova blocked, egl-wayland 1, full preemption and hugepages. That's where the "Same as Solus" button comes from. [The Solus page](#-nvidia-on-solus) has Solus's own words on each one.

| Source | What I used it for |
|---|---|
| [Negativo17: NVIDIA driver](https://negativo17.org/nvidia-driver/) | His repo, the package names (`nvidia-driver`, `akmod-nvidia`, `nvidia-driver-cuda`, `nvidia-driver-libs.i686`), open vs closed modules, Secure Boot |
| [Negativo17: 580 LTS repository](https://negativo17.org/nvidia-driver-580-lts-repository/) | `fedora-nvidia-580` for Maxwell, Pascal and Volta, and priority 90 so his multimedia repo doesn't pull in a newer driver |
| [Negativo17: Multimedia](https://negativo17.org/multimedia/) | `fedora-multimedia`: full ffmpeg, the codecs, HandBrake, mpv |
| [RPM Fusion: Configuration](https://rpmfusion.org/Configuration) | Turning on free and nonfree |
| [RPM Fusion: NVIDIA howto](https://rpmfusion.org/Howto/NVIDIA) | `akmod-nvidia`, the `-580xx` packages, and waiting for the akmod to build before you reboot |
| [RPM Fusion: Multimedia](https://rpmfusion.org/Howto/Multimedia) | Swapping `ffmpeg-free` for full ffmpeg |
| [Fedora: Enabling RPM Fusion](https://docs.fedoraproject.org/en-US/quick-docs/rpmfusion-setup/) | Fedora's own page on it |
| [Fedora Workstation: third-party repositories](https://docs.fedoraproject.org/en-US/workstation-working-group/third-party-repos/) | What Fedora offers you itself, and that it doesn't support what's in them |
| [NVIDIA: Unix graphics deprecation schedule](https://forums.developer.nvidia.com/t/unix-graphics-feature-deprecation-schedule/60588) | 580 is the last branch for Maxwell, Pascal and Volta |
| [NVIDIA driver README (580)](https://download.nvidia.com/XFree86/Linux-x86_64/580.95.05/README/index.html) | The `NVreg_` options, [power management](https://download.nvidia.com/XFree86/Linux-x86_64/580.95.05/README/powermanagement.html) and the [open kernel modules](https://download.nvidia.com/XFree86/Linux-x86_64/580.95.05/README/kernel_open.html) |
| [NVIDIA open GPU kernel modules](https://github.com/NVIDIA/open-gpu-kernel-modules) | Which cards the open modules support (Turing and newer) |
| [egl-wayland](https://github.com/NVIDIA/egl-wayland) and [egl-wayland2](https://github.com/NVIDIA/egl-wayland2) | The two Wayland bridges, and how the JSON files pick one |
| [eglexternalplatform](https://github.com/NVIDIA/eglexternalplatform) | How the driver finds the bridges. It loads every JSON it finds, so a file in `/etc` can't hide egl-wayland2. The egl-wayland 1 switch points `__EGL_EXTERNAL_PLATFORM_CONFIG_DIRS` at its own folder instead, tested on the G4 (GTX 1650, 615.78): only egl-wayland 1 loads, Wayland, X11 and GBM still work |
| [environment.d(5)](https://www.man7.org/linux/man-pages/man5/environment.d.5.html) | Where that variable goes, `/etc/environment.d/90-linuxtweaks-egl-wayland1.conf`. Plasma's kwin and plasmashell are systemd user units, so they get it at the next login. Flatpak runtimes set their own value, so Flatpak apps aren't touched |
| [rpm file triggers](https://rpm.org/docs/6.0.x/manual/file_triggers.html) | A driver update that adds or drops a bridge JSON redoes the switch's links by itself |
| [Kernel: nova](https://docs.kernel.org/gpu/nova/index.html) | The new in-kernel NVIDIA driver the tab blocks |
| [modprobe.d](https://man7.org/linux/man-pages/man5/modprobe.d.5.html) | Where the driver options and the blacklist go |
| [Arch Wiki: NVIDIA](https://wiki.archlinux.org/title/NVIDIA) | Plain explanations of most of the above |

The rule the tab follows, before anything moves to Negativo17's multimedia: RPM Fusion's `*-freeworld` add-ons pin old libraries, so Fedora's plain version goes back in where there is one, the rest goes:

```bash
for fw in $(rpm -qa --qf '%{NAME}\n' '*-freeworld' | sort -u); do
	plain=${fw%-freeworld}
	if [ -n "$(dnf5 repoquery --available --qf '%{name}\n' "$plain")" ]; then
		dnf swap --allowerasing "$fw" "$plain"
	else
		dnf remove --noautoremove "$fw"
	fi
done
```

A few things I learned the hard way:

- **Never NVIDIA's `.run` installer** on Fedora. RPM Fusion's own page warns it overwrites libraries the packages own.
- **Wait for akmod** after installing or changing the driver. It builds the module for your kernel, up to a few minutes. Reboot too early and you get basic graphics.
- **Secure Boot** needs the module signed with your own key, or turned off. Negativo17's page explains both.
- **PAT only shows up on the closed driver.** On the 580 closed module `UsePageAttributeTable` appears in `/proc/driver/nvidia/params`. The open modules (Turing and up) don't list it.
- **No memory zeroing is a trade.** It's a little faster, but memory the driver hands out isn't wiped first. Solus's own config file says it costs some security. Your call.

#### Try it yourself

**Is my card too old for the newest driver?** Below 7.5 means 580 is your last branch:

```bash
nvidia-smi --query-gpu=name,compute_cap,driver_version --format=csv,noheader
```

```
NVIDIA GeForce GTX 950M, 5.0, 580.178.04
```

**Open or closed driver?** `Dual MIT/GPL` is open, `NVIDIA` is closed:

```bash
modinfo -F license nvidia
```

**Which repo did my driver and codecs come from?** dnf remembers for every package:

```bash
dnf repoquery --installed --qf '%{name} %{from_repo}\n' | grep -E 'nvidia|ffmpeg|x265'
```

**Spot a clash before it bites.** Both kinds of repo on, or an RPM Fusion add-on left behind:

```bash
dnf repolist --enabled | grep -iE 'rpmfusion|negativo|multimedia|nvidia'
rpm -qa '*-freeworld'
```

**What's the driver really doing?** The settings from the GPU tab, live:

```bash
grep -E 'PageAttributeTable|InitializeSystemMemory|PreserveVideoMemory' /proc/driver/nvidia/params
```

**Which Wayland bridges get loaded?** The driver loads every JSON in its folders, lowest number first. With the egl-wayland 1 switch on and a fresh login, only `libnvidia-egl-wayland.so` should show up:

```bash
echo "$__EGL_EXTERNAL_PLATFORM_CONFIG_DIRS"
grep -o 'libnvidia-egl-wayland[^ /]*' /proc/$(pgrep -nx plasmashell)/maps | sort -u
```

**Laptop with two GPUs?** Which one draws the desktop (`Default: yes`) and the environment that sends an app to the other one:

```bash
switcherooctl list
```

### 🟩 NVIDIA VRAM limit
On the 🎮 GPU tab, NVIDIA only. Browsers, chat apps and terminals stop sitting on spare video memory, so games get more of it. One switch, a list you can edit, and what's on the GPU right now with **+ Add**. It's one file, `/etc/nvidia/nvidia-application-profiles-rc.d/linuxtweaks-vram-limit`.

| Source | What I took from it |
|---|---|
| [NVIDIA README, Application Profiles](https://download.nvidia.com/XFree86/Linux-x86_64/570.169/README/profiles.html) | the driver reads `/etc/nvidia/nvidia-application-profiles-rc.d` when an OpenGL app starts, `procname` has to be the program's file name exactly, JSON with `#` comments |
| [Frogging-Family nvidia-all, limit-vram-usage](https://github.com/Frogging-Family/nvidia-all/blob/master/nvidia-all-config/system/limit-vram-usage) | the idea and the starting app list |
| [aerynOS nvidia-graphics-driver recipe](https://github.com/AerynOS/recipes/blob/main/n/nvidia-graphics-driver/pkg/limit-vram-usage) | aeryn ships the same list with code, coolercontrol, electron and yakuake added, so those are in mine too |
| [KDE bug 499560](https://bugs.kde.org/show_bug.cgi?id=499560) | plasmashell grabbing 500 MB and more of VRAM on NVIDIA, why the driver's own profile already limits it |

## 🌀 On Solus

### 🎮 NVIDIA on Solus
Solus packages the driver itself, matched to your kernel. You install it from GNOME Software or KDE Discover. The [Solus NVIDIA guide](https://help.getsol.us/docs/user/hardware/nvidia-gpu-drivers) says which one:

- **Open kernel modules** if your card is on NVIDIA's list for them (Turing, GTX 16xx and RTX, and newer). My G4's GTX 1650 runs `nvidia-open-current`.
- **580 proprietary** for Maxwell, Pascal and Volta, the last branch with updates for them.
- **470 legacy** only for Kepler, LTS kernel only, and on its way out.
- The `current` or `LTS` package has to match the kernel you run.

The Fedora build's "Same as Solus" settings come straight from Solus's own `/usr/lib/modprobe.d/nvidia.conf`, and Solus explains them in it:

- `NVreg_UsePageAttributeTable=1`: the better memory management method (PAT)
- `NVreg_InitializeSystemMemoryAllocations=0`: memory isn't cleared before the GPU gets it. Solus's own note: potentially faster, *"at the cost of increased security risks"*
- `NVreg_DynamicPowerManagement=0x02` and `NVreg_EnableS0ixPowerManagement=1`: power saving for Turing and newer laptops
- `nvidia-blacklist.conf` blocks nouveau and the new nova driver

| Source | What I used it for |
|---|---|
| [Solus: NVIDIA GPU drivers](https://help.getsol.us/docs/user/hardware/nvidia-gpu-drivers) | Which driver for which card, current vs LTS |
| [NVIDIA open GPU kernel modules](https://github.com/NVIDIA/open-gpu-kernel-modules) | Which cards the open modules run on |
| [NVIDIA: Unix graphics deprecation schedule](https://forums.developer.nvidia.com/t/unix-graphics-feature-deprecation-schedule/60588) | 580 as the last branch for Maxwell, Pascal and Volta |
| [NVIDIA driver README (580)](https://download.nvidia.com/XFree86/Linux-x86_64/580.95.05/README/index.html) | What each `NVreg_` option does |
| [Kernel: nova](https://docs.kernel.org/gpu/nova/index.html) | The in-kernel driver Solus blocks |

#### Try it yourself

**Which NVIDIA packages do I have?**

```bash
eopkg li | grep -i nvidia
```

**Solus's own driver settings, with its comments:**

```bash
cat /usr/lib/modprobe.d/nvidia.conf /usr/lib/modprobe.d/nvidia-blacklist.conf
```

**Open modules or proprietary?** `Dual MIT/GPL` is open, `NVIDIA` is proprietary. And is the card new enough for open (7.5 and up)?

```bash
modinfo -F license nvidia
nvidia-smi --query-gpu=name,compute_cap,driver_version --format=csv,noheader
```

**Which driver is the kernel actually using?**

```bash
lspci -k | grep -A3 -E 'VGA|3D'
```

### 🟩 NVIDIA VRAM limit
On the 🎮 GPU tab, NVIDIA only. Browsers, chat apps and terminals stop sitting on spare video memory, so games get more of it. One switch, a list you can edit, and what's on the GPU right now with **+ Add**. It's one file, `/etc/nvidia/nvidia-application-profiles-rc.d/linuxtweaks-vram-limit`.

| Source | What I took from it |
|---|---|
| [NVIDIA README, Application Profiles](https://download.nvidia.com/XFree86/Linux-x86_64/570.169/README/profiles.html) | the driver reads `/etc/nvidia/nvidia-application-profiles-rc.d` when an OpenGL app starts, `procname` has to be the program's file name exactly, JSON with `#` comments |
| [Frogging-Family nvidia-all, limit-vram-usage](https://github.com/Frogging-Family/nvidia-all/blob/master/nvidia-all-config/system/limit-vram-usage) | the idea and the starting app list |
| [aerynOS nvidia-graphics-driver recipe](https://github.com/AerynOS/recipes/blob/main/n/nvidia-graphics-driver/pkg/limit-vram-usage) | aeryn ships the same list with code, coolercontrol, electron and yakuake added, so those are in mine too |
| [KDE bug 499560](https://bugs.kde.org/show_bug.cgi?id=499560) | plasmashell grabbing 500 MB and more of VRAM on NVIDIA, why the driver's own profile already limits it |
| [Solus nvidia-580-glx-driver](https://github.com/getsolus/packages/blob/main/packages/n/nvidia-580-glx-driver/pspec_x86_64.xml) | Solus ships NVIDIA's own profile file, the setting is there. Solus has no GPU tab, it gets one with just this card |

## 🪨 On AerynOS

### 🟩 NVIDIA VRAM limit
On the 🎮 GPU tab, NVIDIA only. Browsers, chat apps and terminals stop sitting on spare video memory, so games get more of it. One switch, a list you can edit, and what's on the GPU right now with **+ Add**. It's one file, `/etc/nvidia/nvidia-application-profiles-rc.d/linuxtweaks-vram-limit`.

| Source | What I took from it |
|---|---|
| [NVIDIA README, Application Profiles](https://download.nvidia.com/XFree86/Linux-x86_64/570.169/README/profiles.html) | the driver reads `/etc/nvidia/nvidia-application-profiles-rc.d` when an OpenGL app starts, `procname` has to be the program's file name exactly, JSON with `#` comments |
| [Frogging-Family nvidia-all, limit-vram-usage](https://github.com/Frogging-Family/nvidia-all/blob/master/nvidia-all-config/system/limit-vram-usage) | the idea and the starting app list |
| [aerynOS nvidia-graphics-driver recipe](https://github.com/AerynOS/recipes/blob/main/n/nvidia-graphics-driver/pkg/limit-vram-usage) | aeryn ships the same list with code, coolercontrol, electron and yakuake added, so those are in mine too |
| [KDE bug 499560](https://bugs.kde.org/show_bug.cgi?id=499560) | plasmashell grabbing 500 MB and more of VRAM on NVIDIA, why the driver's own profile already limits it |
| [aerynOS nvidia-graphics-driver stone.yaml](https://github.com/AerynOS/recipes/blob/main/n/nvidia-graphics-driver/stone.yaml) | aeryn's copy goes in a `/usr/share/nvidia/...-rc.d` folder NVIDIA's README doesn't list, so mine goes in `/etc` where the driver does look. aeryn gets a GPU tab with just this card |

---

[🏠 Wiki home](Home.md) · [⬆ Top](#top)
