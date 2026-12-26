"""Check an ANSI capture from a 48x42 SDK terminal with tests/phone-mounts."""
import re
import sys
from pathlib import Path

raw = Path(sys.argv[1]).read_text()
plain = re.sub(r"\x1b\[[0-9;?]*[a-zA-Z]", "", raw).splitlines()
keys = ["OS", "Kernel", "Uptime", "CPU", "CPU usage", "Packages", "PackageKit",
        "BusyBox", "Memory", "Root", "Home", "SD card", "Terminal"]
assert raw.count("\x1b[97m") == 13
assert plain[0].strip() == "_a@b" and plain[12].strip() == ",a@*^"
assert "@" in plain[13] and set(plain[14]) == {"-"}
assert [line.split(": ", 1)[0] for line in plain[15:28]] == keys
assert all("\x1b[32m" + key + "\x1b[m" in raw for key in keys)
assert plain[27] == "Terminal: 48 cols, 42 rows"
assert max(map(len, plain)) <= 48
assert all(re.search(r": \d+ MiB / \d+ MiB \(\d+%\)$", line) for line in plain[24:27])
assert "/apex/" not in raw and "/vendor" not in raw
assert "\x1b[40m" in raw and "\x1b[107m" in raw
print(sys.argv[1], "passed")
