<a id="top"></a>

# 🐧 Kernels

[🏠 Wiki home](Home.md) · [⬅ README](../README.md) · Jump to: [Fedora](#-on-fedora) · [Solus](#-on-solus) · [AerynOS](#-on-aerynos)

Every installed kernel, which one you're running and which one boots by default. Make another one the default and remove old ones safely. On Fedora that's grubby, and you can pick which new kernels take over when they install, so a Fedora kernel update doesn't push out your CachyOS one. On Solus it's clr-boot-manager with its `current` and `lts` kernels.

Under them, **⚡ CPU scheduler (sched_ext)**: pick an scx scheduler and a mode from dropdowns, like a drive's scheduler in Drives. Each one says what it's good for, ★ says what suits this PC (lavd on a laptop, flash on a desktop), and **Keep it after a reboot** decides if it's just for now or saved. Only the ones you've actually got show up, scx_loader can know more than scx-scheds ships. **flash** in auto is the Solus default. It needs `scx-scheds` and `scx-tools`. Solus has them, on Fedora they come from the CachyOS addons COPR (`sudo dnf copr enable bieszczaders/kernel-cachyos-addons`). On Fedora the card has a button for that: **Install what it needs** when they're missing, **Reinstall / check packages** when they're there. It opens a window with the steps and dnf's own output as it runs, green at the end or red with the reason. On Ultramarine it uses Terra instead of the COPR. From my scx-picker.sh.

On aerynOS, the **States** card lists your moss states. **Name it** gives a state a name you'll remember (for example "before the printing fix"), and the name shows on its row. Names are kept in `~/.config/aeryn-states/labels.txt`, moss never sees them. When **Tidy old states** removes states, their names go too.

There are two more tabs. **📊 Disk space** shows how full each disk is, from duf, with a bar that goes yellow past 75% and red past 90%. Network shares show too if you flick **Look at shares too** on. **📶 Traffic** is live, from bandwhich: which app is sending and getting what right now, who it talks to, and every connection if you want them. It stops when you leave the tab. No password, it runs as root through my helper. Fedora has duf but no bandwhich in its own repos. On Fedora the Traffic tab has a **⬇ Get bandwhich** button: one password, it adds Terra (Fyra Labs) and installs bandwhich, then LinuxTweaks restarts on the Traffic tab ready to go.

## 🎩 On Fedora

### 🐧 Kernels
| Source | What I used it for |
|---|---|
| [grubby](https://github.com/rhboot/grubby) | Showing and setting which kernel boots by default, and adding `preempt=full` and `transparent_hugepage=always` to every kernel |
| [Kernel parameters](https://docs.kernel.org/admin-guide/kernel-parameters.html) | `preempt=`, `transparent_hugepage=` and `rd.driver.blacklist=` |
| [dracut.cmdline](https://man7.org/linux/man-pages/man7/dracut.cmdline.7.html) | Keeping nouveau and nova out of the ramdisk |
| [CachyOS kernels](https://github.com/CachyOS/linux-cachyos) | Keeping a CachyOS kernel as the default when Fedora installs a new one. They're built with full preemption already |

```bash
grubby --set-default "/boot/vmlinuz-$k"
grubby --update-kernel=ALL --remove-args="preempt" --args="preempt=full"
```

#### Try it yourself

```bash
uname -r                          # the kernel you're running
ls /lib/modules                   # every kernel you have
sudo grubby --default-kernel      # the one that boots next time
rpm -qa 'kernel*core*'            # which package each one came from
```

**Is my kernel built for a snappy desktop?** `CONFIG_PREEMPT=y` is full preemption built in, the CachyOS way. Fedora's own kernel has `PREEMPT_DYNAMIC` and you pick with `preempt=` on the command line:

```bash
grep -E '^CONFIG_PREEMPT(_DYNAMIC)?=|^CONFIG_HZ=' /lib/modules/$(uname -r)/config
tr ' ' '\n' < /proc/cmdline | grep -E 'preempt|transparent|blacklist'
```

### ⚡ CPU scheduler: sched_ext
Linux 6.12 and up can swap the CPU scheduler for a BPF one while the PC runs, and back again if it misbehaves. The Kernels tab's CPU scheduler card is my scx-picker.sh with dropdowns: pick a scheduler and a mode, Apply, and **Keep it after a reboot** writes scx_loader's config. Solus runs **flash** in auto out of the box.

| Source | What I used it for |
|---|---|
| [Kernel: sched_ext](https://docs.kernel.org/scheduler/sched-ext.html) | What sched_ext is, and why a broken scheduler just falls back to the normal one |
| [sched-ext/scx](https://github.com/sched-ext/scx) | The schedulers themselves, what each is for, and scx_loader with its `scxctl` |
| [sched-ext/scx-loader](https://github.com/sched-ext/scx-loader) | scx_loader and `scxctl`, what the card talks to. `scxctl get` says it three ways (`cmd_get` in crates/scxctl): in a mode, with its own defaults, or with arguments. The card reads all three |
| [CachyOS addons COPR](https://copr.fedorainfracloud.org/coprs/bieszczaders/kernel-cachyos-addons/) | Fedora hasn't packaged the schedulers, `scx-scheds` and `scx-tools` come from here |
| [CachyOS wiki: sched_ext](https://wiki.cachyos.org/configuration/sched-ext/) | `scx-tools` has scx_loader and `scxctl`, turn it on with `systemctl enable --now scx_loader.service`, and the old scx.service must not run next to it |
| [Terra: scx-tools spec](https://github.com/terrapkg/packages/blob/frawhide/anda/system/scx-tools/stable/scx-tools.spec) | Ultramarine has Terra on, and it carries `scx-tools` and `scx-scheds` (`-nightly` names, not `-git`). They need each other, which is why the button doesn't add the COPR there |
| [Terra: scx-scheds spec](https://github.com/terrapkg/packages/blob/frawhide/anda/system/scx-scheds/stable/scx-scheds.spec) | Shows `/usr/bin/scxtui`, the file Terra and the COPR both ship, that's what broke the 25 Nov upgrade. Fedora's button keeps Terra's `scx-*` out for that run |
| [Ultramarine release spec](https://github.com/Ultramarine-Linux/release/blob/main/ultramarine-release.spec) | `ID=ultramarine` and `ID_LIKE=fedora` in os-release, that's how the helper knows which one it's on |
| [Steam Deck and lavd](https://github.com/sched-ext/scx/tree/main/scheds/rust/scx_lavd) | Why lavd is the one for games and laptops |

What Apply runs, as root through my helper:

```bash
scxctl switch --sched lavd --mode gaming || scxctl start --sched lavd --mode gaming
```

The Fedora button runs this as root through my helper (`scx-install`). It stops if the kernel has no `CONFIG_SCHED_CLASS_EXT`, adds the COPR if it's off, installs only what's missing (the `-git` ones count as installed), then turns scx_loader on. Reinstall also puts the scx packages that are there back:

```bash
grep CONFIG_SCHED_CLASS_EXT /boot/config-$(uname -r)
sudo dnf copr enable bieszczaders/kernel-cachyos-addons
sudo dnf install --setopt='terra.excludepkgs=scx-*' scx-tools scx-scheds
sudo systemctl enable --now scx_loader.service
```

The dropdown only shows the schedulers you've actually got. `scxctl list` names every one the loader knows about, even ones that aren't on your pc. On 9 Dec aeryn had 8 like that and picking one just failed.

#### Try it yourself

```bash
scxctl get                       # what's running now
scxctl list                      # what scx_loader knows, not all of them may be installed
ls /usr/bin/scx_*                # the ones you've actually got
cat /sys/kernel/sched_ext/state  # enabled means a sched_ext scheduler is in charge
cat /etc/scx_loader/config.toml  # what starts at boot, if you kept one
```

## 🌀 On Solus

### 🐧 Kernels and boot
Solus boots with clr-boot-manager, not GRUB and grubby, and ships two kernels: `current` and `lts`. The Kernels tab uses it to pick which one boots.

| Source | What I used it for |
|---|---|
| [Solus: boot management](https://help.getsol.us/docs/user/quick-start/boot-management) | clr-boot-manager the Solus way |
| [Solus: add new kernels](https://help.getsol.us/docs/user/quick-start/kernel-management/add-new-kernels) and [remove old ones](https://help.getsol.us/docs/user/quick-start/kernel-management/remove-old-kernels) | current vs LTS |
| [clr-boot-manager](https://github.com/clearlinux/clr-boot-manager) | `list-kernels`, `set-kernel`, `set-timeout` |
| [Kernel: transparent hugepages](https://docs.kernel.org/admin-guide/mm/transhuge.html) | Why Solus's `always` feels snappier |

#### Try it yourself

```bash
uname -r                                   # the kernel you're running
ls /usr/lib/kernel                         # what's installed
sudo clr-boot-manager list-kernels         # what can boot, * marks the default
grep -E '^CONFIG_PREEMPT=|^CONFIG_HZ=' /usr/lib/kernel/config-$(uname -r)   # built for a snappy desktop?
cat /sys/kernel/mm/transparent_hugepage/enabled
```

## 🪨 On AerynOS

### 🐧 Kernels and the boot menu
No clr-boot-manager on AerynOS. blsforme writes the boot entries by itself on every sync, and Space at boot gets you the menu. The Kernels tab adds or removes a kind of kernel (stable, lts) and does the NVIDIA modules with it. Each kernel says which package and variant it is in `/usr/lib/kernel/<version>/boot.json`.

**Show the boot menu** in Kernels gives you 3 seconds to pick a kernel and it sticks after updates. blsforme writes `loader.conf` fresh every sync with only `default "aerynos*"`, so a timeout in there gets wiped. `bootctl set-timeout` saves it in an EFI variable instead, and that beats `loader.conf` anyway.

| Source | What I took from it |
|---|---|
| [blsforme systemd_boot/mod.rs](https://github.com/AerynOS/blsforme/blob/main/blsforme/src/bootloader/systemd_boot/mod.rs) | `loader.conf` gets written fresh every sync, only the default line |
| [bootctl(1)](https://www.freedesktop.org/software/systemd/man/latest/bootctl.html) | `set-timeout` saves it, `""` puts the boot loader back to its own timeout |
| [systemd-boot(7)](https://www.freedesktop.org/software/systemd/man/latest/systemd-boot.html) | `LoaderConfigTimeout` sticks across boots |
| `man loader.conf` on the box | The EFI variable beats `loader.conf` for the timeout |

#### Try it yourself

```bash
ls /usr/lib/kernel/                        # every kernel you have
cat /usr/lib/kernel/*/boot.json            # which package each one came from
bootctl status 2>/dev/null | head -20      # what systemd-boot is doing
```

---

[🏠 Wiki home](Home.md) · [⬆ Top](#top)
