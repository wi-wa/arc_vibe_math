#!/usr/bin/env python3
"""Check markdown for broken links and unbalanced math, and MASTER for structure and numbering.

Usage:
    tools/lint.py                 check MASTER/
    tools/lint.py PATH [PATH ...] check the markdown files at PATH (files or directories),
                                  for example your own working directory

Checks on every file:
  - each [[link]] resolves: to a MASTER item by slug, to a markdown file among those
    being checked by name, or to a path from the repository root (or from the file's folder);
  - $ and $$ math delimiters balance in each paragraph (warning).
Further checks on MASTER items (files in MASTER/definitions, theorems, CONJECTURES):
  - no two items share a slug;
  - required sections exist: theorems STATEMENT and PROOF, conjectures STATEMENT and
    MOTIVATION, definitions RELATION TO MOTIVATION;
  - theorems and conjectures declare a number (**Theorem 12.**), with no number used twice;
  - link labels such as "Theorem 12" or "Definition 14" agree with the target's number,
    and every label names one number per item;
  - the dependency graph has no cycles (warning).

Exits with status 1 if there are errors; warnings alone exit 0.
"""
import os
import signal
import re
import sys

sys.dont_write_bytecode = True  # tools/ is read-only: no __pycache__ there
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mdlib  # noqa: E402


class Report(object):
    def __init__(self):
        self.errors = []
        self.warnings = []

    def error(self, where, message):
        self.errors.append("%s: %s" % (where, message))

    def warn(self, where, message):
        self.warnings.append("%s: %s" % (where, message))


def collect(paths):
    files = []
    for path in paths:
        if os.path.isdir(path):
            for dirpath, dirnames, filenames in os.walk(path):
                dirnames[:] = sorted(d for d in dirnames if not d.startswith("."))
                files.extend(os.path.join(dirpath, n) for n in sorted(filenames) if n.endswith(".md"))
        elif path.endswith(".md") and os.path.isfile(path):
            files.append(path)
        else:
            sys.exit("lint.py: not a markdown file or directory: %s" % path)
    return [os.path.abspath(f) for f in files]


def check_math(item, report):
    text = re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), item.text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    if text.count("$$") % 2:
        report.warn(item.rel, "odd number of $$ delimiters")
        return
    text = re.sub(r"\$\$.*?\$\$", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    line = 1
    for paragraph in re.split(r"(\n\s*\n)", text):
        if paragraph.strip() and len(re.findall(r"(?<!\\)\$", paragraph)) % 2:
            report.warn("%s:%d" % (item.rel, line + len(paragraph) - len(paragraph.lstrip("\n"))),
                        "odd number of $ delimiters in this paragraph")
        line += paragraph.count("\n")


def check_links(item, master_slugs, local_stems, report):
    for link in item.links:
        where = "%s:%d" % (item.rel, link.line)
        if not link.target:
            report.error(where, "empty link target")
        elif "/" in link.target:
            if not mdlib.resolve_path(link.target, os.path.dirname(item.path)):
                report.error(where, "link target does not exist: %s" % link.target)
        elif link.target not in master_slugs and link.target not in local_stems:
            report.error(where, "no MASTER item or checked file named %s" % link.target)


def check_master(items, report):
    table = mdlib.by_slug(items)
    for slug, same in sorted(table.items()):
        if len(same) > 1:
            report.error(slug, "slug used by several files: " + ", ".join(i.rel for i in same))

    claimed = {}
    for item in items:
        if item.kind == "other":
            continue
        titles = [s.title for s in item.sections]
        for required in mdlib.REQUIRED_SECTIONS[item.kind]:
            if required not in titles:
                report.error(item.rel, "missing section '# %s'" % required)
        if item.kind == "definition" and not item.title:
            report.error(item.rel, "a definition starts with a '# Title' heading")
        if item.kind in ("theorem", "conjecture"):
            if not item.declared:
                report.error(item.rel, "no declared number such as **Theorem 12.** in the statement")
            else:
                word, number = item.declared
                key = (mdlib.NUMBER_FAMILY.get(word, word), number)
                claimed.setdefault(key, []).append(item)
    for (family, number), same in sorted(claimed.items()):
        if len(same) > 1:
            report.error("%s %d" % (family, number),
                         "declared by several files: " + ", ".join(i.rel for i in same))

    # Labels: "Theorem 12" must match the target's declaration; undeclared targets
    # (definitions) must be called by one number, and no number by two targets.
    numbers_used = {}
    for item in items:
        for link in item.links:
            if not link.label or link.target not in table:
                continue
            target = table[link.target][0]
            for m in mdlib.LABEL_RE.finditer(link.label):
                used = (m.group(1), int(m.group(2)))
                where = "%s:%d" % (item.rel, link.line)
                if target.declared and used != target.declared:
                    report.error(where, "label '%s %d' but %s declares %s %d"
                                 % (used + (target.slug,) + target.declared))
                elif not target.declared:
                    numbers_used.setdefault(target.slug, {}).setdefault(used, []).append(where)
    owners = {}
    for slug, used in sorted(numbers_used.items()):
        if len(used) > 1:
            report.error(slug, "called by different numbers: " + "; ".join(
                "%s %d at %s" % (w, n, places[0]) for (w, n), places in sorted(used.items())))
        for key in used:
            owners.setdefault(key, set()).add(slug)
    for (word, number), slugs in sorted(owners.items()):
        if len(slugs) > 1:
            report.error("%s %d" % (word, number), "label used for several items: " + ", ".join(sorted(slugs)))

    for cycle in mdlib.find_cycles(mdlib.dependency_graph(items)):
        report.warn("dependency cycle", " <-> ".join(cycle))


def main(argv):
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    paths = argv or [mdlib.MASTER_DIR]
    files = collect(paths)
    master = mdlib.master_items()
    master_by_path = dict((i.path, i) for i in master)
    checked = [master_by_path.get(f) or mdlib.Item(f) for f in files]
    master_slugs = set(i.slug for i in master)
    local_stems = set(i.slug for i in checked)

    report = Report()
    for item in checked:
        check_links(item, master_slugs, local_stems, report)
        check_math(item, report)
    if any(i.path in master_by_path for i in checked):
        check_master(master, report)  # numbering is global, so check all of MASTER

    for line in report.errors:
        print("ERROR   " + line)
    for line in report.warnings:
        print("WARNING " + line)
    print("%d file(s) checked: %d error(s), %d warning(s)"
          % (len(checked), len(report.errors), len(report.warnings)))
    return 1 if report.errors else 0


if __name__ == "__main__":
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # quiet when piped into head
    sys.exit(main(sys.argv[1:]))
