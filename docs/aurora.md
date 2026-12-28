<a id="top"></a>

# 🌅 Aurora and Bluefin

[🏠 Wiki home](Home.md) · [⬅ README](../README.md)

**Same app as the others. Here's what's different and what I read.**

On these the whole system comes as one image and you can't write to it, so LinuxTweaks does things their way.

## 🔧 What's different

- **Updates** checks the image, your Flatpaks and brew. *Update all* runs the updater that already comes with it. A new image kicks in after a reboot.
- **Roll back** boots the one you had before.
- **Kernels** shows your images. Pin one to keep it.
- **GPU** has no driver install, the driver's already in the image.
- **Extras → package list** saves your brew programs, Flatpaks and anything you added to the image.

## 📥 Installing

Run the [one line](../README.md#installation). If something it needs is missing, it adds it, asks you to reboot and you run the line again. A new version is the same line again. **About → Uninstall…** takes it off.

Bluefin LTS isn't covered. Bluefin hasn't been tried on a real box yet, and a few spots in the app still say Aurora. The same build and the same one line also take Fedora Silverblue, Kinoite and COSMIC Atomic, none of those tried on a real box yet.

## ❄️ Nix

**Install Nix** on the Nix tab does it all and asks for your password. It needs one reboot the first time. Heads up, Aurora doesn't support a real `/nix`, so a future update could break it.

To take it off, then reboot:

```bash
bash ~/.local/share/linuxtweaks-aurora/lib/nix-setup.sh --undo
```

## 📏 The rules I follow

- Never write into the image.
- Only add to the image what it can't work without. Everything else comes from brew or Flatpak.
- Anything that runs as root is owned by root, never sat in your home folder.

## 📚 What I read

| Source | What I used it for |
|---|---|
| [Universal Blue Aurora](https://github.com/ublue-os/aurora) | what's in the image |
| [ostree-prepare-root](https://ostreedev.github.io/ostree/man/ostree-prepare-root.html) | the writable `/` for Nix |
| [Nix on Silverblue](https://gist.github.com/queeup/1666bc0a5558464817494037d612f094) | the order of the steps |
| [nix-installer issue 1596](https://github.com/DeterminateSystems/nix-installer/issues/1596) | what breaks on Universal Blue |
| [NixOS nix-installer](https://github.com/NixOS/nix-installer) | installing Nix |
| [Homebrew manpage](https://docs.brew.sh/Manpage) | the package list |

---

[🏠 Wiki home](Home.md) · [⬆ Top](#top)
