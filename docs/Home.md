<a id="top"></a>

# 📖 LinuxTweaks wiki

[⬅ Back to the README](../README.md)

One page per tab. Each one says what it does, what's different on Fedora, Solus and AerynOS, and what I read and leaned on to build it. The **Try it yourself** boxes are short, safe commands you can paste into a terminal to see the same thing yourself.

## The tabs

They're the menu down the left side of the window, one card per group. Updates and Health are on top, the rest sit under System, Hardware and Software.

**✨ Recommended** at the top looks at your RAM, CPU and games and lists what I'd change, old value next to the new one. You untick what you don't want. It runs the same things as the switches in the tabs and saves your old values first, so **Undo** works later too. On Solus and AerynOS there's no full preemption row, and the scheduler is left alone when it's the distro's own.

- [🫟 Updates](updates.md)
- [💽 Drives](drives.md)
- [🧠 Memory](memory.md)
- [🌐 Network](network.md)
- [🐧 Kernels](kernels.md)
- [🎮 GPU](gpu.md)
- [📦 Boxes](boxes.md)
- [❄️ Nix](nix.md)
- [🧩 Extras](extras.md)
- [🩺 Health](health.md)

## More

- [📊 Usage sharing](usage-sharing.md)
- [⚙️ Under the hood](under-the-hood.md)
- [🛠️ Troubleshooting](troubleshooting.md)

## Each distro's own stuff

Packaging, signing, the rules each one has and the odd things it does its own way.

- [🎩 Fedora](fedora.md)
- [🌀 Solus](solus.md)
- [🪨 AerynOS](aerynos.md)
- [🌅 Aurora and Bluefin](aurora.md)

## Installing

It's on the front page: [Installation](../README.md#installation).

## The rules I follow
- **Fedora:** the [Fedora Packaging Guidelines](https://docs.fedoraproject.org/en-US/packaging-guidelines/). NVIDIA drivers and full codecs aren't part of Fedora, they come from a third party repo, and I only ever use **one**: [Negativo17](https://negativo17.org/nvidia-driver/) or [RPM Fusion](https://rpmfusion.org/Configuration), never both. They ship the same things under different names. Never NVIDIA's `.run` installer.
- **Solus:** the [Solus packaging docs](https://help.getsol.us/docs/packaging/) and [packaging practices](https://help.getsol.us/docs/packaging/packaging-practices). Drivers come from the Solus repo, the way the [Solus NVIDIA guide](https://help.getsol.us/docs/user/hardware/nvidia-gpu-drivers) says. Apps from outside go through Flatpak, as [Solus recommends](https://help.getsol.us/docs/user/software/third-party/). No Fedora repos, no extra package managers.
- **AerynOS:** the [AerynOS packaging docs](https://aerynos.com/packaging/), `release` up by 1 on every build that goes out. `/usr` is the OS and `/etc` is yours, the [stateless way](https://aerynos.com/aerynos/philosophy/). Every change goes through moss so it's a [state you can go back to](https://aerynos.com/users/system-management/moss-state-management/), and every remove does a dry run first. It stays my own signed stone, not a recipe in the AerynOS repo.

If something here helped you too, the people who wrote it deserve the thanks.

---

[⬅ Back to the README](../README.md) · [⬆ Top](#top)
