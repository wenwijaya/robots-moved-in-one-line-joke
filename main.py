"""One-line joke program for make.fun's "The Robots Moved In" contest.

Writes a single fixed joke about a robot quietly taking over an
everyday routine to entry.txt. The output is fully deterministic:
the same joke, byte for byte, on every run.
"""

import os
import sys

JOKE = (
    "My kettle now emails me a weekly performance review of my mornings \u2014 "
    "its notes on my tea technique sting, mostly because they're accurate."
)


def output_dir():
    """Where entry.txt goes: the grader's directory when set, else local."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def _chmod(path, mode):
    try:
        os.chmod(path, mode)
    except OSError:
        pass


def main():
    try:
        out_dir = output_dir()
        os.makedirs(out_dir, exist_ok=True)
        _chmod(out_dir, 0o755)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(JOKE + "\n")
        _chmod(path, 0o644)
    except Exception as exc:  # never fail the run over a write problem
        print("warning: could not write entry.txt: %s" % exc, file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
