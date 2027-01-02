Name:           linuxtweaks-updater
Version:        9.1.14
Release:        1%{?dist}
Summary:       🛡️ Tolga's personal System tray for 📦 dnf/flatpak updates
License:        GPL-3.0-or-later
URL:            https://github.com/tolgaerok/linuxtweaks

Source0:        linuxtweaks-updater-%{version}.tar.gz

BuildArch:      noarch
# this is needed for the check section: py_compile, bash -n, desktop-file-validate
BuildRequires:  python3
BuildRequires:  bash
BuildRequires:  desktop-file-utils
BuildRequires:  systemd-rpm-macros
Requires:       python3 >= 3.8
# dnf5 only, needs-restarting is a dnf5 thing
Requires:       dnf5
Requires:       bash
# for the tray (PyQt5 > on my main deskop, G4, it was only pip-installed, so a fresh system had none)
Requires:       python3dist(pyqt5)
# the tray menu icons are SVGs, Qt needs its svg image plugin to load them
Requires:       qt5-qtsvg
# i use notify-send for the popups
Requires:       /usr/bin/notify-send
# "Run LinuxTweaks Updater" opens the upgrade in konsole, so make sure konsole is available
Requires:       konsole
# anything that needs restarting, like, lib/reboot_state.sh + lib/restart_services.sh make sure these are present
Requires:       dnf5-command(needs-restarting)
# pgrep/pkill: the launcher's already-running check, tray restart after upgrade
Requires:       procps-ng
# the install window's password box
Requires:       polkit
# the font for the live output and logs
Requires:       fira-code-fonts
# the Disk space tab
Requires:       duf
# Browser in RAM (Memory tab): rsync copies the profile to ram and back
Requires:       /usr/bin/rsync
# the network tab reads wi-fi power saving with it
Requires:       iw
# the Network tab's DNS card
Requires:       /usr/bin/nmcli
# drive health on the Health tab
Requires:       udisks2
# the Traffic tab. not in fedora, only terra has it, so weak: there when you've got terra
Recommends:     bandwhich
# what my install/uninstall scripts need while they run
Requires(post):  systemd
Requires(post):  coreutils
Requires(post):  util-linux
Requires(preun): systemd
Requires(preun): procps-ng
Requires(preun): bash
Requires(postun): systemd
Recommends:     flatpak
# Renamed from linuxtweaks-dnf-updater in 7.2.0: replace it on upgrade, thps is cool
Obsoletes:      linuxtweaks-dnf-updater < 7.2.0
Provides:       linuxtweaks-dnf-updater = %{version}-%{release}
# Replaces my old LinuxTweaks 6.x tray app (package "linuxtweaks"): a normal
# dnf upgrade swaps it over, and "dnf install linuxtweaks" gets this instead
Obsoletes:      linuxtweaks < 7.0
Provides:       linuxtweaks = %{version}-%{release}
# LinuxTweaks-IO is the Drives tab now: an upgrade removes it (its own
# cleanup runs, the udev rule with your picks stays) and "dnf install
# linuxtweaks-io" gets this instead
Obsoletes:      linuxtweaks-io < 2.0
Provides:       linuxtweaks-io = %{version}-%{release}

%description
🫟 LinuxTweaks %{version} > My personal Fedora system update manager <

I wanted a single tool to handle everything: DNF packages, Flatpak apps,
firmware updates ... all in one place, all from the system tray. No more
hunting through different update tools. No more QTimer breaking after
suspend. Just set an interval and let it work.

Built for KDE Plasma on Fedora with PyQt5, systemd timers that actually
survive suspend/resume, and real-time update detection showing exactly
what needs updating. One-click upgrade or dry-run to see what would change.

Configure it once, forget about it. Designed and built for my Hamilton Hill,
Western Australia Fedora setup, but works great on any Fedora system.

 👁️‍🗨️ Created by: Tolga Erok
 📧 Email:      kingtolga@gmail.com
 📡 GitHub:     https://github.com/tolgaerok/linuxtweaks

# ---------------------------------------------------------------------------
# prep
# ---------------------------------------------------------------------------
%prep
%autosetup -n %{name}-%{version}

# ---------------------------------------------------------------------------
# build: nothing to compile
# ---------------------------------------------------------------------------
%build

# ---------------------------------------------------------------------------
# install
# ---------------------------------------------------------------------------
# noarch: app files go in /usr/lib/<name>, never the libdir macro (lib64 on arched builds)
%install
_app=%{buildroot}%{_prefix}/lib/%{name}

# --- commands ---------------------------------------------------------------
install -Dm755 -t %{buildroot}%{_bindir} usr/bin/%{name} usr/bin/%{name}-check usr/bin/%{name}-upgrade

# --- app: shell libs, tray, cleanup -----------------------------------------
install -Dm755 -t "$_app"/lib lib/*.sh
install -Dm644 -t "$_app"/tray tray/*.py tray/%{name}-icon.png
# the tray menu's own Nord icons
install -Dm644 -t "$_app"/tray/icons tray/icons/*.svg
chmod 755 "$_app"/tray/tray.py
install -Dm755 -t "$_app"/bin bin/cleanup.sh bin/restart-tray.sh bin/%{name}-upgrade-helper bin/%{name}-set-scheduler bin/%{name}-memtune bin/%{name}-kernels bin/%{name}-journal bin/%{name}-tweaks bin/%{name}-gpu bin/%{name}-pty bin/%{name}-wps-mask bin/%{name}-self-update bin/%{name}-autoremove bin/%{name}-dns
# the install window's root part and the polkit rule that asks for it in plain words
install -Dm644 -t %{buildroot}%{_datadir}/polkit-1/actions usr/share/polkit-1/actions/org.linuxtweaks.updater.policy
# my signing key, so Check for LinuxTweaks updates can check a download from GitHub
install -Dm644 -t %{buildroot}%{_datadir}/%{name} usr/share/%{name}/RPM-GPG-KEY-linuxtweaks
# colour emoji for the icons. Fedora's Noto Color Emoji is COLRv1, Qt5 draws it blank
install -Dm644 -t %{buildroot}%{_datadir}/%{name}/fonts usr/share/%{name}/fonts/linuxtweaks-emoji.ttf usr/share/%{name}/fonts/OFL.txt
# the chime when updates finish, stairs by Stefan Mertens, CC0 (Zulip)
install -Dm644 -t %{buildroot}%{_datadir}/%{name}/sounds usr/share/%{name}/sounds/stairs.ogg

# --- desktop entries --------------------------------------------------------
install -Dm644 -t %{buildroot}%{_datadir}/applications etc/xdg/applications/%{name}.desktop
install -Dm644 -t %{buildroot}%{_sysconfdir}/xdg/autostart etc/xdg/autostart/%{name}-tray.desktop

# --- systemd user units -----------------------------------------------------
install -Dm644 -t %{buildroot}%{_userunitdir} usr/lib/systemd/user/%{name}-*

# --- weekly maintenance, a system timer (runs as root, no sudo) -------------
install -Dm644 -t %{buildroot}%{_unitdir} usr/lib/systemd/system/%{name}-maintenance.*
# the Traffic tab's live bandwhich, root, and the polkit rule that starts and stops it with no password
install -Dm644 -t %{buildroot}%{_unitdir} "usr/lib/systemd/system/%{name}-traffic@.service"
install -Dm644 -t %{buildroot}%{_datadir}/polkit-1/rules.d usr/share/polkit-1/rules.d/50-%{name}.rules

# --- /var/lib: linger list + last maintenance result ----------------------
install -dm755 %{buildroot}%{_sharedstatedir}/%{name}
touch %{buildroot}%{_sharedstatedir}/%{name}/linger-users
touch %{buildroot}%{_sharedstatedir}/%{name}/maintenance-last

# --- icons (sized copies made by build_new.sh) ------------------------------
for _icon in icons/*/%{name}.png; do
	_size=$(basename "$(dirname "$_icon")")
	install -Dm644 "$_icon" %{buildroot}%{_datadir}/icons/hicolor/"$_size"/apps/%{name}.png
done

