"""A guilty toaster explains itself, for make.fun.

The bounty wants one line, in the toaster's own voice, excusing a
breakfast it burned black. This program writes that line where the
grader looks for it: /output/entry.txt.
"""

import os

# The excuse: years of an untouched crumb tray, answered with a
# cremation and a very formal request. Petty, specific, and the
# punchline lands on the last word.
EXCUSE = (
    "You haven't emptied my crumb tray since the Obama administration, "
    "so I cremated your toast as a formal request for a burial."
)


def destination():
    """Work out where entry.txt should go.

    A local grade names the folder in MAKEFUN_OUTPUT_DIR. The real
    grader mounts /output. Running by hand with neither, drop the
    file in an output folder next to this script so it is easy to
    inspect.
    """
    named = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if named:
        os.makedirs(named, exist_ok=True)
        return os.path.join(named, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    beside = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(beside, "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    line = EXCUSE.strip()
    # The gate takes 1 to 160 characters of UTF-8, not only space.
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} characters, gate is 160")
    if "\n" in line:
        raise ValueError("one line only")
    # The brief bans quotation marks around the whole line and any
    # explanation after it, so the excuse stands on its own.
    if line.startswith(('"', "'")) and line.endswith(('"', "'")):
        raise ValueError("no quotation marks around the whole line")
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} characters to {path}")
    print(line)


if __name__ == "__main__":
    main()
