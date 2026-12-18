"""Parsing shared by lint.py, index.py and context.py.

MASTER items are the markdown files under MASTER/definitions, MASTER/theorems and
MASTER/CONJECTURES. An item's slug is its file name without `.md`; `[[SLUG]]` or
`[[SLUG|label]]` links to it. A link inside a section titled RELATION TO MOTIVATION or
MOTIVATION is context. Every other link from one item to another is a dependency.

Standard library only, compatible with Python 3.6.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER_DIR = os.path.join(ROOT, "MASTER")
KIND_BY_FOLDER = {"definitions": "definition", "theorems": "theorem", "CONJECTURES": "conjecture"}
KIND_ORDER = ("definition", "theorem", "conjecture", "other")
CONTEXT_SECTIONS = ("RELATION TO MOTIVATION", "MOTIVATION")
REQUIRED_SECTIONS = {
    "theorem": ("STATEMENT", "PROOF"),
    "conjecture": ("STATEMENT", "MOTIVATION"),
    "definition": ("RELATION TO MOTIVATION",),
}
# Conjectures and questions share one counter, as in MASTER today.
NUMBER_FAMILY = {"Conjecture": "Conjecture/Question", "Question": "Conjecture/Question"}

LINK_RE = re.compile(r"\[\[([^\]|#]*)(#[^\]|]*)?(?:\|([^\]]*))?\]\]")
LABEL_WORDS = r"(Theorem|Conjecture|Question|Lemma|Proposition|Corollary|Definition)"
DECLARED_RE = re.compile(r"\*\*" + LABEL_WORDS + r"\s+(\d+)\.\*\*")
LABEL_RE = re.compile(r"\b" + LABEL_WORDS + r"\s+(\d+)\b(?!\.\d)")
H1_RE = re.compile(r"^# (.+?)\s*$")


class Link(object):
    def __init__(self, target, anchor, label, line, section):
        self.target = target.strip()
        self.anchor = anchor
        self.label = label
        self.line = line
        self.section = section

    def is_context(self):
        return self.section in CONTEXT_SECTIONS


class Section(object):
    def __init__(self, title, line):
        self.title = title
        self.line = line
        self.lines = []

    @property
    def body(self):
        return "\n".join(self.lines)


def split_sections(text):
    """Split at level-1 headings that are outside $$ blocks and code fences."""
    sections = [Section(None, 1)]
    in_display = in_fence = False
    for number, line in enumerate(text.split("\n"), 1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
        elif not in_fence and stripped.count("$$") % 2 == 1:
            in_display = not in_display
        match = H1_RE.match(line)
        if match and not in_display and not in_fence:
            sections.append(Section(match.group(1), number))
        else:
            sections[-1].lines.append(line)
    if sections[0].title is None and not sections[0].body.strip():
        sections.pop(0)
    return sections


MATH_RE = re.compile(r"\$\$.*?\$\$|(?<!\\)\$(?:\\.|[^$\\\n])+?\$", re.S)


def mask_math(text):
    """Blank out $...$ and $$...$$ (keeping line breaks), so [[x]] in LaTeX is not a link."""
    return MATH_RE.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), text)


def find_links(sections):
    links = []
    for section in sections:
        for offset, line in enumerate(mask_math(section.body).split("\n")):
            for m in LINK_RE.finditer(line):
                links.append(Link(m.group(1), m.group(2), m.group(3),
                                  section.line + 1 + offset, section.title))
    return links


class Item(object):
    """One markdown file: a MASTER item, motivation.md, or a note being linted."""

    def __init__(self, path):
        self.path = os.path.abspath(path)
        self.rel = os.path.relpath(self.path, ROOT)
        self.slug = os.path.splitext(os.path.basename(path))[0]
        folder = os.path.basename(os.path.dirname(self.path))
        in_master = self.path.startswith(MASTER_DIR + os.sep)
        self.kind = KIND_BY_FOLDER.get(folder, "other") if in_master else "other"
        with open(self.path, encoding="utf-8") as f:
            self.text = f.read()
        self.sections = split_sections(self.text)
        self.links = find_links(self.sections)
        m = DECLARED_RE.search(self.text)
        self.declared = (m.group(1), int(m.group(2))) if m else None
        self.title = None
        if self.kind == "definition" and self.sections and self.sections[0].title not in CONTEXT_SECTIONS:
            self.title = self.sections[0].title

    def section(self, title):
        for s in self.sections:
            if s.title == title:
                return s
        return None


def master_items():
    """All markdown files under MASTER/, sorted by path."""
    items = []
    for dirpath, dirnames, filenames in os.walk(MASTER_DIR):
        dirnames.sort()
        for name in sorted(filenames):
            if name.endswith(".md"):
                items.append(Item(os.path.join(dirpath, name)))
    return items


def by_slug(items):
    table = {}
    for item in items:
        table.setdefault(item.slug, []).append(item)
    return table


def resolve_path(target, base_dir=None):
    """A link target containing '/' is a path from the repository root (or from base_dir)."""
    for start in (ROOT, base_dir):
        if start is None:
            continue
        path = os.path.normpath(os.path.join(start, target))
        for candidate in (path, path + ".md"):
            if os.path.exists(candidate):
                return candidate
    return None


def dependency_graph(items):
    """slug -> set of slugs it depends on (MASTER items only, motivation.md excluded)."""
    slugs = set(i.slug for i in items if i.kind != "other")
    graph = {}
    for item in items:
        if item.kind == "other":
            continue
        graph[item.slug] = set(
            l.target for l in item.links
            if not l.is_context() and l.target in slugs and l.target != item.slug)
    return graph


def label_numbers(items):
    """Numbers each item is called by: declared ones, plus numbers used in link labels.

    Returns slug -> set of (word, number). Definitions declare no number in their file,
    so their numbers come only from how other files label links to them.
    """
    slugs = set(i.slug for i in items)
    numbers = {}
    for item in items:
        if item.declared:
            numbers.setdefault(item.slug, set()).add(item.declared)
    for item in items:
        for link in item.links:
            if link.label and link.target in slugs:
                for m in LABEL_RE.finditer(link.label):
                    numbers.setdefault(link.target, set()).add((m.group(1), int(m.group(2))))
    return numbers


def display_number(item, numbers):
    if item.declared:
        return "%s %d" % item.declared
    found = numbers.get(item.slug, set())
    if len(found) == 1:
        return "%s %d" % next(iter(found))
    return None


def topological(graph, roots):
    """Each slug after the slugs it depends on; cycles are broken arbitrarily."""
    order, seen = [], set()

    def visit(slug):
        if slug in seen:
            return
        seen.add(slug)
        for dep in sorted(graph.get(slug, ())):
            visit(dep)
        order.append(slug)

    for root in roots:
        visit(root)
    return order


def find_cycles(graph):
    """Strongly connected components with more than one node (Tarjan)."""
    index, low, on_stack, stack, result = {}, {}, set(), [], []
    counter = [0]

    def strongconnect(v):
        index[v] = low[v] = counter[0]
        counter[0] += 1
        stack.append(v)
        on_stack.add(v)
        for w in sorted(graph.get(v, ())):
            if w not in index:
                strongconnect(w)
                low[v] = min(low[v], low[w])
            elif w in on_stack:
                low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            component = []
            while True:
                w = stack.pop()
                on_stack.discard(w)
                component.append(w)
                if w == v:
                    break
            if len(component) > 1:
                result.append(sorted(component))

    for v in sorted(graph):
        if v not in index:
            strongconnect(v)
    return result


def first_sentence(item):
    """First sentence of an item's statement (or of a definition's body), links flattened."""
    if item.kind == "definition" and item.sections:
        text = item.sections[0].body
    else:
        section = item.section("STATEMENT")
        text = section.body if section else item.text
    text = LINK_RE.sub(lambda m: m.group(3) or m.group(1), text)
    text = DECLARED_RE.sub("", text).replace("**", "")
    text = re.sub(r"\$\$\s*(.*?)\s*\$\$", lambda m: "$" + m.group(1) + "$", text, flags=re.S)
    text = " ".join(text.split())
    in_math = False
    for i, ch in enumerate(text):
        at_end = i + 1 == len(text) or text[i + 1] == " "
        if ch == "$" and (i == 0 or text[i - 1] != "\\"):
            if in_math and text[:i].rstrip().endswith(".") and at_end:
                return text[:i + 1]  # a sentence ending inside display math
            in_math = not in_math
        elif ch == "." and not in_math and at_end:
            return text[:i + 1]
    return text
