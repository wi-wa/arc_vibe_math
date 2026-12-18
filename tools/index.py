#!/usr/bin/env python3
"""Print an overview of MASTER: one line per item with its number, slug and first sentence.

Usage:
    tools/index.py                      all items
    tools/index.py --kind theorem       only definitions, theorems or conjectures

Numbers of definitions are taken from how other files label links to them, since
definition files do not declare a number. Output is markdown on standard output.
"""
import os
import signal
import sys

sys.dont_write_bytecode = True  # tools/ is read-only: no __pycache__ there
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mdlib  # noqa: E402

HEADINGS = {"definition": "Definitions", "theorem": "Theorems", "conjecture": "Conjectures and questions"}


def sort_key(item, numbers):
    number = item.declared[1] if item.declared else None
    if number is None:
        found = numbers.get(item.slug, set())
        if len(found) == 1:
            number = next(iter(found))[1]
    return (number is None, number or 0, item.slug)


def main(argv):
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    kinds = list(HEADINGS)
    if argv[:1] == ["--kind"] and len(argv) == 2 and argv[1] in HEADINGS:
        kinds = [argv[1]]
    elif argv:
        sys.exit("usage: tools/index.py [--kind definition|theorem|conjecture]")

    items = mdlib.master_items()
    numbers = mdlib.label_numbers(items)
    for kind in kinds:
        group = sorted((i for i in items if i.kind == kind), key=lambda i: sort_key(i, numbers))
        print("## %s (%d)\n" % (HEADINGS[kind], len(group)))
        for item in group:
            number = mdlib.display_number(item, numbers)
            head = "**%s** " % number if number else ""
            title = " (%s)" % item.title if item.title else ""
            print("- %s[[%s]]%s: %s" % (head, item.slug, title, mdlib.first_sentence(item)))
        print()
    return 0


if __name__ == "__main__":
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # quiet when piped into head
    sys.exit(main(sys.argv[1:]))
