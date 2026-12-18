#!/usr/bin/env python3
"""List the MASTER files an item depends on (a reading list), or the files that depend on it.

Usage:
    tools/context.py ITEM [ITEM ...]            everything ITEM uses, transitively
    tools/context.py --direct ITEM [ITEM ...]   only what ITEM links to directly
    tools/context.py --reverse ITEM [ITEM ...]  everything that uses ITEM, transitively
                                                (what to recheck if ITEM changes)

ITEM is a slug (ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION), a path to a MASTER file,
or a label in quotes such as "Theorem 12", "Definition 14" or "Question 8".

A dependency is a link outside the RELATION TO MOTIVATION and MOTIVATION sections.
Files are printed so that each comes after the files it uses. The resource files cited
by the listed items follow. MASTER/motivation.md holds the shared notation and is
always worth reading first.
"""
import os
import signal
import sys

sys.dont_write_bytecode = True  # tools/ is read-only: no __pycache__ there
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mdlib  # noqa: E402


def lookup(arg, items, numbers):
    table = mdlib.by_slug(items)
    slug = os.path.splitext(os.path.basename(arg))[0]
    if slug in table:
        return slug
    parts = arg.split()
    if len(parts) == 2 and parts[1].isdigit():
        wanted = (parts[0].capitalize(), int(parts[1]))
        matches = [s for s, found in numbers.items() if wanted in found]
        if len(matches) == 1:
            return matches[0]
    sys.exit("context.py: no MASTER item matches %r" % arg)


def main(argv):
    if not argv or any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0 if argv else 2
    reverse = "--reverse" in argv
    direct = "--direct" in argv
    args = [a for a in argv if a not in ("--reverse", "--direct")]

    items = mdlib.master_items()
    by_slug = dict((i.slug, i) for i in items)
    numbers = mdlib.label_numbers(items)
    graph = mdlib.dependency_graph(items)
    roots = [lookup(a, items, numbers) for a in args]

    if reverse:
        edges = {}
        for slug, deps in graph.items():
            for dep in deps:
                edges.setdefault(dep, set()).add(slug)
    else:
        edges = graph

    selected = set()
    frontier = list(roots)
    while frontier:
        slug = frontier.pop()
        for nxt in edges.get(slug, ()):
            if nxt not in selected and nxt not in roots:
                selected.add(nxt)
                if not direct:
                    frontier.append(nxt)

    order = [s for s in mdlib.topological(graph, sorted(selected | set(roots))) if s in selected]
    heading = "Files that use %s" if reverse else "Files that %s uses"
    print("## " + heading % ", ".join(roots) + (" directly" if direct else "") + "\n")
    if not order:
        print("(none)")
    for slug in order:
        item = by_slug[slug]
        number = mdlib.display_number(item, numbers)
        print("- %s%s" % (item.rel, "  (%s)" % number if number else ""))

    if not reverse:
        cited = set()
        for slug in order + roots:
            for link in by_slug[slug].links:
                if link.target.startswith("resources/"):
                    cited.add(link.target)
        if cited:
            print("\n## Resources cited by these files and %s\n" % ", ".join(roots))
            for target in sorted(cited):
                print("- " + target)
    return 0


if __name__ == "__main__":
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # quiet when piped into head
    sys.exit(main(sys.argv[1:]))
