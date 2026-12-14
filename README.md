# Floability backpack template

Use this Hello World template to build your own backpack. An accepted pull request creates a new repository for your backpack in Floability Hub.

Floability stages two text files. TaskVine runs one task per file and reports its word count, line count, and longest word.

Install Floability and run the following commands from the backpack directory. [Installation guide](https://github.com/floability/floability-cli/blob/main/docs/getting-started/installation.md)

### Run the script version

```bash
floability execute --backpack . --entrypoint workflow.py
```

### Run the notebook version

```bash
floability run --backpack . --entrypoint workflow.ipynb
```

Open the JupyterLab link that Floability prints, then run the notebook cells. If `workflow.ipynb` is the only notebook in `workflow/`, omit `--entrypoint`.

When proposing a new backpack, replace the examples with your own workflow. For a notebook, remove `workflow/workflow.py`. For a script, remove `workflow/workflow.ipynb`.

## Layout

```text
backpack.yml               submission settings and optional maintainers
workflow/workflow.py       example TaskVine Python script
workflow/workflow.ipynb    example TaskVine notebook
software/environment.yml   conda environment
data/data.yml              data to stage
data/files/                input files shipped with the backpack
compute/compute.yml        TaskVine workers
```

## Propose a new backpack

1. On GitHub, click **Fork** to create a personal fork.
2. On your fork's `main` branch, click **Sync fork**, then **Update branch** if available.
3. Replace `<your-username>` with your GitHub username. If you already cloned your fork, open its directory and start at `git switch main`.

   ```bash
   git clone "https://github.com/<your-username>/backpack-template.git"
   cd backpack-template
   git switch main
   git pull --rebase origin main
   ```

4. Choose a unique branch name for this submission and replace `<branch-name>` with it.

   ```bash
   git switch -c "<branch-name>"
   ```

5. Put your workflow in `workflow/`. Update the files in `data/`, `software/`, and `compute/` as needed.
6. **Change `name` in `backpack.yml`.** It becomes the repository name in `floability-hub`. Set `description`, `license`, and `entrypoint`. Use your workflow's filename for `entrypoint`.

   To add maintainers, use `maintainers: ["<github-username>"]` with GitHub usernames without `@`. The PR author gets Admin access automatically. Listed users get Maintain access.

7. Write your `README.md`. Briefly explain the purpose of your backpack and what workflow it runs.
8. Run your workflow, then commit and push your branch.

   ```bash
   git add -A
   git commit -m "Propose backpack"
   git push -u origin "<branch-name>"
   ```

9. Open a pull request from `<branch-name>` in your fork into `main` in `floability-hub/backpack-template`. Fill out the pull request template.
10. Once a coordinator accepts your submission, the bot creates `floability-hub/<name>` and closes the pull request. Check GitHub for your invitation.

The `do-not-merge` check stays pending on submission pull requests while they wait for acceptance.
