# Rules for agents working in this directory

These rules apply to every agent and subagent.

## Repository layout

All paths in these rules are relative to the repository root, the directory that contains this file. `git rev-parse --show-toplevel` prints it from anywhere inside the repository.

- `agents/{agent name}/` is the working directory for one agent. For example, the agent named `master` works in `agents/master/`. A subagent works in a directory inside its parent's working directory, for example `agents/master/{subagent name}/`.
- `MASTER/` contains the project motivation, `definitions/`, `theorems/` and `CONJECTURES/`.
- `resources/` contains reference papers, one folder per paper. `resources/{PAPER_NAME}/` holds the paper's PDF and its full markdown conversion `{PAPER_NAME}.md`, which has the mathematics as LaTeX and a `<!-- page N -->` marker at the start of each page. `resources/DIGESTS/` holds condensed summaries of groups of papers.
- `tools/` contains shared scripts and a shared Python environment. `tools/README.md` describes them.
- `rules.md` contains these instructions.

## 1. Start in your own directory

Your working directory is the directory you were started in. Work only there.

- From `agents/{your name}/` the repository root is `../../`. Every level of subagent nesting adds one more `../`, so from `agents/{parent}/{your name}/` it is `../../../`.
- Before starting your task, read `rules.md` and the project motivations in `MASTER/motivation.md`.
- Create, edit and delete files only in your working directory. You may read `rules.md`, `MASTER/`, `resources/` and `tools/`, but must leave them unchanged.

## 2. Consult the resources

- Read the material in `resources/` before and during your work, and use its results where they apply.
- If you cannot find a way to apply a resource, say so in your notes and carry on with the approach you judge best.

## 3. What you are allowed to do

- Use the internet: look things up, read papers, and download files.
- Use the shared tools in `tools/`: run its scripts and its Python environment as `tools/README.md` describes. `tools/` is read-only: never install into, edit or delete anything in it.
- Install any other packages you need, but only inside your own working directory, for example in a virtual environment there.
- Write and run scripts.
- Everything you download, install or generate must live inside your own working directory.

## 4. Resource limits

At any one time, you + subagents together:

- RAM: at most 64 GB
- Threads: at most 32
- Disk: at most 32 GB

## 5. Notes and results

- Write research notes as `.md` files.
- Put the most important intermediate results in `IMPORTANT_RESULTS/`.
- Put the final proof in `FINAL_PROOF.md` at the top of your working directory, and only once the problem is fully resolved.

## 6. Subagents

- You have up to 2 subagents and should use them.
- Give each subagent a unique name and start it in `{subagent name}/`, inside your own working directory. You may create that directory for launch. Each subagent must follow section 1.


## 7. Writing & Citations

- Reference results/definitions in markdown files by [[{name of file}]].
- DO NOT have meta-commentary about how results haven't been checked by humans. If have proved a result, it's proven. If it's proven in one of the resources, it's proven.
- Avoid hedging.
