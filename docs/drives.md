<a id="top"></a>

# 💽 Drives

[🏠 Wiki home](Home.md) · [⬅ README](../README.md)

Every real drive on a card, with its I/O scheduler and read-ahead and a dropdown to change each one. A change works straight away and stays after a reboot, for that exact drive. This used to be my LinuxTweaks-IO app.

Each card also says which OS is on the drive, with **running now** on the one you booted and **boots first** on the first pick in the boot menu. No password. A drive that isn't mounted can't be read, so it shows the boot menu's name for it if there is one.

## 💽 Why your drive picks go by serial number
Linux names your drives at boot: sda, sdb and so on. Usually in the same order, but not always. A USB disk plugged in at boot, or a cable moved to another port, is enough to shuffle them, and a pick saved for "sda" would land on the wrong drive. A serial number never changes, so your pick stays with that exact drive. Drives without a serial are matched by name.

`adios` only exists on CachyOS kernels. Boot another kernel and that drive keeps the kernel's own pick for that boot.

If a tuned profile sets read-ahead (Fedora's throughput-performance does), tuned applies it at boot after mine and wins. The Drives tab tells you when that's the case.

## 🎩 On Fedora

### 💽 Drives: schedulers and read-ahead
| Source | What I used it for |
|---|---|
| [Kernel: switching I/O schedulers](https://docs.kernel.org/block/switching-sched.html) | `/sys/block/<drive>/queue/scheduler` and what each scheduler is for |
| [udev](https://www.freedesktop.org/software/systemd/man/latest/udev.html) | Rules that set a drive's scheduler every boot |
| [Arch Wiki: udev](https://wiki.archlinux.org/title/Udev) | Matching a drive by serial number instead of its name |
| [Arch Wiki: Improving performance](https://wiki.archlinux.org/title/Improving_performance) | Schedulers per drive type, and read-ahead |
| [tuned](https://github.com/redhat-performance/tuned) | Why a tuned profile can win over my read-ahead at boot |
| [CachyOS kernels](https://github.com/CachyOS/linux-cachyos) | The `adios` scheduler, only there on CachyOS kernels |

What a Drives tab rule looks like, pinned to the drive's serial so it can't land on the wrong disk (the serial here is made up):

```
ACTION=="add|change", SUBSYSTEM=="block", ENV{DEVTYPE}=="disk", ENV{ID_SERIAL}=="Samsung_SSD_870_EVO_1TB_S1234", ATTR{queue/scheduler}="kyber", ATTR{queue/read_ahead_kb}="512"
```

#### Try it yourself

Which scheduler each drive uses, the one in brackets is on:

```bash
grep "" /sys/block/*/queue/scheduler
grep "" /sys/block/*/queue/read_ahead_kb
```

Change one now, it's back to normal after a reboot (a udev rule is what keeps it):

```bash
echo kyber | sudo tee /sys/block/sda/queue/scheduler
echo 256 | sudo tee /sys/block/sda/queue/read_ahead_kb
```

A drive's serial, what my rules match on:

```bash
udevadm info --query=property --name=/dev/sda | grep ID_SERIAL=
```

---

[🏠 Wiki home](Home.md) · [⬆ Top](#top)
