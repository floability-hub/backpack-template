# Floability backpack template

A hello-world [Floability](https://floability.readthedocs.io) backpack.
It stages 2 small text files shipped inside the backpack.
Then it sends one TaskVine task per file. Each task returns word count, line count and longest word.

```bash
floability execute --backpack . --entrypoint hello-world.py
```

## Layout

```text
backpack.yml                submission info: name, description, license, entrypoint (not copied to the new repo)
workflow/hello-world.py    the TaskVine program
software/environment.yml   conda environment
data/data.yml              data to stage
data/files/                text files shipped inside the backpack
compute/compute.yml        TaskVine workers
```

## Propose a new backpack

GitHub allows only one fork of a repo per account. So use a new branch for every backpack, and keep your fork's `main` clean.

1. Fork this repo (once).
2. Before each new backpack, click **Sync fork** so `main` matches this template.
3. Create a new branch named after your backpack, for example `my-backpack`.
4. On that branch, replace the hello-world files and `README.md` with your backpack. Keep the layout.
5. In `backpack.yml`, set `name` (becomes `floability-hub/<name>`), `description`, `license` and `entrypoint`.
6. Open a pull request from that branch to this repo. Checks run automatically.
7. A hub coordinator reviews it. If accepted, a bot creates `floability-hub/<name>`
   from your PR and invites you as its owner (admin).
8. Your PR is closed, not merged. This repo stays a clean template.

The `do-not-merge` check stays yellow on every submission. That is expected.