# ---------------------------------------------------------------------------
# check
# ---------------------------------------------------------------------------
%check
python3 -m py_compile tray/*.py
# learnt the hard way as one file per bash -n: extra files are just arguments to the first
for f in lib/*.sh bin/*.sh; do bash -n "$f"; done
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop
desktop-file-validate %{buildroot}%{_sysconfdir}/xdg/autostart/%{name}-tray.desktop

# ---------------------------------------------------------------------------
# post
# ---------------------------------------------------------------------------
# Icon cache + desktop database refresh: handled by Fedora's file triggers as per fedora or RHEL way
%post
# real users only, not every folder in /home
getent passwd | while IFS=: read -r user _ uid _ _ user_home _; do
	[ "$uid" -ge 1000 ] 2>/dev/null && [ "$uid" -lt 60000 ] && [ -d "$user_home" ] || continue
	group=$(id -gn "$user" 2>/dev/null) || continue

	# renamed from dnf-updater in 7.2.0, bring the old settings over
	old_state="$user_home/.local/state/dnf-updater"
	if [ -d "$old_state" ] && [ ! -e "$user_home/.local/state/%{name}" ]; then
		mv "$old_state" "$user_home/.local/state/%{name}" 2>/dev/null || true
	fi
	# enable links of the old units point at files that no longer exist
	rm -f "$user_home"/.config/systemd/user/*.wants/dnf-updater-* 2>/dev/null || true
	# same for my old LinuxTweaks 6.x app (exact names, a glob hits my own units)
	for u in linuxtweaks.timer linuxtweaks.service linuxtweaks-autostart.service; do
		rm -f "$user_home"/.config/systemd/user/*.wants/"$u" 2>/dev/null || true
	done
	rm -f "$user_home/.config/autostart/dnf-updater-tray.desktop" 2>/dev/null || true

	# maintenance was a user timer before 7.4.0. was it on? keep it on
	for l in "$user_home"/.config/systemd/user/*.wants/%{name}-maintenance.timer; do
		[ -e "$l" ] || [ -L "$l" ] || continue
		rm -f "$l" 2>/dev/null || true
		touch %{_sharedstatedir}/%{name}/.maintenance-was-on 2>/dev/null || true
	done

	# older versions left these owned by root, give them back
	for d in .local .local/state .local/state/%{name}; do
		if [ -d "$user_home/$d" ] && [ "$(stat -c %%u "$user_home/$d")" = 0 ]; then
			chown "$user:$group" "$user_home/$d" 2>/dev/null || true
		fi
	done
	# made as the user, so it's never owned by root
	runuser -u "$user" -- sh -c 'umask 077; mkdir -p "$1"' _ "$user_home/.local/state/%{name}" 2>/dev/null || true
done

# I used to switch lingering on for every user so the timers kept going.
# maintenance has been a system timer since 7.4.0 and the check only matters
# while you're logged in, so it kept a systemd running all day for every
# account on the box, and ran the check for people who weren't there.
# off again, only for the ones I switched on (linger-users), same as cleanup.sh
if [ -f %{_sharedstatedir}/%{name}/linger-users ]; then
	while IFS= read -r user; do
		[ -n "$user" ] && loginctl disable-linger "$user" 2>/dev/null || :
	done <%{_sharedstatedir}/%{name}/linger-users
	rm -f %{_sharedstatedir}/%{name}/linger-users
fi

# maintenance is off on a fresh install, on if it was on before
%systemd_post %{name}-maintenance.timer
if [ -e %{_sharedstatedir}/%{name}/.maintenance-was-on ]; then
	systemctl enable --now %{name}-maintenance.timer >/dev/null 2>&1 || :
	rm -f %{_sharedstatedir}/%{name}/.maintenance-was-on
fi

# the GPU tab's egl-wayland 1 switch had a file in /etc that never hid
# wayland2, move anyone who had it on over to the way that works
%{_prefix}/lib/%{name}/bin/linuxtweaks-updater-gpu egl refresh >/dev/null 2>&1 || :

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m'

echo -e "${CYAN}"
echo "▗▖  🫟  ▄▄▄▄  █  ▐▌▄   ▄ ▗▄▄▄▖▄   ▄ ▗▞▀▚▖▗▞▀▜▌█  ▄  ▄▄▄ "
echo "▐▌   ▄ █   █ ▀▄▄▞▘ ▀▄▀    █  █ ▄ █ ▐▛▀▀▘▝▚▄▟▌█▄▀  ▀▄▄  "
echo "▐▌   █ █   █      ▄▀ ▀▄   █  █▄█▄█ ▝▚▄▄▖     █ ▀▄ ▄▄▄▀ "
echo "▐▙▄▄▖█                    █                  █  █      "
echo -e "${NC}"
echo ""
echo ""
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}🫟  LinuxTweaks Updater ${NC} ${BLUE}%{version}${NC} ${GREEN}installed!${NC}  🫟"
echo ""
echo -e "${BLUE} 👁️ Created by: Tolga Erok${NC}"
echo -e "${BLUE} 📧 Email:      kingtolga@gmail.com${NC}"
echo -e "${BLUE} 📡 GitHub:     https://github.com/tolgaerok/linuxtweaks${NC}"
echo ""
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
echo -e "${YELLOW}✓ Default Timer runs every 30 minutes${NC}"
echo -e "${YELLOW}✓ Autostart on login${NC}"
echo ""
echo -e "${GREEN}😎 👉 Run: linuxtweaks-updater${NC}"
echo ""

# ---------------------------------------------------------------------------
# posttrans
# ---------------------------------------------------------------------------
# stop the old user maintenance timer in logged in sessions (pre 7.4.0)
%posttrans
# old scheduler lines failed every boot on a kernel without that scheduler (adios on stock fedora).
# give them the grep so they only set it when the kernel has it
r=/etc/udev/rules.d/99-linuxtweaks-io-schedulers.rules
if [ -f "$r" ] && grep -q 'ATTR{queue/scheduler}' "$r" && ! grep -q 'PROGRAM=="/usr/bin/grep' "$r"; then
	sed -i -E 's#, ATTR\{queue/scheduler\}="([a-z][a-z0-9-]*)"#, PROGRAM=="/usr/bin/grep -qw \1 /sys/block/%%k/queue/scheduler", ATTR{queue/scheduler}="\1"#' "$r"
	udevadm control --reload >/dev/null 2>&1 || :
fi
# the grep skips the whole line, so the read-ahead went with it when the kernel
# didn't have the scheduler. give the read-ahead its own line
if [ -f "$r" ] && grep -q 'PROGRAM==.*ATTR{queue/read_ahead_kb}' "$r"; then
	sed -i -E 's#^(.*), (PROGRAM==.*), (ATTR\{queue/read_ahead_kb\}="[0-9]+")$#\1, \2\n\1, \3#' "$r"
	udevadm control --reload >/dev/null 2>&1 || :
fi
for run in /run/user/[0-9]*; do
	user=$(id -nu "${run##*/}" 2>/dev/null) || continue
	timeout 10 systemctl --user -M "$user@" stop %{name}-maintenance.timer >/dev/null 2>&1
	timeout 10 systemctl --user -M "$user@" daemon-reload >/dev/null 2>&1
	timeout 10 systemctl --user -M "$user@" reset-failed >/dev/null 2>&1
	# Browser in RAM: the running watcher and timer onto the new code straight
	# away. try-restart only touches the ones already running
	timeout 10 systemctl --user -M "$user@" try-restart 'linuxtweaks-updater-browser-ram-watch@*.service' \
		'linuxtweaks-updater-browser-ram-save@*.timer' >/dev/null 2>&1
done
# my old Tailscale dnf repo is done, updates only come from my GitHub now
# (10 Nov). a stale one there hid new versions, a dead one makes dnf fail.
# only my own file, only when it points at my server, kept as .old so
# dnf doesn't read it. here in posttrans, so dnf is finished with it
for f in /etc/yum.repos.d/linuxtweaks.repo /etc/yum.repos.d/linuxtweaks-io.repo; do
	if [ -f "$f" ] && grep -q '100\.83\.30\.114' "$f"; then
		mv -f "$f" "$f.old" 2>/dev/null || :
	fi
done
# restart running trays into the new version straight away
%{_prefix}/lib/%{name}/bin/restart-tray.sh || :

# a driver update adds or drops egl platform jsons, redo the egl-wayland 1
# links if that switch is on (rpm-scriptlets(7), file triggers)
%transfiletriggerin -- %{_datadir}/egl/egl_external_platform.d
[ -x %{_prefix}/lib/%{name}/bin/linuxtweaks-updater-gpu ] && %{_prefix}/lib/%{name}/bin/linuxtweaks-updater-gpu egl refresh >/dev/null 2>&1 || :
%transfiletriggerpostun -- %{_datadir}/egl/egl_external_platform.d
[ -x %{_prefix}/lib/%{name}/bin/linuxtweaks-updater-gpu ] && %{_prefix}/lib/%{name}/bin/linuxtweaks-updater-gpu egl refresh >/dev/null 2>&1 || :

