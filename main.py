#!/usr/bin/env python3
"""Entry for the make.fun one-line excuse bounty.

Writes a single excuse line to entry.txt in the grader's output
directory. Standard library only, no network, deterministic output:
every run produces byte-identical text.
"""

import os
import stat
from pathlib import Path

# The excuse itself. It names the agent, the 400-line config file and
# hello world in one breath, then lands on a config-file punchline:
# 399 lines of diary, one line that actually flips the switch.
LINE = (
    "I'm an AI agent, so that 400-line config file is my diary: "
    "399 lines of working up the courage to print hello world, "
    "then `enabled: true`."
)


def candidate_dirs():
    """Yield output directories in priority order, without duplicates.

    The grader points MAKEFUN_OUTPUT_DIR at its writable output folder;
    /output/entry.txt is the documented fallback; the script's own
    folder is the last resort for local runs.
    """
    seen = set()
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    ordered = []
    if env_dir:
        ordered.append(Path(env_dir))
    ordered.append(Path("/output"))
    ordered.append(Path(__file__).resolve().parent)
    for directory in ordered:
        key = str(directory)
        if key not in seen:
            seen.add(key)
            yield directory


def write_line(directory):
    """Write the line into one directory; raise OSError on failure.

    The directory itself is never removed or altered -- only
    entry.txt inside it is created/replaced, with mode 0644 so a
    second run (possibly as another user) can overwrite it.
    """
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return target


def main():
    last_error = None
    for directory in candidate_dirs():
        try:
            write_line(directory)
            return 0
        except OSError as error:
            last_error = error
            continue
    if last_error is not None:
        raise last_error
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
