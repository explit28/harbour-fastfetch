"""Run against the installed package locally, or pass an SDK runner as argv."""
import json
import os
import subprocess
import sys

runner = sys.argv[1:] or ["fastfetch"]
markers = ("SSH_TTY", "SSH_CLIENT", "SSH_CONNECTION")
base = {k: v for k, v in os.environ.items() if k not in markers}
message = "GPU detection skipped over SSH on Sailfish OS"
for marker in markers:
    def run(*args):
        return subprocess.check_output(
            [*runner, "--config", "none", "--structure", "GPU:Memory", *args],
            env={**base, marker: "test"}, text=True, timeout=15)

    text = run("--logo", "none", "--pipe", "true", "--show-errors")
    assert message in text and "Memory:" in text, text
    gpu, memory = json.loads(run("--format", "json"))
    assert gpu.get("error") == message and "result" in memory
    print(marker, "OK")
