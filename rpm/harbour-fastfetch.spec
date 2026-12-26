Name: fastfetch

Summary: A maintained, feature-rich and performance oriented, neofetch like system information tool.
Version: 2.64.0
Release: 5.sfos5.2
License: MIT
Group: Monitoring
Url: https://github.com/explit28/harbour-fastfetch
# Archive a recursive checkout including the pinned upstream/ submodule.
Source0: %{name}-%{version}.tar.gz

Patch1: 0001-fix-netif-headers-for-SailfishOS.patch
Patch2: 0002-fix-sailfishos-logo-alias.patch
Patch3: 0003-fix-keyboard-headers-for-SailfishOS.patch
Patch4: 0004-filter-android-mounts-on-sailfish.patch
Patch5: 0005-sailfish-terminal-layout.patch
Patch6: 0006-skip-gpu-probes-over-ssh.patch
Patch7: 0007-pastel-colours-and-short-media-keys.patch

BuildRequires: cmake
BuildRequires: gcc
BuildRequires: make
BuildRequires: gcc-c++

BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(wayland-egl)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(dconf)
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(sqlite3)
BuildRequires: pkgconfig(libpulse)
BuildRequires: pkgconfig(zlib)
BuildRequires: mesa-llvmpipe-libGL-devel
BuildRequires: pkgconfig(rpm)
BuildRequires: pkgconfig(vulkan)
BuildRequires: pkgconfig(libpcre2-posix)
BuildRequires: pkgconfig(libzstd)
BuildRequires: pkgconfig(libffi)
BuildRequires: pkgconfig(libdrm)
BuildRequires: pkgconfig(libelf)


%description
Fastfetch displays system information in a terminal on Sailfish OS 5.2 and
later, including 5.3. It hides Android system mounts by default and includes
icons for Harpoon. The Sailfish preset puts a white logo above the standard
Fastfetch modules with green labels and white values. It uses pastel accents
and short labels for removable storage. The GPU module skips driver probes in SSH sessions.


%prep
%autosetup -p1 -n %{name}-%{version}/upstream


%build
touch .git
cmake -B build -DCMAKE_INSTALL_PREFIX=%{_prefix} -DCMAKE_BUILD_TYPE=Release -DENABLE_GLX=OFF \
    -DENABLE_IMAGEMAGICK6=OFF -DENABLE_IMAGEMAGICK7=OFF \
    -DENABLE_LUA=OFF -DENABLE_QUICKJS=OFF
cmake --build build %{?_smp_mflags}


%install
rm -rf %{buildroot}
DESTDIR=%{buildroot} cmake --install build
install -Dm644 ../fastfetch.desktop %{buildroot}%{_datadir}/applications/fastfetch.desktop
install -Dm644 ../sailfish.jsonc %{buildroot}%{_datadir}/fastfetch/presets/sailfish.jsonc
for size in 86 108 128 172; do
    install -Dm644 ../icons/${size}x${size}/fastfetch.png \
        %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/fastfetch.png
done


%files
%doc LICENSE
%doc README.md
%_bindir/%name
%_bindir/flashfetch
%_datadir/%name/
%{_datadir}/applications/fastfetch.desktop
%{_datadir}/icons/hicolor/*/apps/fastfetch.png
%_datadir/licenses/fastfetch/LICENSE
%_mandir/man1/%name.1.gz
%_datadir/bash-completion/completions/%name
%_datadir/fish/vendor_completions.d/%name.fish
%_datadir/zsh/site-functions/_fastfetch