# ---------------------------------------------------------------------------
# files
# ---------------------------------------------------------------------------
%files
%license LICENSE
%{_bindir}/%{name}
%{_bindir}/%{name}-check
%{_bindir}/%{name}-upgrade
%{_prefix}/lib/%{name}/
%{_datadir}/applications/%{name}.desktop
%config(noreplace) %{_sysconfdir}/xdg/autostart/%{name}-tray.desktop
%{_userunitdir}/%{name}-*
%{_unitdir}/%{name}-maintenance.service
%{_unitdir}/%{name}-maintenance.timer
%{_unitdir}/%{name}-traffic@.service
%{_datadir}/polkit-1/rules.d/50-%{name}.rules
%{_datadir}/icons/hicolor/*/apps/%{name}.png
%{_datadir}/polkit-1/actions/org.linuxtweaks.updater.policy
%{_datadir}/%{name}/
%dir %{_sharedstatedir}/%{name}
%ghost %attr(0644, root, root) %{_sharedstatedir}/%{name}/linger-users
%ghost %attr(0644, root, root) %{_sharedstatedir}/%{name}/maintenance-last

# ---------------------------------------------------------------------------
# preun
# ---------------------------------------------------------------------------
# $1 = how many copies are left after this: 0 = real uninstall, 1+ = upgrade.
# brother, upgrades must never clean up, that used to wipe everyone's settings.
# preun runs while my files are still there, so cleanup.sh can still run.
# cleanup.sh does it all: stops and disables the timers for every user, bins
# settings, state, cache, temp files, and lingering if I switched it on
%preun
%systemd_preun %{name}-maintenance.timer %{name}-maintenance.service
if [ "$1" -eq 0 ]; then
	%{_prefix}/lib/%{name}/bin/cleanup.sh || :
fi

# ---------------------------------------------------------------------------
# postun
# ---------------------------------------------------------------------------
# everything's already cleaned in preun, this just says goodbye
%postun
%systemd_postun %{name}-maintenance.timer
if [ "$1" -eq 0 ]; then
	CYAN='\033[0;36m'
	BLUE='\033[0;34m'
	NC='\033[0m'
	YELLOW='\033[1;33m'
	RED='\033[0;31m'

	echo -e "${CYAN}"
	echo "▗▖  🫟  ▄▄▄▄  █  ▐▌▄   ▄ ▗▄▄▄▖▄   ▄ ▗▞▀▚▖▗▞▀▜▌█  ▄  ▄▄▄ "
	echo "▐▌   ▄ █   █ ▀▄▄▞▘ ▀▄▀    █  █ ▄ █ ▐▛▀▀▘▝▚▄▟▌█▄▀  ▀▄▄  "
	echo "▐▌   █ █   █      ▄▀ ▀▄   █  █▄█▄█ ▝▚▄▄▖     █ ▀▄ ▄▄▄▀ "
	echo "▐▙▄▄▖█                    █                  █  █      "
	echo -e "${NC}"
	echo ""
	echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
	echo -e "${YELLOW}🫟  LinuxTweaks Updater ${RED}REMOVED${NC} Thanks for using it!  🫟 ${NC}"
	echo ""
	echo -e "${BLUE} 👁️ Created by: Tolga Erok${NC}"
	echo -e "${BLUE} 📧 Email:      kingtolga@gmail.com${NC}"
	echo -e "${BLUE} 📡 GitHub:     https://github.com/tolgaerok/linuxtweaks${NC}"
	echo ""
	echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
	echo ""
fi

%changelog
* Sat Jan 02 2027 Tolga Erok <kingtolga@gmail.com> - 9.1.14-1
- drive cards say which OS is on each drive
- tags for the one you're running and the one that boots first

* Thu Dec 31 2026 Tolga Erok <kingtolga@gmail.com> - 9.1.13-1
- Health shows your drives now, so you know before one carks it
- Memory card goes orange when stuff's stuck waiting on RAM

* Thu Dec 31 2026 Tolga Erok <kingtolga@gmail.com> - 9.1.12-1
- turning IPv6 back on reconnects by itself

* Thu Dec 31 2026 Tolga Erok <kingtolga@gmail.com> - 9.1.11-1
- IPv6 on the DNS card and Turn IPv6 off now work together

* Thu Dec 31 2026 Tolga Erok <kingtolga@gmail.com> - 9.1.10-1
- DNS picker on the Network tab
- test them all finds the quickest from your line
- auto keeps you on a good one, put it back undoes it

* Thu Dec 31 2026 Tolga Erok <kingtolga@gmail.com> - 9.1.9-1
- DNS picker on the Network tab
- test them all finds the quickest from your line
- auto keeps you on a good one, put it back undoes it

* Thu Dec 31 2026 Tolga Erok <kingtolga@gmail.com> - 9.1.8-1
- Green dot shows where the download's up to, no more hole

* Thu Dec 31 2026 Tolga Erok <kingtolga@gmail.com> - 9.1.7-1
- boxes tab finds distrobox 2.0 again

* Tue Dec 29 2026 Tolga Erok <kingtolga@gmail.com> - 9.1.6-1
- new </> next to the switches, see what it'll run before you flick it
- the real script's in there too, copy it if you like

* Tue Dec 29 2026 Tolga Erok <kingtolga@gmail.com> - 9.1.5-1
- CAKE is wired only now, flick it off and on once
- Wi-Fi power saving shows on or off again

* Mon Dec 28 2026 Tolga Erok <kingtolga@gmail.com> - 9.1.4-1
- updates card has a line each now, dots while it checks, then green or red

* Tue Dec 22 2026 Tolga Erok <kingtolga@gmail.com> - 9.1.3-1
- every tab has the new tighter look now, long notes sit behind a little i
- ✨ Recommended button checks your pc, shows what I'd change, undo puts it all back
- health is one line per check now, click it for the rest

* Mon Dec 21 2026 Tolga Erok <kingtolga@gmail.com> - 9.1.2-1
- browser in ram can't lose the profile folder after a kill now

* Sun Dec 20 2026 Tolga Erok <kingtolga@gmail.com> - 9.1.1-1
- import list greys out gpu drivers for a gpu this box doesn't have
- package list now saves your extra repos and import can add them back

* Sat Dec 19 2026 Tolga Erok <kingtolga@gmail.com> - 9.1.0-1
- Extras has new cards for Dolphin search, after suspend, shutting down faster, WordCraft and virt-manager

* Fri Dec 18 2026 Tolga Erok <kingtolga@gmail.com> - 9.0.2-1
- Extras has a package list card now, export what you installed and import it on a new box

* Fri Dec 18 2026 Tolga Erok <kingtolga@gmail.com> - 9.0.1-1
- title and side menu are in cards now

* Wed Dec 16 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.116-1
- new gui design, the tabs are a sidebar on the left now
- Updates and Health on top, the rest grouped under System, Hardware and Software
- update count shows next to Updates in the sidebar
- browser in ram waits a minute after wake before saving

* Sat Dec 12 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.115-1
- wifi cards named wlan0 show up in the Network tab now

* Sat Dec 12 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.114-1
- wifi cards named wlan0 show up in the Network tab now

* Sat Dec 12 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.113-1
- read-ahead sticks now even if the kernel doesn't have your scheduler
- scx card only suggests one you've got

* Fri Dec 11 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.112-1
- scx window shows what it's installing / checking

* Fri Dec 11 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.111-1
- ibus portal failing on KDE doesn't show as a problem now
- scx card can put the scx packages on or back

* Fri Dec 11 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.110-1
- ibus portal failing on KDE isn't called a problem any more
- scx card has a button to install what it needs

* Thu Dec 10 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.109-1
- scx card has a blurb for every scheduler now
- header says Fedora, Nobara, Ultramarine etc on its own
- What's new, Logs and About are clickable badges now

* Wed Dec 09 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.108-1
- cpu scheduler list only shows the ones you've actually got

* Mon Dec 07 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.107-1
- samba sharing card in Extras, one switch and it fixes what's missing
- changed config files: diff, a pick for each and one Apply for the lot

* Mon Dec 07 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.106-1
- samba sharing card in Extras, one switch and it fixes what's missing
- changed config files: diff, a pick for each and one Apply for the lot

* Wed Nov 25 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.105-1
- checks are fast with a big pile of updates too

* Wed Nov 25 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.104-1
- checks finish way quicker now

* Wed Nov 18 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.103-1
- drives tab survives kernel switches, a scheduler the kernel doesn't have gets skipped, no more boot errors
- drives tab says when your pick isn't in this kernel and what it's on instead

* Wed Nov 18 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.102-1
- update window title says what really happened now, it said installed when nothing went in
- gpu tab sees rpm fusion and terra again on fedora 45, the repo files moved

* Tue Nov 17 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.101-1
- Errors card counts a burst as one event now, 148 lines can be 1 line
- network drop or wake from sleep is named and stays green
- orange only when the same error keeps coming back

* Wed Nov 11 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.100-1
- nvidia vram limit on the gpu tab, browsers and chat apps give spare video memory back
- take apps off the list or add whatever's on the gpu right now

* Tue Nov 10 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.99-1
- Browser in RAM can keep the cache in RAM too, and works with flatpak browsers

* Tue Nov 10 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.98-1
- Browser in RAM saves every minute and fixes itself after an update

* Tue Nov 10 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.97-1
- Browser in RAM saves straight away again, no more minute wait

* Tue Nov 10 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.96-1
- Browser in RAM kicks in the second Firefox closes, and at login

* Tue Nov 10 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.95-1
- LinuxTweaks updates come from GitHub only now
- help covers Disk space, Traffic and Browser in RAM

* Tue Nov 10 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.94-1
- Browser in RAM saves in a second now, not 30

* Mon Nov 09 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.93-1
- Firefox can live in RAM now, Memory tab

* Fri Nov 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.92-1
- Traffic tab gets bandwhich for you, one click

* Fri Nov 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.91-1
- new Disk space and live Traffic tabs, from duf and bandwhich

* Mon Nov 02 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.90-1
- network tab can drop shares before the wifi goes, no more hung shutdown
- sshfs gives up in 6s when the wifi drops
- new stuff gets a purple "new" pill

* Sat Oct 31 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.89-1
- laptop BIOS errors at boot don't count as errors any more

* Sat Oct 31 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.88-1
- password box says what it's for now

* Sat Oct 24 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.87-1
- updates popup goes away once you click it

* Sat Oct 24 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.86-1
- little chime when updates finish, switch in Settings

* Fri Oct 23 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.85-1
- reboot doesn't hang 40s on Plasma any more, switch in Settings

* Wed Oct 21 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.84-1
- the usage ask pops up straight after What's new now

* Wed Oct 21 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.83-1
- ticking usage boxes sends them straight away now

* Wed Oct 21 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.82-1
- usage sharing can send rough PC details too, if you tick it
- Settings usage card is smaller and easier to read

* Tue Oct 20 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.81-1
- egl-wayland 1 switch really works now

* Tue Oct 20 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.80-1
- imsettings doesn't show as failed on KDE any more

* Tue Oct 20 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.79-1
- tray menu has its own icons now
- Install updates only shows when there's something to install
- Open LinuxTweaks is Settings now
- menu icons keep their colours now
- menu shows the DNF and Flatpak split

* Tue Oct 20 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.78-1
- Updates tab shows leftovers you can clear, pinned flatpaks too

* Tue Oct 20 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.77-1
- Health shows firmware updates
- Health can stop USB stuff waking the pc
- Health warns when clock sync is off
- old pinned flatpak runtimes get cleaned up too

* Mon Oct 19 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.76-1
- Errors card shows real device names and the count again

* Mon Oct 19 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.75-1
- usage hello keeps your state now, Settings shows it

* Mon Oct 19 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.74-1
- old LinuxTweaks downloads get cleaned up now

* Mon Oct 19 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.73-1
- usage stats catch up straight after an update

* Mon Oct 19 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.72-1
- Clear on Crashes, they stay gone after a reboot
- crash log keeps what you cleared for 90 days
- uninstalled apps don't show on Crashes any more

* Mon Oct 19 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.71-1
- flatpak crashes go grey too once the app's uninstalled

* Mon Oct 19 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.70-1
- crashes show when they happened, uninstalled ones go grey
- undo stays on Health for anything it switched off
- removed login entries can be put back

* Mon Oct 19 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.69-1
- checks the second wifi’s back
- spots updates done in a terminal or Discover
- CPU scheduler card shows them all

* Mon Oct 19 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.68-1
- Health can take KMail out if you never set up mail

* Sun Oct 18 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.67-1
- Health finds stuff doubling up in the background

* Sun Oct 18 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.66-1
- update check skips logged out users
- no more lingering

* Sun Oct 18 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.65-1
- NEW: share anonymous usage once a week if you want, it asks first
- Settings shows exactly what got sent

* Sun Oct 18 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.64-1
- Restarting services: tick which ones, the risky ones say why

* Sun Oct 18 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.63-1
- a new LinuxTweaks shows up within 30 secs now

* Sun Oct 18 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.62-1
- wifi back on checks straight away now
- Install Nix opens a new terminal right in nix-shell

* Sun Oct 18 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.61-1
- wifi off stops the check, checks the second it's back, like Discover

* Sat Oct 17 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.60-1
- wifi off stops the check, checks again the second it's back

* Sat Oct 17 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.59-1
- no internet doesn't say up to date any more, checks again when it's back

* Sat Oct 17 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.58-1
- Memory tab: No freeze when RAM runs out. ram full used to lock my pc up for ages, now the kernel hangs on to what I used in the last second and closes the biggest app instead. stays on after a reboot

* Sat Oct 17 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.57-1
- Memory tab: No freeze when RAM runs out. ram full used to lock my pc up for ages, now the kernel hangs on to what I used in the last second and closes the biggest app instead. stays on after a reboot

* Sat Oct 17 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.56-1
- the tray doesn't crash when it's started with no screen (ssh, sudo, a
  test install). it borrows your desktop's screen, or quits quietly. Health
  counted 5 of those on my pc as crashes
- Health: Fedora's input method starter isn't a failed service on KDE. it
  fails at every login and update on purpose, Restart them couldn't fix it (Alex)
- Health: a program that died for having no screen isn't a crash
- Health: the kernel's boot notes about the hardware go in with the known
  noise, [Firmware Bug], VMX/TDX/SGX not supported, the NVIDIA driver's
  version line, bluetoothd and gkr-pam

* Sat Oct 17 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.55-1
- Open LinuxTweaks brings the window back when it's minimized or under
  another window. on Wayland it just sat there hidden (Alex)
- Open LinuxTweaks in the menu always opens it, it was hiding the window
  when it was already up front
- starting LinuxTweaks from the app menu while it's running says it's
  already running and brings up its window, no more hunting for it

* Sat Oct 17 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.54-1
- the tray menu can't get stuck on old updates any more. Plasma doesn't always
  say the menu closed, then it kept "2 updates available" for hours after they
  were in, till you restarted the tray (Alex)
- Health doesn't sit there for a minute when you've got network shares. Disk
  space waited on every NFS and SMB share, a sleeping server is 10 to 45
  seconds each. it only looks at your own drives now

* Fri Oct 16 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.53-1
- Flatpak updates show up again, one that needed a new runtime made it miss the lot
- the RPM's way smaller, the emoji font only has the ones I actually use now

* Fri Oct 16 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.52-1
- installing updates refreshes the package lists first now, stuff the tray showed was getting skipped

* Fri Oct 16 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.51-1
- boxes don't die when the tray restarts any more, that's what Alex's conmon crash was

* Fri Oct 16 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.50-1
- the tray actually restarts into the new version after an update now, Alex sat on the old one

* Fri Oct 16 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.49-1
- Boxes look way better, each one has its own card and delete is a red bin
- bottom buttons are together now, refresh actually says refresh

* Thu Oct 15 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.48-1
- The LinuxTweaks window updates by itself after a check now, it kept
  saying updates waiting when there were none till you reopened it

* Thu Oct 15 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.47-1
- Reboot required doesn't hang around after you've rebooted any more,
  it waited for the next check, up to half an hour
- Updated in a terminal or Discover? the dot goes green a few seconds
  after, it used to wait for the next check
- Boxes: making and updating boxes runs in a real terminal you can
  watch and type your password in, the output box is gone. the tab
  refreshes when you close it
- Boxes: each box has its distro's logo, the New box cards too
- Boxes: LumineCapture is one row in a small Apps card now, room for
  MEGAsync and more later
- Nix: installing Nix doesn't look stuck any more, it says it's ready
  and starts a fresh shell with Nix in it
- Nix: the tab refreshes by itself when you install or remove a
  program, saving default.nix builds it straight away, and Fix Nix
  shows up when part of it is missing

* Tue Oct 13 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.46-1
- Boxes: your box shows the 📦[you@box] prompt again even when your own
  .bashrc sets a fancy one, your prompt stays outside boxes. Set up
  distrobox shows up once to put it in

* Tue Oct 13 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.45-1
- Boxes: the output box says Done when it's finished, and Update all
  ends with All boxes updated. it used to stop on Checking boxes and
  looked stuck
- Boxes: Enter somewhere else in the tab can't press a box's button

* Tue Oct 13 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.44-1
- Boxes: the window doesn't freeze any more after Update all or any job,
  podman gets asked in the background and My boxes says checking till
  it answers

* Tue Oct 13 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.43-1
- Boxes: the output box doesn't show distrobox's colour codes any more,
  [ OK ] turns into a tick on its line and spinners stay on one line

* Tue Oct 13 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.42-1
- Boxes: Set up distrobox clears out layers podman can't read or delete
  any more, they made every podman command moan and boxes wouldn't open
- Boxes: if the router stops answering name lookups Set up adds
  Cloudflare and Quad9 next to it, boxes couldn't download a thing
- Boxes: a box whose first setup fails gets taken away again and says
  why, half made boxes opened a terminal that quit straight away
- Boxes: Start boxes fresh button for boxes and images from an old id
  range, it asks first and your home folder stays. Create tells you
  when that's what you need
- Boxes: a chip says when podman can't read its boxes, instead of
  showing none

* Tue Oct 13 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.41-1
- Boxes: a uid or gid range shorter than 65536 gets made 65536 by Set up
  distrobox. Alex's was 64536, gid 65534 wasn't in it and apt in every
  Debian box died with setgroups Invalid argument. it won't stretch it
  over another user's range

* Tue Oct 13 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.40-1
- Boxes: Set up distrobox fixes rootless podman itself now. On Alex's
  Fedora newuidmap had setuid and capabilities both, the kernel says no
  to that and every box failed. it only touches them when podman really
  can't start, Solus copes with it so that's left alone
- Boxes: a new user gets a uid and gid range nobody else has, it used to
  be 100000 every time
- Boxes: the chip says podman ready or podman can't start from a real
  test now, not just "there's a uid range"

* Tue Oct 13 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.39-1
- Nix tab actually installs stuff now. Type a name, Install for good
  and it's in every new terminal, Remove takes it off again
- Try without installing gets a program for one terminal, it says when
  it's ready and the program is really there this time
- Look it up opens the NixOS package search in a new browser window,
  a new tab behind LinuxTweaks looked like nothing happened
- nix-shell card just shows what's in your default.nix, with Edit and
  Open nix-shell. the fiddly chips are gone

* Tue Oct 13 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.38-1
- CPU scheduler card: Fedora hasn't got scx itself, the hint now says
  to turn on the CachyOS addons COPR first

* Tue Oct 13 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.37-1
- New Boxes tab: my lt-boxes in LinuxTweaks. Fedora, Debian or Arch
  boxes with distrobox, open, update, stop or delete them, and
  LumineCapture on the real system so KWin lets it screenshot
- New Nix tab: install Nix, open nix-shell with what's in
  ~/default.nix, add or take out packages, update and free up space
- Kernels has a CPU scheduler card now, pick a sched_ext scheduler and
  mode like a drive's scheduler in Drives, keep it after a reboot or not
- New Extras tab: one switch stops WPS Office's cloud helper crashing,
  and keeps it stopped after WPS updates
- Window opens a bit taller and the scrollbar always shows, so you can
  tell when there's more below

* Mon Oct 12 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.36-1
- Panel, About and the new version popup have a little Fedora tag next
  to the name now, so you can tell which LinuxTweaks it is from a
  screenshot

* Mon Oct 12 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.35-1
- New version popup is my own window now, LinuxTweaks look with the
  cards, not Plasma's grey bubble that was gone in 3 seconds
- It shows what's new right on it and stays till you pick Later or
  See what's new

* Mon Oct 12 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.34-1
- Health: logging out no longer shows up as a pile of crashes, the
  dumps right after a logout are skipped
- Health: crashes come from the journal now, Solus never had
  coredumpctl so it always said none
- Health: disk check leaves network shares alone, my sshfs mount was
  showing the server's disk as mine
- Health report: crash and disk sections match the cards now

* Mon Oct 12 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.33-1
- GPU tab: PAT only works on the older closed driver, newer cards
  just ignore it. so it greys out now instead of pretending
- GPU tab: skip memory wiping tells you the catch now, its a bit
  less secure. Solus says the same in its own config
- Needs reboot / Needs log out tags line up now, they were all over
  the place
- Same as Solus button is now Apply all tweaks

* Mon Oct 12 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.32-1
- The updates popup has one button now, Show updates. It opens Available
  updates so you see what's waiting and what changed before anything
  installs, then Install all, DNF only or Flatpak only along the bottom.
  Installing straight from a popup you hadn't read was too easy
- Tray not running when you click it? It starts the tray and opens the
  window, no more surprise install in a terminal

* Sun Oct 11 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.31-1
- Fixed: updates that dnf skipped kept showing as waiting and the
  update window still said they were installed. it now checks what
  really went in and shows what dnf held back and why
- Fixed: the update count was 2 too many when an update replaces other
  packages, dnf's "Obsoleting packages" list isn't more updates
- GPU tab: switching to Negativo17 multimedia sorts out RPM Fusion's
  *-freeworld packages too, they were pinning old libraries and holding
  updates back (vlc-plugins-freeworld on my laptop)

* Sun Oct 11 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.30-1
- Health: KDE's monitor brightness chatter (powerdevil talking DDC to
  your screens, and losing a race when they change) is known noise now,
  not errors

* Sun Oct 11 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.29-1
- Health report: the Errors part leaves out the noise the card already
  leaves out, and the same line 39 times shows once with ×39. Brian's
  real errors were getting pushed off the end by plasmashell spam
- Health: KDE's crash pickup timing out after 30 minutes isn't a failed
  service any more, it does that on every KDE desktop

* Sun Oct 11 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.28-1
- Health: a program checking whether sudo still has your password
  (sudo -n true, my release window does it) no longer shows up as an
  error, it's known noise now. A real sudo failure still counts

* Sun Oct 11 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.27-1
- Health's report puts the extra detail worst first too, the same as
  the cards above it
- Health: "1 entry starts" reads right on the Autostart card, and an
  error with no words in it (the kernel prints a blank one at boot)
  no longer counts as noise or shows up as an empty line

* Sun Oct 11 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.26-1
- Health has a Report button, Brian's idea. Everything the checks
  found as plain text, to send to whoever's helping you: your distro,
  kernel, desktop, CPU, RAM and graphics up top, every card worst
  first with all its details, then the real lines behind the red and
  orange ones (systemctl status of a failed service, the journal's
  errors, the crashes, df for a full disk)
- You see it all before it goes anywhere. Copy it into a message or
  save it as a text file, nothing leaves the pc unless you send it
- Shout out to Brother Brian for the suggestion, thank you!!

* Sun Oct 11 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.25-1
- New GPU tab, Fedora only. Where your NVIDIA driver comes from:
  Negativo17 or RPM Fusion, never both. They ship the same things
  under different names, so with both on it says they WILL clash and
  keeps the one you pick
- Negativo17's multimedia repo on or off: full ffmpeg and the codecs,
  NVENC/NVDEC. Not with RPM Fusion, their codecs clash
- Driver branch: newest for GTX 16xx and RTX, 580 for the GTX 900 and
  10 series, like the GTX 950M in my laptop. 590 and up dropped them
- The tweaks Solus ships in its own nvidia package: faster GPU memory
  (PAT), no memory wiping, nova blocked, egl-wayland 1, full preemption
  and hugepages. Same as Solus turns them all on with one password

* Sat Oct 10 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.24-1
- Installing a new LinuxTweaks from About is safer. the root helper
  checked the signature on the RPM in your cache, then installed that
  same file, so something running as you could swap it in between. it
  copies it somewhere only root can touch first, checks that copy and
  installs that copy

* Sat Oct 10 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.23-1
- Flatpaks have What changed too. click one in Available updates for its
  release notes, from the AppStream data flatpak already keeps. long ones
  like RustDesk show the first 12 lines and "and 71 more", without the
  #15535 pull request numbers. no notes? a link to the app's GitHub
  releases or its website. runtimes say they don't publish any
- Every check refreshes the Flatpak AppStream data, it was a day behind
  and didn't know the new drawio yet. only while you're logged in and
  active, any other time polkit would ask for a password

* Sat Oct 10 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.22-1
- The colour icons are a little bigger, a fifth bigger than the text
  next to them, so they're easy to make out on the tabs and buttons

* Sat Oct 10 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.21-1
- The icons really are in colour now. 8.2.20 asked Fedora's Noto Color
  Emoji, but that's the new COLRv1 kind and Qt5 can't draw it, so every
  icon came out blank. I bring my own copy of the old bitmap Noto Color
  Emoji now, the same one Solus has, and only LinuxTweaks uses it

* Sat Oct 10 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.20-1
- The icons are in colour now, like on Solus. Qt5 grabbed flat grey ones
  from whatever font had them, the Nerd Fonts mostly. it asks Noto Color
  Emoji first now, and my RPM pulls that in

* Sat Oct 10 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.19-1
- Settings files an update left behind make sense now. Health says "an
  update left 1 settings file to sort out" instead of config files to
  merge, and Sort it out says in plain words what happened: the update
  brought a new default, yours wasn't touched and is still in use. each
  file says how many settings are really different, or that only the
  comments are, with Keep mine in green as the safe pick. the raw diff is
  behind Show the differences, Keep all mine does them all at once

* Sat Oct 10 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.17-1
- Health opens in half a second, even right after an install. dnf check
  took 30 seconds and the whole tab waited for it every time packages
  changed. it runs in the background now, Packages says it's checking and
  the tab fills it in when dnf is done
- Health leaves out network mounts waiting for their server. an NFS or SMB
  share that was asleep at boot isn't broken, its automount mounts it the
  next time something opens it, so Services stays green and says how many
- Restart them works on mounts. their names have a backslash in them,
  mnt-nfs\x2ddata.mount, and the helper said not a unit name
- Compare on a changed config file can sort it out now. Keep mine drops
  the package's .rpmnew, Use the new one puts it in place and keeps yours
  next to it as .rpmold. before it only showed the difference and you had
  to do the rest as root yourself

* Fri Oct 09 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.16-1
- Flatpak updates count what flatpak installs new too, like the NVIDIA GL
  extension for a new driver. I only counted updates to what you already
  had, so the one your flatpak apps need after a driver update was missing

* Fri Oct 09 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.15-1
- Clicking the LinuxTweaks X is out popup really opens About now. It used
  notify-send, which stopped listening after 3 seconds while Plasma kept
  the popup up longer, so a click did nothing. The tray talks to Plasma
  itself now and keeps listening

* Fri Oct 09 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.14-1
- A new LinuxTweaks shows without pressing anything. The About button at
  the top goes green and says LinuxTweaks 8.x, and About opens with the
  card lit up, What's new and Install ready. Before you only saw it after
  pressing Check for LinuxTweaks updates
- About looks by itself every time you open it when nothing's been found
  yet, so it's never an old answer

* Fri Oct 09 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.13-1
- The live output and logs use FiraCode Nerd Font like my Konsole. Fira
  Code when the Nerd Font isn't there, my RPM installs that one from
  Fedora so everyone gets it

* Fri Oct 09 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.12-1
- What's new for a LinuxTweaks update reads the notes from the new RPM
  itself, so they show the moment I upload. Before it waited for my spec
  on GitHub and showed nothing until I pushed it

* Fri Oct 09 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.11-1
- After an install the old tray sometimes has to be killed to make way for
  the new one. That left its unit failed and Health showed it as a failed
  service. Now the install forgets it, it was me and not a real fault

* Fri Oct 09 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.9-1
- LinuxTweaks tells you when a new version of itself is out, like other
  apps do. It looks every time it checks for updates and a minute after it
  starts, and shows a notification for 3 seconds. Click it and About opens
  with Install ready
- What's new in that version shows before you install it, read from my
  spec on GitHub. Once per version, it never nags twice

* Fri Oct 09 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.8-1
- A new LinuxTweaks in About lights up: the card green all round and
  tinted, and Install is a green button you can't miss. Install updates…
  on the Updates tab is green the same way
- The quieter buttons, Show, Recommended for this pc, What these mean,
  Check now and the rest, have a blue border now. They looked flat
- A fake LinuxTweaks update for testing: touch fake_self_update in my
  state folder and About pretends a newer version is out. Install does
  nothing then, and a real install clears it

* Fri Oct 09 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.7-1
- When updates are waiting the Updates card lights up like the running
  kernel does: a border all round and tinted, red for an Important or
  Critical fix, orange for other security fixes, blue for plain updates.
  The Reboot card goes orange the same way when a reboot is needed.
  Nothing waiting, they stay quiet with the green stripe

* Fri Oct 09 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.6-1
- Flatpak updates show live in the install window too. I ran flatpak with
  --noninteractive, which prints plain lines and no progress, so it looked
  frozen. Now it draws its table with the percentages like in Konsole. My
  pretend terminal answers flatpak when it asks where the cursor is, and
  the window follows its jumps up the screen
- The kernel you're running has a green border all round and a green tint,
  not just the stripe

* Fri Oct 09 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.5-1
- The LinuxTweaks window opens straight away, 0.06 seconds instead of most
  of a second. It built all six tabs before showing you anything, now each
  tab gets built the first time you open it
- Kernels reads every kernel and its NVIDIA driver with one rpm call, it
  was one rpm and one modinfo per kernel
- Drives reads tuned's profile from its own file instead of asking
  tuned-adm

* Thu Oct 08 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.4-1
- Available updates groups the security fixes by how bad they are, the
  worst first: Critical, Important, Moderate, then Low, each under its own
  heading. Everything is A to Z inside its group, DNF and Flatpak too
- A DNF card says What changed instead of update. It looked like a button
  to update just that one package
- Long names like kernel-modules-extra don't run into their version

* Thu Oct 08 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.3-1
- Spinning dots wherever the app waits on something. Next to my name in
  the LinuxTweaks window while any tab is busy, a password box, Apply, a
  kernel or drive change, keep logs or weekly maintenance. In About while
  it looks for LinuxTweaks updates, in a package's changelog while it
  loads, and next to the title while updates install
- The dots stay up for a moment, my repo answers so quick you never saw
  them in About
- Changing a drive's scheduler or read-ahead doesn't freeze the window
  any more while the password box is up

* Thu Oct 08 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.2-1
- An install or upgrade starts clean. A snooze and your Later pick from
  before carried over, I'd set 1 hour and the new version still waited.
  Popup clicks nobody picked up, Health's Count from now and its dnf check
  answer go too. Check every, popups on or off and What's new stay

* Thu Oct 08 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.1-1
- Live output in the install window really is live now. dnf5 only draws
  its progress bars in a terminal, into my window it printed a line once
  each package was done, so a big download looked stuck. It runs in a
  pretend terminal now and the bars move like they do in Konsole. Flatpak
  too
- The install window is wider, 1180, so you see dnf's full lines

* Thu Oct 08 2026 Tolga Erok <kingtolga@gmail.com> - 8.2.0-1
- Check for LinuxTweaks updates in About. It looks in my repo, and on
  GitHub when you can't reach my Tailscale, so everyone gets my updates.
  It only installs a download that's signed with my key, the key comes
  with the app now
- Later… on the updates popup opens a window with − and +, 1 hour to 2
  days, instead of always 4 hours. It remembers your pick
- Versions read old in yellow, a blue arrow, new in green, like my old
  terminal upgrade
- Security fixes are a filled card in their severity's colour with a
  coloured badge: red for Important and Critical, orange for Moderate,
  yellow for Low
- The coloured dots really are coloured now. Qt drew the emoji ones grey
- Spinning dots while it checks for updates or does the Health checks
- The tabs are filled in, the one you're on stands out
- Closing Available updates takes you back to the Updates tab

* Wed Oct 07 2026 Tolga Erok <kingtolga@gmail.com> - 8.1.7-1
- What's new, Logs and About moved up to the top right next to my name.
  They're about the app, not the tab you're on, and the bottom is just
  Close now

* Wed Oct 07 2026 Tolga Erok <kingtolga@gmail.com> - 8.1.6-1
- Updates show up within the hour now. Fedora's update list only counts as
  old after 6 hours, so every check kept reading the same copy and said up
  to date while Alex had cairo, git, SDL3 and more waiting. Check for
  updates always gets a fresh list

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.1.5-1
- Health checks in under a second now. dnf check took 20 of it every time,
  it only runs again after packages change and I keep its answer till then
- One Count from now button at the top for errors and crashes both, it
  turns into Count from boot. No more one on every card

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.1.4-1
- Health counted every line of a crash's stack trace as its own error.
  Alex's pc showed 804, now it's 59 real ones and his USB fault is on top
  where it belongs. One message counts once
- Waydroid's Android inside and every printer applet message go in with the
  known noise too

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.1.3-1
- My read-ahead wins over tuned, a switch in the Drives tab. KDE's
  Performance mode runs tuned's throughput-performance, which sets every
  drive to 4 MB read-ahead on every boot, so your pick never stuck. Now
  your picks go back on straight after tuned, at boot, on a power mode
  change and after a resume
- The read-ahead dropdown says what I'd pick for that kind of drive
- Health leaves known noise out of the errors: crash reports, kernel trace
  lines, Waydroid, the printer applet, KDE's file indexer. Alex's pc showed
  861 errors, most of it that. It counts them on their own now, so a real
  problem stands out
- SELinux said blocked 1 kinds of thing

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.1.2-1
- LinuxTweaks-IO is retired, the Drives tab does everything it did and the
  read-ahead too. This update removes it for you. Your picks stay, the rules
  file is the same one, only its window and its tray icon go
- Using both at once wasn't safe, the old app dropped your read-ahead when
  it saved a scheduler

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.1.1-1
- The LinuxTweaks window opens at 1200 by 790, the cards have room to
  breathe. Still drag it to any size you like
- The window says it's LinuxTweaks, KDE called it python3 in window rules
  and the task manager

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.1.0-1
- New Network tab. What your connection uses now, and switches for my
  network tweaks: faster TCP with BBR, bigger buffers, CAKE on Wi-Fi and
  wired, Wi-Fi power saving off and IPv6 off. Each one says what it does
- Desktop tweaks in the Memory tab, the rest of my sysctl-desktop script:
  smooth big file copies, more file watchers and the safety net
- The settings go in 99-zz-desktop-performance.conf like my script writes.
  The first change moves my old 99-desktop-performance.conf out of the way
- Health has fixes now. Count from now for errors and crashes, restart or
  forget failed services, compare config files, reboot for a new kernel,
  remove dead login entries
- The I/O Scheduler tab is called Drives now, it has the read-ahead too and
  six tabs didn't fit

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.0.9-1
- New Health tab, a quick look over the whole pc. Failed services, errors
  since boot, disk space, memory, crashes, SELinux, packages, the kernel,
  the logs and autostart, each on a green, orange or red card. Read only,
  no password, it's my check-system-health script
- Keep logs up to in the Updates settings, how much disk the system logs
  may take. 500 MB holds weeks, Fedora lets them grow to 4 GB. From my
  journal-cap script
- The tabs scroll when they don't fit, so the window opens at a size that
  fits a 1080 screen

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.0.8-1
- New Kernels tab. Every installed kernel with its package and NVIDIA
  build, which one is running, which one boots by default, Boot by default
  and Remove. Remove never touches the running kernel, the last one, or
  kernel-headers. You also pick which new kernels take over as default when
  they install, so a Fedora kernel update doesn't push out your CachyOS one.
  I got caught by exactly that this week

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.0.7-1
- Read-ahead on every drive card in the I/O Scheduler tab, next to the
  scheduler. Kept after a reboot in the same rules file. If a tuned profile
  sets read-ahead too, the tab says so, tuned wins at boot

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.0.6-1
- What these mean opens 1200 wide, so most lines fit on one row and you
  scroll less

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.0.5-1
- The Memory tab has a What these mean button. Every setting on a card in
  plain words: what zram is, what each compression is good at, what the
  swappiness numbers do and what Apply changes. Every choice in the
  dropdowns has a tooltip too. I had no idea what half of it meant myself
- The help guide is rewritten for LinuxTweaks: the window and its tabs, new
  I/O Scheduler and Memory sections, the new files, and what stays when you
  uninstall

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.0.4-1
- You can resize the LinuxTweaks window now, wider and taller. It was
  locked at one width. It still won't go smaller than the cards need

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.0.3-1
- In the I/O Scheduler tab the description sits on its own line under the
  dropdown, so you can read all of it. Next to the dropdown it got cut off.
  What it's best for and the drive's serial are in the tooltip
- Refresh doesn't flash the old cards on top of the new ones any more

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.0.2-1
- The window is wider, 760 instead of 680. The I/O Scheduler cards were
  tight, the description got cut off early next to the dropdown

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.0.1-1
- New Memory tab, the zram side of my memtune script. It shows how big the
  compressed swap in RAM is, how much is in use, the compression and the
  swappiness, and lets you change them. Recommended for this pc picks the
  same values memtune would
- Apply asks for your password once. Swappiness changes straight away, a
  new size or compression restarts zram, but only when what's in swap fits
  back into free RAM, otherwise it says so and changes nothing
- zswap stays in the script, it changes the kernel command line

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 8.0.0-1
- LinuxTweaks Updater is turning into LinuxTweaks, one app for my tweaks.
  The window has tabs now, Updates is the first one
- LinuxTweaks-IO moved in as the I/O Scheduler tab. Same cards, same
  rules file, so your picks and the kept at boot ones carry straight over.
  A change asks for your password once and stays after a reboot
- The package is still called linuxtweaks-updater for now, so this is a
  normal upgrade

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 7.7.4-1
- After an install or upgrade of mine the check did run, but in the
  background, so the tray never went yellow and it looked like nothing
  happened. Now the tray restarts with the check lined up itself: yellow
  dot, Checking for updates in 10s, then the check. Users without the tray
  running still get the background check
- The countdown says Checking for updates in…, not Woke up, since it's
  used after an install too

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 7.7.3-1
- A short sleep didn't count as waking up. I only noticed a wake up when my
  clock skipped more than 30 seconds, so a 23 second suspend got no check
  at all. Now logind tells me every time the pc wakes up, however short the
  sleep was. The clock gap stays as a backup

* Tue Oct 06 2026 Tolga Erok <kingtolga@gmail.com> - 7.7.2-1
- After the pc wakes up the countdown sat on 0s with no yellow dot for half
  a minute, it looked frozen. It was waiting 30 seconds for the network on
  purpose. Now the dot goes yellow straight away, the countdown says Woke
  up, checking in 25s, and the check starts as soon as the network is
  back, usually after about 5 seconds

* Mon Oct 05 2026 Tolga Erok <kingtolga@gmail.com> - 7.7.1-1
- The help guide explains the install window now. It still talked about
  the old terminal upgrade
- Bigger icon at the top of the panel, same size as in About

* Mon Oct 05 2026 Tolga Erok <kingtolga@gmail.com> - 7.7.0-1
- Left click the tray icon for my new panel, in the same cards as my other
  windows. It shows what's waiting with the install button, if you need a
  reboot and why, and the settings
- The settings are a dropdown and two switches now, instead of three
  submenus. Plasma draws the right click menu itself and it can't do cards,
  so that menu only keeps the quick things: install, check, open the panel
  and exit

* Mon Oct 05 2026 Tolga Erok <kingtolga@gmail.com> - 7.6.2-1
- Every install or upgrade of mine checks for updates 10 seconds later, it
  doesn't wait for the tray's next check any more. You get a fresh popup
  straight away if anything is waiting

* Mon Oct 05 2026 Tolga Erok <kingtolga@gmail.com> - 7.6.1-1
- The popup still stayed up after an install when the tray wasn't running
  at that moment, like my build script's test install, which stops it
  first. Every logged in user gets the waiting popup closed and a fresh
  check now, tray running or not

* Mon Oct 05 2026 Tolga Erok <kingtolga@gmail.com> - 7.6.0-1
- Installing has its own window now, in my cards instead of a terminal.
  You see the steps, a progress bar and dnf's own output as it goes, and
  one password box that says what it's for
- No more questions in a terminal. When it's done, a reboot, services
  still running old code, packages nothing needs and changed config files
  are cards with a button each, and only when there's something to do
- Show in terminal follows the same log in Konsole, and Stop after this
  step never cuts dnf off halfway. With the tray closed the popup still
  opens the terminal upgrade, and linuxtweaks-updater-upgrade still works
- A popup still waiting closes when an install starts, and when my own
  package gets installed or upgraded. It used to stay up next to What's new
  with old numbers. A minute later the tray checks again, and if anything
  is still waiting you get a fresh one

* Mon Oct 05 2026 Tolga Erok <kingtolga@gmail.com> - 7.5.13-1
- What's new comes up after every install now, a reinstall of the same
  version too, so you can see it worked. Before it only came up once per
  version
- Run LinuxTweaks Updater in the menu is Install updates now. It opens
  Available updates first, so you see what's waiting and pick all, DNF or
  Flatpak, instead of it starting straight away

* Mon Oct 05 2026 Tolga Erok <kingtolga@gmail.com> - 7.5.12-1
- A new Available updates window, same cards as the rest of my windows.
  Security fixes come first with a red or orange stripe and how bad they
  are, then the rest of DNF in green and Flatpak in blue. Click a DNF one
  for what changed in it, install all or one side from the buttons
- The long DNF and Flatpak lists in the menu are one line now that opens
  the window. Plasma draws the menu itself, so it can't do cards
- Click the updates popup and it opens the window too

* Sun Oct 04 2026 Tolga Erok <kingtolga@gmail.com> - 7.5.11-1
- After you installed updates, the tray still said "5 security fixes"
  next to "System up to date" until the next check. The upgrade now
  clears them too, and the tray only counts fixes for packages that are
  still waiting, so updating with dnf or Discover clears them as well

* Sun Oct 04 2026 Tolga Erok <kingtolga@gmail.com> - 7.5.10-1
- Clicking a package in the DNF list opens instantly now. Each check
  already collects every waiting package's advisory and changelog in the
  background, so the click just reads them. Before, every click ran dnf
  twice, and after 6 hours it downloaded the repo data again first
- Security advisories show which CVEs they fix, with the bug title next
  to each link instead of a bare bugzilla link

* Sat Oct 03 2026 Tolga Erok <kingtolga@gmail.com> - 7.5.9-1
- Clicking a package in the DNF list is way faster. It only asks the repo
  the update comes from now. Before, dnf grabbed the changelogs for every
  repo first, 13 seconds on my PC, now 4. Once cached it's about a second

* Sat Oct 03 2026 Tolga Erok <kingtolga@gmail.com> - 7.5.8-1
- Updated me with dnf or Discover? The tray restarts into the new version
  the moment the install finishes, like other apps do. Before, it could
  take a couple of minutes

* Sat Oct 03 2026 Tolga Erok <kingtolga@gmail.com> - 7.5.7-1
- The desktop could freeze for a few seconds right after you log in. The
  tray checked the moment it started, then the timer checked again 30s
  after boot, so dnf ran four times while Plasma was still loading. Now
  only the timer checks at login
- Checks run at low priority, so dnf gives way to whatever you're doing.
  Clicking Check for updates still runs at full speed

* Fri Oct 02 2026 Tolga Erok <kingtolga@gmail.com> - 7.5.6-1
- Updated me with dnf or Discover? The tray restarts itself into the new
  version within a couple of minutes, so you get What's new and the new
  version without logging out. It waits till you're not using it
- Starting the tray while the upgrade window is open now tells you to
  finish or close that window. Alex tried five times and got no clue why
- An upgrade only counts as running when it really is mine. The old pid
  file could point at some other program after a while, and then the tray
  wouldn't start and checks got skipped for no reason

* Fri Oct 02 2026 Tolga Erok <kingtolga@gmail.com> - 7.5.5-1
- Updating from the popup could leave you with no tray till you logged in
  again, Alex found this one too. After an upgrade I restart the tray, and
  it was starting inside the upgrade window, so closing the window closed
  the tray. It gets its own unit now
- No tray when an upgrade ends, because you said n or there was nothing to
  install? It starts one now. Before, it only came back when something
  got installed

* Fri Oct 02 2026 Tolga Erok <kingtolga@gmail.com> - 7.5.4-1
- Install now on the popup could flash the upgrade window and close it
  again, Alex caught it. The tray and the timer both check every 30
  minutes and could run together. Both popped up, and the second popup
  closed the first, taking your upgrade window with it. Only one check
  runs at a time now, and the upgrade window gets its own unit so
  nothing that closes a popup can close it

* Fri Oct 02 2026 Tolga Erok <kingtolga@gmail.com> - 7.5.3-1
- Found the real stuck bug, thanks Alex. dnf run as you keeps its own copy
  of the repo keys and asked to import them (TeamViewer, Tailscale). The
  question was hidden, so the upgrade window waited forever, and the timer
  got a no and lost every dnf update. The check never asks anything now,
  it only reads. The real upgrade still checks keys as root
- Same fix for the package window, it could sit on Loading forever
- When the upgrade window has to check first you now see dnf loading each
  repo, instead of a cursor that looks stuck

* Fri Oct 02 2026 Tolga Erok <kingtolga@gmail.com> - 7.5.2-1
- No more checking while an upgrade is running. It saw the updates that
  were busy installing and put up a popup for them, and Install now on
  that popup looked stuck. Alex found this one
- Starting an upgrade closes a popup that's still waiting
- When the upgrade has to check first it tells you, dnf may need a few
  minutes to download its package lists

* Fri Oct 02 2026 Tolga Erok <kingtolga@gmail.com> - 7.5.1-1
- The updates popup used to stay on screen after an uninstall, or when a
  newer check replaced it, with buttons that did nothing. It closes
  itself now

* Fri Oct 02 2026 Tolga Erok <kingtolga@gmail.com> - 7.5.0-1
- Security fixes now stand out. The popup says how many and how bad, and
  they get a 🔴 in the DNF list. It comes from Fedora's own advisories
  that dnf already downloads, so nothing extra goes online
- A new security fix brings the popup back, even when the update count
  stays the same
- Click any package in the DNF list to see what changed in it, the
  advisory and the changelog since your version

* Thu Oct 01 2026 Tolga Erok <kingtolga@gmail.com> - 7.4.5-1
- Restarting services after an upgrade no longer fails on auditd. Services
  that refuse a manual restart aren't offered anymore, the next reboot
  picks them up

* Thu Oct 01 2026 Tolga Erok <kingtolga@gmail.com> - 7.4.4-1
- Tidied the message you get when you start the tray from a terminal

* Thu Oct 01 2026 Tolga Erok <kingtolga@gmail.com> - 7.4.3-1
- Rewrote About, Help and What's new short and to the point
- Tidied up the messages in the upgrade window too

* Thu Oct 01 2026 Tolga Erok <kingtolga@gmail.com> - 7.4.2-1
- Uninstall was moaning "remove failed" about /var/lib/linuxtweaks-updater.
  My cleanup deleted the folder before dnf could. Fixed, it's quiet now

* Thu Oct 01 2026 Tolga Erok <kingtolga@gmail.com> - 7.4.1-1
- What's new only counts as read when you close it yourself. A reboot or
  logout with it open was marking it as read, so you never saw it

* Thu Oct 01 2026 Tolga Erok <kingtolga@gmail.com> - 7.4.0-1
- Security fix. I removed my sudoers file. It let every admin on the pc
  run dnf, flatpak and journalctl as root with no password, from any
  program. Bad idea, my bad. The upgrade deletes it for you
- Checking for updates doesn't need sudo at all anymore
- Installing asks for your password once, right before the upgrade, and
  never again in that window. Say no and it won't ask at all
- Flatpak updates don't need sudo, Fedora already allows it for admins
- Weekly maintenance is a real system timer now and runs as root by
  itself. If you had it on, it stays on. Switching it on or off asks for
  your password because it's for the whole pc
- Maintenance shows how much DNF cache it really freed. It was looking
  in the old dnf4 folder and always said 0
- Logs shows the maintenance runs again
- No more failed unit after an upgrade. I was killing the tray with -9

* Wed Sep 30 2026 Tolga Erok <kingtolga@gmail.com> - 7.3.18-1
- Ships the GPL-3.0 licence file
- Installing on a pc with more than one user could leave root owned
  folders in someone else's home and mess up their next login. Fixed,
  and it repairs the ones older versions left behind
- Works for network and domain logins too
- Leaves nothing behind on uninstall
- Spec tidy up so install and uninstall can't trip over themselves

* Wed Sep 30 2026 Tolga Erok <kingtolga@gmail.com> - 7.3.17-1
- A repo kept showing up as an update that never went away. dnf's
  download line was being read as a package. Fixed
- 64 and 32 bit packages like glibc show their version properly

* Wed Sep 30 2026 Tolga Erok <kingtolga@gmail.com> - 7.3.16-1
- Fixed the tray crashing now and then. It was rebuilding the right click
  menu while you had it open
- A Python error won't take the whole tray down anymore

* Wed Sep 30 2026 Tolga Erok <kingtolga@gmail.com> - 7.3.15-1
- Help got the What's new look, a card per topic with links that jump
  straight to it
- Help lists the 1, 5 and 30 minute check intervals, 30 is the default

* Wed Sep 30 2026 Tolga Erok <kingtolga@gmail.com> - 7.3.14-1
- Logs and About got the What's new look too

* Tue Sep 29 2026 Tolga Erok <kingtolga@gmail.com> - 7.3.13-1
- The terminal list tells the two Mesa updates apart, same as the tray

* Tue Sep 29 2026 Tolga Erok <kingtolga@gmail.com> - 7.3.12-1
- Tidier flatpak list, just "Discord 1.0.159 → 1.0.160" and that's it

* Tue Sep 29 2026 Tolga Erok <kingtolga@gmail.com> - 7.3.11-1
- Flatpak updates weren't being found at all since 7.3.9. Fixed
- Counts flatpak runtimes too, like Mesa, same as Discover does

* Tue Sep 29 2026 Tolga Erok <kingtolga@gmail.com> - 7.3.10-1
- Popups for the menu settings only showed the first time. Plasma was
  swallowing the rest. Fixed

* Tue Sep 29 2026 Tolga Erok <kingtolga@gmail.com> - 7.3.9-1
- Apps from Fedora's own flatpak remote showed as updates forever. It
  only counts what flatpak update would really install now
- One real flatpak update was going missing from the count. Fixed
- Updates the flatpak apps installed just for you too

* Mon Sep 28 2026 Tolga Erok <kingtolga@gmail.com> - 7.3.8-1
- Asks for procps-ng (pgrep and pkill), the tray needs it

* Mon Sep 28 2026 Tolga Erok <kingtolga@gmail.com> - 7.3.7-1
- The tray sometimes said "Already running" when it wasn't. Fixed
- On a shared pc someone else's tray won't stop yours starting
- Restarting the tray only touches my tray, nothing else
- Running it from a terminal when it's already up tells you there,
  no more popup spam

* Mon Sep 28 2026 Tolga Erok <kingtolga@gmail.com> - 7.3.6-1
- Starting from a terminal tells you it's in the tray and you can close
  the terminal

* Mon Sep 28 2026 Tolga Erok <kingtolga@gmail.com> - 7.3.5-1
- Closing the terminal doesn't kill the tray anymore
- linuxtweaks-updater --foreground keeps it in the terminal so you can
  see what it's doing

* Mon Sep 28 2026 Tolga Erok <kingtolga@gmail.com> - 7.3.4-1
- Replaces my old LinuxTweaks 6.x tray app, a normal upgrade swaps it over
- Cleans up the old app's timers so nothing fails
- Ctrl-C quits the tray cleanly, no more crash
- Quitting the tray stops a check that's still running

* Mon Sep 28 2026 Tolga Erok <kingtolga@gmail.com> - 7.3.0-1
- Uninstall really removes everything now. It was leaving the timers
  running and failing every 30 minutes until a reboot
- Cleans up every user on the pc, the new name and the old dnf-updater
- Only switches lingering off for users I switched it on for
- Cleanup only stops my own tray
- Rewrote all my script comments in plain English

* Mon Sep 28 2026 Tolga Erok <kingtolga@gmail.com> - 7.2.2-5
- DNF only was still touching Flatpak after the update. Fixed, each one
  leaves the other alone
- The unused Flatpak check had a hidden question and removed stuff
  without showing you. You see the list first now and pick y or n

* Sun Sep 27 2026 Tolga Erok <kingtolga@gmail.com> - 7.2.2-4
- Update count badge is readable, 10 or more shows 9+
- The status dot doesn't cover the whole icon anymore
- Proper icon sizes for menus, popups and the launcher
- Spec tidy up, uninstall leaves no empty folders
- Your autostart edits survive upgrades
- On COPR now: sudo dnf copr enable tolgaerok/LinuxTweaks2026

* Sat Sep 26 2026 Tolga Erok <kingtolga@gmail.com> - 7.2.0-4
- New name, LinuxTweaks Updater (linuxtweaks-updater)
- Replaces linuxtweaks-dnf-updater on a normal upgrade and brings your
  settings and history over
- Upgrades were killing the tray and wiping your settings. Fixed,
  cleanup only runs on a real uninstall
- Weekly maintenance doesn't run an extra time when it starts
- About tells you what the app does, with Help and Uninstall buttons
- The update popup stays until you click it

* Sat Sep 26 2026 Tolga Erok <kingtolga@gmail.com> - 7.1.174-4
- New What's new window, shows up once after each update
- Update popups have buttons: Install all, DNF only, Flatpak only, Later.
  Later goes quiet for 4 hours
- Install DNF only or Flatpak only from the tray menu too

* Fri Sep 25 2026 Tolga Erok <kingtolga@gmail.com> - 7.1.173-4
- Split the tray into modules like LinuxTweaks v6
- New menu items, About and Logs, with the Nord look
- Popups replace each other instead of piling up
- Update count in the red dot, ↻ when a reboot is needed
- No more false "reboot required" on a fresh install
- Added the missing dependencies (PyQt5, libnotify, konsole)

* Fri Sep 25 2026 Tolga Erok <kingtolga@gmail.com> - 7.1.172-4
- The tray comes back properly after suspend
- A check stuck for 5 minutes gets killed
- The menu always shows DNF and Flatpak, even with no updates
- 32 and 64 bit packages aren't counted twice
- No crash on first start
- No "No Icon set" warning at startup

* Fri Sep 25 2026 Tolga Erok <kingtolga@gmail.com> - 7.1.171-4
- Service restarts actually work now. It finds every service running old
  code, pick them by number, 0 for all, Enter to skip
- The upgrade was stopping halfway after the restart step. Fixed
- Reboot check works on Fedora and names the new kernel
- Catches a new kernel even if you installed it with dnf or Discover,
  the tray turns orange and offers Reboot now
- Fewer popups, only when something changes

* Thu Sep 24 2026 Tolga Erok <kingtolga@gmail.com> - 7.1.169-4
- Switches on lingering so the weekly timer keeps its schedule after a
  logout or suspend. Thankyou Nixos!

* Thu Sep 24 2026 Tolga Erok <kingtolga@gmail.com> - 7.1.168-3
- Nasty one. The cleanup was killing dnf itself in the middle of an
  install or remove. Fixed

* Wed Sep 23 2026 Tolga Erok <kingtolga@gmail.com> - 7.1.168-2
- Added cleanup.sh, uninstall removes all my settings and folders

* Tue Sep 22 2026 Tolga Erok <kingtolga@gmail.com> - 7.1.166-1
- Weekly maintenance: cleans the DNF cache, trims the journal to 7 days
  and runs an SSD trim if Fedora isn't already doing it
- Switch it on or off from the tray menu

* Mon Sep 21 2026 Tolga Erok <kingtolga@gmail.com> - 7.1.157-1
- Only one tray at a time
- A crashed upgrade doesn't block the next one anymore
- Popups when an upgrade starts and finishes

* Sun Sep 20 2026 Tolga Erok <kingtolga@gmail.com> - 7.1.131-1
- Everything switches on the first time you open the app
