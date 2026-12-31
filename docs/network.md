<a id="top"></a>

# 🌐 Network

[🏠 Wiki home](Home.md) · [⬅ README](../README.md) · Jump to: [Fedora](#-on-fedora) · [AerynOS](#-on-aerynos)

What your connection uses right now, and switches for faster TCP (BBR), bigger buffers, CAKE on Wi-Fi and wired, Wi-Fi power saving off and IPv6 off. Drop network shares before the network goes, so logout and shutdown don't hang on an sshfs, samba or nfs share. Every switch says what it does.

## 🔎 DNS
Pick Quad9, Cloudflare, AdGuard, Control D or DNS4EU, over IPv4, IPv6 or both, encrypted if systemd-resolved is running. Test them all times each one from your own line. Auto checks every 5 to 60 minutes and moves you when yours stops answering or another of the same kind is much faster. Put it back gives you your old settings.

Names your router hands out stop working while it's on. On a VPN some lookups may go around it. Hit Put it back if a hotel Wi-Fi login page won't open.

Where resolved isn't running (AerynOS out of the box) it sets the servers through NetworkManager, without encryption.

## 🌐 About CAKE and bufferbloat
CAKE on your PC keeps the flows it sends fair, so one big upload doesn't make calls lag. It's unlimited, it never caps your speed. The real fix for lag while downloading is SQM on the router, CAKE set to your real internet speed, if your router has it. A speed cap on the PC itself also slows your LAN and NAS copies, so I don't put one there.

CAKE is wired only. Wi-Fi already queues fairly by itself ([mac80211 takes no queue](https://github.com/torvalds/linux/blob/master/net/mac80211/iface.c), `IFF_NO_QUEUE`), so an unlimited CAKE on top does nothing. The package pulls in [iw](https://wireless.docs.kernel.org/en/latest/en/users/documentation/iw.html), the tab needs it to read Wi-Fi power saving.

## 🎩 On Fedora

### 🌐 Network: BBR, CAKE and NetworkManager
| Source | What I used it for |
|---|---|
| [Kernel: IP sysctl](https://docs.kernel.org/networking/ip-sysctl.html) | `tcp_congestion_control`, buffers, ECN, MTU probing, IPv6 off |
| [BBR](https://github.com/google/bbr) | What BBR does differently |
| [tc-cake](https://man7.org/linux/man-pages/man8/tc-cake.8.html) | Every CAKE option I use |
| [Bufferbloat: CAKE](https://www.bufferbloat.net/projects/codel/wiki/Cake/) | Why it exists, and why the real fix is on the router |
| [Arch Wiki: Advanced traffic control](https://wiki.archlinux.org/title/Advanced_traffic_control) | `tc` and qdiscs in plain words |
| [NetworkManager dispatcher](https://networkmanager.dev/docs/api/latest/NetworkManager-dispatcher.html) | Running CAKE each time a connection comes up |
| [nmcli settings](https://networkmanager.dev/docs/api/latest/nm-settings-nmcli.html) | `wifi.powersave` and its values |
| [NetworkManager-dispatcher(8), pre-down](https://man.archlinux.org/man/NetworkManager-dispatcher.8) | NM waits for pre-down.d scripts before it takes the link down, so the shares go first. Not sent when the wifi just drops |
| [systemd.automount(5)](https://man.archlinux.org/man/systemd.automount.5) | Stopping the automount with its mount so nothing remounts it |
| [sshfs(1)](https://man.archlinux.org/man/sshfs.1) | No timeouts by default, ssh options go in with -o. A lazy umount doesn't free reads already stuck |
| [ssh_config(5)](https://man.openbsd.org/ssh_config) | `ConnectTimeout`, `ServerAliveInterval`, `ServerAliveCountMax` |
| [Arch forum: plasmashell stop job 40s](https://bbs.archlinux.org/viewtopic.php?id=305159) | The "stop job is running for user 1000" hang |

The dispatcher script puts CAKE on a connection when it comes up. Unlimited, so it keeps flows fair and never caps your speed:

```bash
/usr/sbin/tc qdisc replace dev "$IFACE" root cake unlimited diffserv3 \
    triple-isolate rtt 25ms noatm overhead 38 split-gso
```

#### Try it yourself

```bash
sysctl net.ipv4.tcp_congestion_control     # bbr or cubic
tc qdisc show                              # cake, fq or fq_codel on each card
nmcli -f GENERAL.DEVICE,GENERAL.TYPE device show   # your network cards
iw dev wlp3s0 get power_save               # Wi-Fi power saving on or off
```

Swap your Wi-Fi card's name in for `wlp3s0`, `ip link` lists them.

Drop network shares: a pre-down dispatcher script aborts sshfs, stops the automounts and their mounts, and lazy drops whatever's left while the network's still up. Up starts the same automounts again. It does nothing if another card is still connected. sshfs lines in fstab get `ConnectTimeout=3,ServerAliveInterval=3,ServerAliveCountMax=2`, so a wifi that just drops gives up in about 6s.

```bash
journalctl -t linuxtweaks-netmounts        # what it dropped and put back
findmnt --fstab -t sshfs,fuse.sshfs,cifs,smb3,nfs,nfs4   # the shares it looks after
```

## 🪨 On AerynOS

### 📡 Drop network shares before the network goes (2 Nov)
Network tab switch, same on Fedora and Solus. Checked on the AerynOS desktop (NetworkManager 1.58.1-20, systemd 261):

- `NetworkManager-dispatcher.service` is on. 97-default.preset enables it, it sorts before 99-default-disable's `disable *`
- NM reads `/etc/NetworkManager/dispatcher.d/pre-down.d/`, `/usr/lib/NetworkManager/dispatcher.d/pre-down.d/` ships empty. My hand made hook there survived a moss sync
- recipes networkmanager/stone.yaml has no dispatcher option
- plasma-plasmashell.service ships `TimeoutSec=40sec`, that's the 40s hang (Quick reboot already handles it)

| Source | What it says |
|---|---|
| [NetworkManager-dispatcher(8)](https://man.archlinux.org/man/NetworkManager-dispatcher.8) | pre-down waits for the scripts, root owned, not group/world writable. Not sent on a forced drop |
| [sshfs(1)](https://man.archlinux.org/man/sshfs.1) | No timeouts by default, lazy umount doesn't free stuck reads |
| [plasma-plasmashell.service.in](https://invent.kde.org/plasma/plasma-workspace/-/raw/master/shell/plasma-plasmashell.service.in) | `TimeoutSec=40sec` |

### 📡 Samba share that shows up on the lan
Not a LinuxTweaks thing either, my own box. aeryn's samba is a client only out of the box: no smb/nmb units, the built in smb.conf wants cups that isn't built, and avahi only put out kdeconnect, so nothing could see the pc. My script adds its own smb.conf in /etc/samba, its own units, an avahi advert and wsdd for windows.

| Source | What I took from it |
|---|---|
| [aerynOS samba recipe](https://github.com/aerynOS/recipes/tree/main/s/samba) | Config path is /usr/share/defaults/samba, no cups, no units, so the units pass `--configfile` |
| [aerynOS/recipes#640](https://github.com/aerynOS/recipes/pull/640) | Units dropped on purpose |
| [aerynOS/recipes#634](https://github.com/aerynOS/recipes/issues/634) | Still open, stock smb.conf breaks testparm without cups |
| [aerynOS avahi recipe](https://github.com/aerynOS/recipes/tree/main/a/avahi) | Stateless patch only falls back for the .conf, services only read from /etc/avahi/services |
| [smb.conf(5)](https://www.samba.org/samba/docs/current/man-html/smb.conf.5.html) | netbios name 15 chars max, map to guest never, printing options |
| [smbd(8)](https://www.samba.org/samba/docs/current/man-html/smbd.8.html) | `--foreground --no-process-group` for systemd, `--configfile` |
| [samba smb.service.in](https://raw.githubusercontent.com/samba-team/samba/master/packaging/systemd/smb.service.in) | Upstream unit, Type=notify, copied the shape |
| [avahi.service(5)](https://linux.die.net/man/5/avahi.service) | Format of the _smb._tcp advert |
| [wsdd v0.9](https://github.com/christgau/wsdd) | Windows 10/11 network view, pinned to v0.9 with a sha256 |
| [wsdd.service](https://raw.githubusercontent.com/christgau/wsdd/master/etc/systemd/wsdd.service) | DynamicUser, chroot to /run/wsdd |
| [resolved.conf(5)](https://www.freedesktop.org/software/systemd/man/latest/resolved.conf.html) | `MulticastDNS=resolve`, resolved still looks up .local but leaves answering to avahi |
| [hostnamectl(1)](https://www.freedesktop.org/software/systemd/man/latest/hostnamectl.html) and [hostname(5)](https://www.freedesktop.org/software/systemd/man/latest/hostname.html) | Static name lower case, pretty name keeps the caps |
| [net(8)](https://www.samba.org/samba/docs/current/man-html/net.8.html) | `net usershare add/delete`, what dolphin's right click share runs |
| [Dolphin service menus](https://develop.kde.org/docs/apps/dolphin/service-menus/) | ~/.local/share/kio/servicemenus, executable, inode/directory |
| [nm-settings-nmcli(5)](https://networkmanager.dev/docs/api/latest/nm-settings-nmcli.html) and [keyfile](https://networkmanager.dev/docs/api/latest/nm-settings-keyfile.html) | Empty permissions = every user, psk-flags 0 = NM keeps the password, so logging out doesn't drop the wifi |
| [NetworkManager-dispatcher(8)](https://networkmanager.dev/docs/api/latest/NetworkManager-dispatcher.html) | NM waits for pre-down scripts, so the shares drop while the wifi's still up |
| [sshfs](https://github.com/libfuse/sshfs/blob/master/sshfs.rst) and [ssh_config ConnectTimeout](https://man.openbsd.org/ssh_config#ConnectTimeout) | ssh options pass through -o, ConnectTimeout=5 so a reconnect with no network gives up quick |

---

[🏠 Wiki home](Home.md) · [⬆ Top](#top)
