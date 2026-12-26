"""Check ANSI output with the SDK phone mounts, a test GPU and a test battery."""
import re
import sys
from pathlib import Path

raw = Path(sys.argv[1]).read_text()
level = int(sys.argv[2])
status = "Discharging" if level == 37 else "Charging"
colour = {10: 91, 37: 93, 85: 32}[level]
plain = re.sub(r"\x1b\[[0-9;?]*[a-zA-Z]", "", raw).splitlines()
assert plain[0].strip() == "_a@b" and plain[12].strip() == ",a@*^"
assert all("\x1b[97m" in line for line in raw.splitlines()[:13])
assert "@" in plain[13] and set(plain[14]) == {"-"}
keys = ["OS", "Kernel", "Uptime", "Packages", "Shell", "Terminal", "CPU", "GPU",
        "Memory", "Swap", "Disk (/)", "Disk (/home)", "Disk (/run/media/defaultuser/ABCD)",
        "Battery", "Locale"]
positions = [raw.index("\x1b[32m" + key + "\x1b[m: \x1b[m\x1b[97m") for key in keys]
assert positions == sorted(positions)
assert re.search(r"^CPU: .+\(\d+\)", "\n".join(plain), re.M)
assert f"\x1b[{colour}m{level}%\x1b[m\x1b[97m [{status}]" in raw
assert "/apex/" not in raw and "/vendor" not in raw
assert "\x1b[40m" in raw and "\x1b[107m" in raw
print(sys.argv[1], "passed")
