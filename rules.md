# Rules for agents working in this directory

Layout of this directory:

- `resources/`: reference papers and material, read-only.
- `agents/`: one project directory per problem (for example `agents/GUE/`, `agents/ARC/`).
- `writeups/`: write-ups.
- `rules.md`: this file.

These rules apply to every agent and subagent. Your project directory is `agents/<PROBLEM>/`, and relative paths below are relative to it.

## 1. Stay inside your project directory

- Operate only inside your own project directory. Create, edit and delete files there and nowhere else.
- The one exception is `../../resources/`, which you may read but must not modify.

## 2. Consult the resources

- Read the material in `../../resources/` before and during your work, and use its results where they apply.
- If you cannot find a way to apply a resource, say so in your notes and carry on with the approach you judge best.

## 3. What you are allowed to do

- Use the internet: look things up, read papers, and download files.
- Install packages you need.
- Write and run scripts.
- Everything you download, install or generate must live inside your project directory. Put scripts in `scripts/`.

## 4. Resource limits

At any one time, across the main agent and all subagents together:

- RAM: at most 64 GB
- Threads: at most 32
- Disk: at most 32 GB

## 5. Notes and results

- Write research notes as `.md` files.
- Put the most important intermediate results in `IMPORTANT_RESULTS/`.
- Put the final proof in `FINAL_PROOF.md` at the top of your project directory, and only once the problem is fully resolved.

## 6. Subagents

- You have up to 2 subagents and should use them.

## 7. Do not give up

- Keep working until the problem is fully resolved. Do not stop to report that it is open.
