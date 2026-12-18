# Shared tools

Run everything from the repository root. **`tools/` is read-only for agents:** run the scripts and the Python environment, but never install into, edit or delete anything here.

| Tool | What it does |
| --- | --- |
| `tools/lint.py [PATH ...]` | Checks markdown. Every `[[link]]` must resolve and `$`/`$$` must balance. On `MASTER/` it also checks required sections, declared numbers and link labels such as `Theorem 12`, and it reports dependency cycles. With no PATH it checks `MASTER/`. Pass your own directory to check your notes. |
| `tools/index.py [--kind definition\|theorem\|conjecture]` | Prints one line per MASTER item: number, slug, first sentence. A quick overview instead of reading all of MASTER. |
| `tools/context.py ITEM ...` | Reading list for an item: every MASTER file it uses, transitively, in an order where each file comes after what it uses, plus the resources they cite. `--direct` shows only direct links. `--reverse` lists what uses ITEM, i.e. what to recheck if ITEM changes. ITEM is a slug, a path, or a label such as `"Theorem 12"`. |
| `tools/py tools/pdf2md.py PDF ... -o DIR` | Converts PDFs to markdown with the math as LaTeX. See below. |
| `tools/py SCRIPT.py` | Runs Python 3.11 from the shared environment. |

`lint.py`, `index.py` and `context.py` use only the standard library, so `python3 tools/lint.py` works too.

A link in a `# RELATION TO MOTIVATION` or `# MOTIVATION` section counts as context. Any other link from one MASTER item to another counts as a dependency.

## The shared Python environment

`tools/py` runs `tools/.venv`, which has:

- PDF tools: `pymupdf`, `marker-pdf`;
- format conversion: `pypandoc-binary`, which bundles `pandoc`;
- numerics: `numpy`, `scipy`, `sympy`, `mpmath`, `matplotlib`.

`requirements.lock.txt` lists the exact versions.

### Adding packages

Install them inside your own working directory, never into `tools/`. Either keep the shared packages and add yours:

```bash
tools/py -m pip install --target agents/me/pylib SOMEPACKAGE
PYTHONPATH=agents/me/pylib tools/py my_script.py
```

or make a separate environment: `python3.11 -m venv agents/me/venv`.

## Converting PDFs: `pdf2md.py`

```bash
tools/py tools/pdf2md.py paper.pdf other.pdf -o agents/me/papers          # balanced mode (default)
tools/py tools/pdf2md.py paper.pdf -o agents/me/papers --mode fast        # CPU only, seconds
tools/py tools/pdf2md.py paper.pdf -o agents/me/papers --pages 0-9        # first ten pages
```

For each PDF it writes `DIR/<name>.md`, plus `DIR/<name>_images/` when the PDF has figures. Each page starts with `<!-- page N -->`, counted from 1, so you can cite pages.

- **balanced** (default) reads ordinary text from the PDF. Pages with mathematics, tables or scans go to the Surya OCR vision model, which `pdf2md.py` serves with vLLM on an idle GPU. It uses half of one 80 GB GPU and shuts the server down when the command ends. Starting the server takes a few minutes, so convert several PDFs in one command. If no GPU is free, it falls back to fast mode.
- **fast** runs a small ONNX model on the CPU, using about 4 threads. It is quick, but displayed equations are sometimes garbled.

The papers in `resources/` were converted in balanced mode. Each one already has its markdown next to the PDF.

## For the maintainer

`tools/setup.sh` rebuilds everything here that git ignores:

- `.venv`, the shared environment;
- `.venv-vllm`, vLLM for the OCR model server, kept separate because it brings its own torch;
- `.cache`, the model weights.

It installs the pinned versions from the `*.lock.txt` files. To add a package for everyone, add it to `requirements.txt`, delete `requirements.lock.txt` and rerun `tools/setup.sh`.
