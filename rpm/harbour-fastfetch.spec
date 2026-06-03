Name: fastfetch

Summary: A maintained, feature-rich and performance oriented, neofetch like system information tool.
Version: 2.64.0
Release: 1
License: MIT
Group: Monitoring
Url: https://github.com/fastfetch-cli/fastfetch
Source0: %url/archive/ref/tags/%version.tar.gz

Patch1: 0001-fix-netif-headers-for-SailfishOS.patch
Patch2: 0002-fix-sailfishos-logo-alias.patch
Patch3: 0003-fix-keyboard-headers-for-SailfishOS.patch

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
BuildRequires: pkgconfig(ImageMagick)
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
Fastfetch is a neofetch-like tool for fetching system information and displaying it in a visually appealing way. It is written mainly in C, with a focus on performance and customizability. Currently, it supports Linux, macOS, Windows 7+, Android, FreeBSD, OpenBSD, NetBSD, DragonFly, Haiku, and illumos (SunOS).


%prep
%autosetup -p1 -n %{name}-%{version}/upstream


%build
touch .git
cmake -B build -DCMAKE_INSTALL_PREFIX=%{_prefix} -DCMAKE_BUILD_TYPE=Release -DENABLE_GLX=OFF -L
cmake --build build %{?_smp_mflags}


%install
rm -rf %{buildroot}
DESTDIR=%{buildroot} cmake --install build


%files
%doc LICENSE
%doc README.md
%_bindir/%name
%_bindir/flashfetch
%_datadir/%name/
%_datadir/licenses/fastfetch/LICENSE
%_mandir/man1/%name.1.gz
%_datadir/bash-completion/completions/%name
%_datadir/fish/vendor_completions.d/%name.fish
%_datadir/zsh/site-functions/_fastfetch
