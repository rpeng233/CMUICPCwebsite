#!/usr/bin/env python3
"""Input validator for Problem M.  Usage: validator.py < file.in  (exit 0 = valid)
or validator.py file1.in file2.in ..."""
import re
import sys

LIM = 300000


def check(data: bytes) -> None:
    assert data.endswith(b"\n"), "missing final newline"
    lines = data[:-1].split(b"\n")
    assert re.fullmatch(rb"[1-9][0-9]*", lines[0]), "bad T"
    t = int(lines[0])
    assert 1 <= t <= LIM, "T out of range"
    assert len(lines) == t + 1, "wrong number of lines"
    total = 0
    for s in lines[1:]:
        assert re.fullmatch(rb"[a-z-]+", s), "bad operation string"
        total += len(s)
    assert total <= LIM, "sum of n too large"


if __name__ == "__main__":
    if len(sys.argv) > 1:
        for f in sys.argv[1:]:
            try:
                check(open(f, "rb").read())
            except AssertionError as e:
                print(f"{f}: INVALID: {e}")
                sys.exit(1)
        print(f"{len(sys.argv) - 1} files valid")
    else:
        check(sys.stdin.buffer.read())
