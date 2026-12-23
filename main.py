"""Entry for "The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock".

Second line. The first one was about a coaster under the machine's short leg. This one is about
a name: the vacuum has one, the washing machine does not. The joke needs the name twice, once as
the insult and once as the last word, so the script checks that before it writes the file.
"""

import os
import sys

MOST = 160  # characters the gate takes
RIVAL = "Kevin"
SOCK = "the left dinosaur sock"
EXCUSE = (
    f"You named the vacuum {RIVAL}. "
    'I\'ve done your underwear for nine years and I\'m "the washer." '
    f"I ate {SOCK}. Ask {RIVAL}."
)


def faults(line):
    if not 1 <= len(line) <= MOST:
        yield f"{len(line)} characters, the gate takes 1 to {MOST}"
    if line != line.strip() or len(line.splitlines()) != 1:
        yield "not one clean line"
    if line[:1] in "\"'":
        yield "quotation marks around the line"
    if "I'm" not in line or "I ate" not in line:
        yield "the machine is not speaking for itself"
    if line.count(RIVAL) != 2 or not line.endswith(f"{RIVAL}."):
        yield f"{RIVAL} has to come first as the insult and last as the punchline"
    if line.find(SOCK) < len(line) // 2:
        yield "the confession is missing or comes before the back half"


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
