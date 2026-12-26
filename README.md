<img src="icons/86x86/fastfetch.png" width="72" alt="Fastfetch rocket in a terminal" align="right">

# Fastfetch for Sailfish OS

[Fastfetch](https://github.com/fastfetch-cli/fastfetch) displays system information alongside the Sailfish logo in your terminal. This fork packages **Fastfetch 2.64.0** for **Sailfish OS 5.2 and later**, including **5.3**. Each RPM includes `fastfetch`, `flashfetch`, presets, a manual page and shell completions.

## Pastel colours and compact storage labels in release 5

Run `fastfetch` to see the white Sailfish logo above the full Fastfetch output. The [Sailfish preset](sailfish.jsonc) uses the upstream module list and order. Labels are pastel green, ordinary values are white and the title is soft blue. The red, yellow and green percentage indicators still follow the original thresholds. The two rows of colour swatches use softer shades in the same order.

The preset uses xterm 256-colour indices for its accents and swatches. It leaves the terminal settings untouched. Colours can look different in terminals with limited colour support.

CPU details, GPU, display, memory, swap, filesystems, local IP, battery level and charging status appear when detected. Fastfetch colours the battery percentage according to the charge level. The status text follows in white. Android system mounts stay hidden during automatic detection.

On SSH connections the GPU module skips driver probes when `SSH_CONNECTION`, `SSH_CLIENT` or `SSH_TTY` is set. This works around a reported abort during a remote session. The exact driver involved has not been identified. For a local GPU check, use `fastfetch --structure GPU`.

Existing user configurations take priority. Run `fastfetch --config sailfish` to try the packaged preset without changing your personal settings. To use the original side-by-side layout and colours, run `fastfetch --config none`. Upgrading from release 4 requires no changes to startup entries that call `fastfetch` without arguments.

## Disk detection

Fastfetch skips Android system mounts such as `/apex/com.android.runtime`, `/system`, `/vendor` and their subdirectories when detecting disks. It still reports eligible storage such as `/`, a separate `/home` partition and mounted SD cards. Paths like `/apex-backup` remain eligible. This only changes reporting. No filesystem is unmounted or modified.

The Sailfish preset keeps `Disk (/)` and `Disk (/home)` as separate entries. For mounts under `/run/media/` or `/media/`, it shows `SD card` when the source starts with `/dev/mmcblk`. Other volumes use their short directory name or a numbered label such as `Media 3` if the name exceeds ten bytes. Only the displayed label changes. JSON output retains the original mount point.

Run `fastfetch --structure Disk` to see the full paths. To include a specific Android mount, list its exact path in the disk module of `~/.config/fastfetch/config.jsonc`. This replaces automatic selection for that module.

```json
{"modules":[{"type":"disk","folders":["/","/home","/apex/com.android.runtime"]}]}
```

## Harpoon and store listings

The RPM installs `fastfetch.desktop` and the upstream Fastfetch icon in 86, 108, 128 and 172 pixel sizes. Harpoon can resolve the icon once the package is installed. Fastfetch runs in Terminal, so the desktop entry is hidden from the launcher.

For a separate Harpoon Store listing, use the [512 × 512 PNG](icon.png) or paste this URL into the store’s **Icon URL** field. Publishing a GitHub release does not update that field.

```text
https://raw.githubusercontent.com/explit28/harbour-fastfetch/main/icon.png
```

## Choose your RPM

Check the architecture of the installed Sailfish userspace in Terminal. This works even when the kernel and userspace have different architectures.

```sh
rpm -q --qf '%{ARCH}\n' rpm
```

Open [Releases](https://github.com/explit28/harbour-fastfetch/releases) and download the file that matches the result.

| RPM architecture | Target | Package |
| --- | --- | --- |
| `aarch64` | 64-bit ARM | `fastfetch-2.64.0-5.sfos5.2.aarch64.rpm` |
| `armv7hl` | 32-bit ARM, hard-float | `fastfetch-2.64.0-5.sfos5.2.armv7hl.rpm` |
| `i486` | 32-bit x86, including the Sailfish SDK emulator | `fastfetch-2.64.0-5.sfos5.2.i486.rpm` |

## Install or upgrade

These community builds are unsigned. Download `SHA256SUMS` alongside your RPM. With both files in `~/Downloads`, verify the package before installing it.

```sh
cd ~/Downloads
arch=$(rpm -q --qf '%{ARCH}' rpm)
pkg="fastfetch-2.64.0-5.sfos5.2.$arch.rpm"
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
fastfetch --config sailfish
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

The release builds apply those patches, the [Sailfish disk filter](rpm/0004-filter-android-mounts-on-sailfish.patch), [terminal layout](rpm/0005-sailfish-terminal-layout.patch), [SSH guard](rpm/0006-skip-gpu-probes-over-ssh.patch) and [pastel colours and compact storage labels](rpm/0007-pastel-colours-and-short-media-keys.patch) to `upstream/` and use the matching Sailfish 5.2.0.23 SDK target for each architecture. The binaries were cross-compiled with CMake in Release mode and packaged from staged install trees. GLX, ImageMagick, Lua and QuickJS are disabled. The builds include RPM, SQLite, Wayland, EGL, Vulkan, D-Bus and PulseAudio support. Hardware-specific output depends on the device and available libraries.

For the [RPM spec](rpm/harbour-fastfetch.spec), create `fastfetch-2.64.0.tar.gz` with the recursive checkout under `fastfetch-2.64.0/` and place it alongside the seven patches in the RPM sources directory. GitHub’s automatic archives omit the submodule contents.

All three RPMs passed digest checks, an upgrade from release 4 and `rpm -V fastfetch` in Sailfish OS 5.2.0.23 SDK filesystems under QEMU. The [phone layout test](tests/check-phone.py) checks ANSI output in a 48-column, 42-row terminal with [simulated storage](tests/phone-mounts), a synthetic PCI GPU and battery readings of 10%, 37% and 85%. Run it with an ANSI capture and the corresponding charge level as arguments. The test verifies both rows of eight colours, the charge indicators and the short label for an SD card mounted by UUID. The SSH checks set each of the three environment variables separately, requested the GPU in text and JSON modes and verified that subsequent modules ran. Harpoon’s [desktop lookup code](https://github.com/JuhaniLehtimaeki/Harpoon/blob/091350c99a267f406c558360d342281814add323/core/src/app/appidentity.cpp) found the 172 px PNG on all three targets. This build has not been tested on physical devices or a Sailfish OS 5.3 runtime.

For regression tests, use [tests/mounts](tests/mounts) as a synthetic `/proc/mounts` **only in an isolated SDK root**. The fixture uses separate ZFS pool names to exercise device detection without real block devices. Capture `fastfetch --structure Disk --format json` and `fastfetch --config /tmp/explicit.jsonc --format json` with the [explicit configuration](tests/explicit.jsonc) copied into that root. Run `python3 tests/check-disks.py automatic.json explicit.json` on the two outputs.

## Credits and license

Thanks to the [Fastfetch contributors](https://github.com/fastfetch-cli/fastfetch) and [juanro49](https://github.com/juanro49/harbour-fastfetch) for the Sailfish port. The PNGs are rendered from the [upstream logo](https://github.com/fastfetch-cli/fastfetch/blob/d48bd733f062f374c382d67b59023c08925b0f40/src/logo/logo.svg). Fastfetch is distributed under the [MIT license](https://github.com/fastfetch-cli/fastfetch/blob/d48bd733f062f374c382d67b59023c08925b0f40/LICENSE).
