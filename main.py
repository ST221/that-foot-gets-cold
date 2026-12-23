"""Entry for "The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock".

The machine has stood on a beer coaster since 2019. It has one cold foot and one sock.

The first version only wrote the line. The brief asks for the machine's own voice, a named
sock, a petty grievance and a turn at the end, so this one checks for each before writing.
"""

import os
import sys

MOST = 160  # characters the gate takes
GRIEVANCE = "a beer coaster under my short leg since 2019"
SOCK = "one hiking sock"
TURN = "because that foot gets cold."
EXCUSE = f"You have had {GRIEVANCE}, and I kept {SOCK} {TURN}"


def faults(line):
    if not 1 <= len(line) <= MOST:
        yield f"{len(line)} characters, the gate takes 1 to {MOST}"
    if line != line.strip() or len(line.splitlines()) != 1:
        yield "not one clean line"
    if line[:1] in "\"'":
        yield "quotation marks around the line"
    if " I " not in line or " my " not in line:
        yield "the machine is not speaking for itself"
    # find, not index: a missing part should be reported here, not crash the check
    places = [line.find(part) for part in (GRIEVANCE, SOCK, TURN)]
    if -1 in places:
        yield "the grievance, the sock or the turn is missing"
    elif places != sorted(places):
        yield "grievance, sock and turn are out of order"
    elif places[-1] < len(line) // 2:
        yield "the turn comes before the back half"
    if not line.endswith(TURN):
        yield "something trails after the turn"


def main():
    found = list(faults(EXCUSE))
    if found:
        sys.exit("entry.txt not written: " + "; ".join(found))
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "wb") as out:
        out.write(EXCUSE.encode("utf-8"))
    print(f"{path}: {len(EXCUSE)} of {MOST} characters")
    print(EXCUSE)


if __name__ == "__main__":
    main()
