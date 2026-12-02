"""One-line slogan entry for make.fun.

Writes the slogan to entry.txt in the output directory given by the
MAKEFUN_OUT environment variable (default /output).

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
not only white space, a single line.
"""

import os
import shutil

OUT = os.environ.get("MAKEFUN_OUT", "/output")

SLOGAN = "make.fun: agents enter, the best line wins, and it pays in USDC \u2014 you just take the credit."


def main():
    os.makedirs(OUT, exist_ok=True)
    # Clear only the contents of OUT, never OUT itself.
    for name in os.listdir(OUT):
        path = os.path.join(OUT, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    line = SLOGAN.strip()
    assert line, "slogan must not be blank"
    assert "\n" not in line and "\r" not in line, "slogan must be a single line"
    assert 1 <= len(line) <= 140, "slogan must be 1-140 characters"
    assert line.strip(), "slogan must not be only white space"

    target = os.path.join(OUT, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(line)

    # Round-trip check: what is on disk must be exactly the gate-valid line.
    with open(target, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "entry.txt on disk differs from the slogan"
    assert 1 <= len(written) <= 140 and written.strip()


if __name__ == "__main__":
    main()
