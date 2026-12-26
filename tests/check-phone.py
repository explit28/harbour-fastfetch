"""Check ANSI output with the SDK phone mounts, a test GPU and a test battery."""
import re
import sys
from pathlib import Path

raw = Path(sys.argv[1]).read_text()
level = int(sys.argv[2])
status = "Discharging" if level == 37 else "Charging"
colour = {10: 174, 37: 186, 85: 114}[level]
plain = re.sub(r"\x1b\[[0-9;?]*[a-zA-Z]", "", raw).splitlines()
assert plain[0].strip() == "_a@b" and plain[12].strip() == ",a@*^"
assert all("\x1b[97m" in line for line in raw.splitlines()[:13])
assert "@" in plain[13] and set(plain[14]) == {"-"}
keys = ["OS", "Kernel", "Uptime", "Packages", "Shell", "Terminal", "CPU", "GPU",
        "Memory", "Swap", "Disk (/)", "Disk (/home)", "SD card",
        "Battery", "Locale"]
positions = [raw.index("\x1b[38;5;114m" + key + "\x1b[m: \x1b[m\x1b[97m") for key in keys]
assert positions == sorted(positions)
assert re.search(r"^CPU: .+\(\d+\)", "\n".join(plain), re.M)
assert f"\x1b[38;5;{colour}m{level}%\x1b[m\x1b[97m [{status}]" in raw
assert "/apex/" not in raw and "/vendor" not in raw
assert "/run/media/" not in raw and "01234567-" not in raw
assert "%" in next(line for line in plain if line.startswith("SD card: "))[:48]
assert raw.splitlines()[13].count("\x1b[38;5;110m") == 2
swatches = [re.findall(r"\x1b\[48;5;(\d+)m", line) for line in raw.splitlines()]
assert [[int(c) for c in row] for row in swatches if row] == [
    [236, 131, 108, 143, 67, 139, 73, 249],
    [243, 174, 114, 186, 110, 182, 116, 253],
]
print(sys.argv[1], "passed")
