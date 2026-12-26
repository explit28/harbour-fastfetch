# Fastfetch for Sailfish OS

[Fastfetch](https://github.com/fastfetch-cli/fastfetch) displays system information alongside the Sailfish logo in your terminal. This fork packages **Fastfetch 2.64.0** for **Sailfish OS 5.2.0.23 (Finlayson)**. Each RPM includes `fastfetch`, `flashfetch`, presets, a manual page and shell completions.

## Choose your RPM

Check the architecture of the installed Sailfish userspace in Terminal. This works even when the kernel and userspace have different architectures.

```sh
rpm -q --qf '%{ARCH}\n' rpm
```

Open [Releases](https://github.com/explit28/harbour-fastfetch/releases) and download the file that matches the result.

| RPM architecture | Target | Package |
| --- | --- | --- |
| `aarch64` | 64-bit ARM | `fastfetch-2.64.0-1.sfos5.2.aarch64.rpm` |
| `armv7hl` | 32-bit ARM, hard-float | `fastfetch-2.64.0-1.sfos5.2.armv7hl.rpm` |
| `i486` | 32-bit x86, including the Sailfish SDK emulator | `fastfetch-2.64.0-1.sfos5.2.i486.rpm` |

## Install or upgrade

These community builds are unsigned. Download `SHA256SUMS` alongside your RPM. With both files in `~/Downloads`, verify the package before installing it.

```sh
cd ~/Downloads
arch=$(rpm -q --qf '%{ARCH}' rpm)
pkg="fastfetch-2.64.0-1.sfos5.2.$arch.rpm"
sha256sum "$pkg"
grep -F "  $pkg" SHA256SUMS
```

Check that both lines show the same SHA-256 digest. If they differ, stop and download the files again. If they match, run the following in the same terminal with developer mode enabled.

```sh
devel-su rpm -Uvh "./$pkg"
fastfetch
```

## Usage

```sh
fastfetch --logo sfos --structure OS:Kernel:Packages:Memory:Battery
fastfetch --config neofetch
fastfetch --list-features
```

Run `fastfetch --gen-config` to create a configuration file. See the [upstream configuration guide](https://github.com/fastfetch-cli/fastfetch/wiki/Configuration) for details.

To uninstall the package, run `devel-su rpm -e fastfetch`.

## Build and test notes

The source is pinned to [Fastfetch d48bd73](https://github.com/fastfetch-cli/fastfetch/commit/d48bd733f062f374c382d67b59023c08925b0f40). The [Sailfish packaging](https://github.com/juanro49/harbour-fastfetch/commit/2914a9ea24a78d49a20d9f4f3ec306a58089dbcb) by **juanro49** supplies three [patches](rpm/) for network headers, Sailfish logo aliases and keyboard headers.

To check out both the packaging and the pinned source, use

```sh
git clone --recurse-submodules https://github.com/explit28/harbour-fastfetch.git
cd harbour-fastfetch
```

The release builds apply the three patches to `upstream/` and use the matching Sailfish 5.2.0.23 SDK target for each architecture. The binaries were cross-compiled with CMake in Release mode and packaged separately from the original spec. GLX, ImageMagick, Lua and QuickJS are disabled. The builds include RPM, SQLite, Wayland, EGL, Vulkan, D-Bus and PulseAudio support. Hardware-specific output depends on the device and available libraries.

All three RPMs passed digest checks, installation and `rpm -V fastfetch` in their respective SDK filesystems under QEMU. Both programs started, and Fastfetch displayed the Sailfish logo, OS version and installed RPM count. Physical devices and live graphics sessions have not been tested.

## Credits and license

Thanks to the [Fastfetch contributors](https://github.com/fastfetch-cli/fastfetch) and [juanro49](https://github.com/juanro49/harbour-fastfetch) for the Sailfish port. Fastfetch is distributed under the [MIT license](https://github.com/fastfetch-cli/fastfetch/blob/d48bd733f062f374c382d67b59023c08925b0f40/LICENSE).
