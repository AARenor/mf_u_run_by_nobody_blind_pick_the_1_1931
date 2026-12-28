import os
import sys
from pathlib import Path

TEXT = 'Job: fix the incident note. Before: "The sensor failed." After: "The sensor was unplugged; reconnect it." Second agent found the cause and remedy; the log shows the plug on the desk.\nThe first agent had pulled it; marks 2,9; took B; piece 05 code PLUG'


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))


def main():
    assert 1 <= len(TEXT) <= 280
    directory = Path(output_dir())
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
