# Floability backpack template

A hello-world [Floability](https://floability.readthedocs.io) backpack.
It stages 2 small text files shipped inside the backpack.
Then it sends one TaskVine task per file. Each task returns word count, line count and longest word.

```bash
floability execute --backpack . --entrypoint hello-world.py
```

## Layout

```text
hub.yml                    submission info: name, description, license, entrypoint (not copied to the new repo)
workflow/hello-world.py    the TaskVine program
software/environment.yml   conda environment
data/data.yml              data to stage
data/files/                text files shipped inside the backpack
compute/compute.yml        TaskVine workers
```

## Propose a new backpack

1. Fork this repo.
2. Replace the hello-world files with your backpack. Keep the layout.
3. In `hub.yml`, set `name` (becomes `floability-hub/<name>`), `description`, `license` and `entrypoint`.
4. Open a pull request to this repo. Checks run automatically.
5. A hub coordinator reviews it. If accepted, a bot creates `floability-hub/<name>`
   from your PR and invites you as its owner (admin).
6. Your PR is closed, not merged. This repo stays a clean template.

The `do-not-merge` check stays yellow on every submission. That is expected.
