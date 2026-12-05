# CLI Command Reference

```bash
smartgit --help
```

See [Configuration](configuration.md) for how `--config` and properties like `GIT_ROOT`/`GIT_REMOTE_BASE_URL` are
resolved.

## Global options

Apply to every subcommand, and go **before** the subcommand (e.g. `smartgit -vv project fetch my-project`):

| Option              | Description                                                               |
|---------------------|---------------------------------------------------------------------------|
| `--config PATH`     | Path to an explicit SmartGit configuration file.                          |
| `-v`, `-vv`, `-vvv`  | Increase logging verbosity (WARNING / INFO / DEBUG).                     |
| `--quiet`, `-q`     | Suppress all output except errors.                                        |

Short flags: `-b` = `--branch`, `-r` = `--remote`, `-t` = `--tags`. Each `--x/--no-x` toggle also has a short
negation, e.g. `-nt` for `--no-tags`.

## `smartgit repo` — operate on a single repository

```bash
smartgit repo init <repo-name> [--branch BRANCH]
smartgit repo pull [--repo NAME] [--branch BRANCH] [--remote NAME]
smartgit repo create-branch <branch> <create-from> [--repo NAME] [--push/--no-push] [--remote NAME]
smartgit repo delete-branch <branch> [--repo NAME] [--from-remote] [--force/--no-force] [--remote NAME]
```

| Command         | What it does                                                                                       |
|-----------------|----------------------------------------------------------------------------------------------------|
| `init`          | Finds the configured repo under `GIT_ROOT`, or clones it from `GIT_REMOTE_BASE_URL` if missing, then initializes submodules if `GIT_SUBMODULE_INIT` is on. The repo must be configured. |
| `pull`          | Pulls `--branch` from the remote (default: the active branch), switching to it first if needed.   |
| `create-branch` | Creates `<branch>` from `<create-from>` (a branch, commit or tag). Skips if the branch already exists, locally or on the remote. `--push` also pushes it and sets the upstream. Blocked by `GIT_READONLY_MODE`. |
| `delete-branch` | Deletes the branch locally (`-d`; `--force` uses `-D`), and with `--from-remote` on the remote too. Blocked by `GIT_READONLY_MODE`. |

`--repo` is optional for `pull`, `create-branch`, and `delete-branch` — when omitted, SmartGit operates on the Git
repository in the current working directory.

## `smartgit project` — operate on a named group of repositories

```bash
smartgit project init <project-name> [--branch BRANCH]
smartgit project fetch <project-name> [--remote NAME] [--tags/--no-tags]
smartgit project prune <project-name> [--branches/--no-branches] [--tags/--no-tags]
smartgit project pull <project-name> [--branch BRANCH] [--remote NAME]
```

Defaults: `fetch` skips tags (`--no-tags`); `prune` requires at least one of `--branches` or `--tags` and fails
otherwise; when `--remote` is omitted, the project's `GIT_DEFAULT_REMOTE` is used. `pull` without `--branch` pulls
each repository's active branch. `init --branch` switches every repository to that branch after initializing it.

Every project command first makes sure each repository of the project exists, **cloning any that are missing**,
and then runs its operation. So `fetch` or `pull` on a fresh machine also performs the `init`.

Project commands run on every repository in the project concurrently, so the command's total time tracks the
slowest repo rather than the sum of all of them.

## `smartgit config` — inspect the resolved configuration

```bash
smartgit config show [--path/--no-path] [--config/--no-config]
```

Prints the configuration file paths that were loaded (`--path` is on by default) and, with `--config`, the
fully-resolved configuration as JSON (off by default). Note this `--config` flag belongs to `config show` and is
unrelated to the global `--config PATH` option above.

## Examples

```bash
# Use a config that is not in the current directory
smartgit --config ~/configs/work.config.json project fetch backend

# Nightly hygiene: fetch, then drop stale remote-tracking branches and tags
smartgit project fetch backend --tags
smartgit project prune backend --branches --tags

# Check out and update a release branch across the whole project
smartgit project pull backend --branch release/1.2

# Cut a branch from a tag and publish it, for one repository
smartgit repo create-branch hotfix/login v1.2.0 --repo api --push

# Delete a merged branch locally and on the remote (use --force for unmerged work)
smartgit repo delete-branch feature/login --repo api --from-remote

# Inside a repository directory, --repo can be omitted
cd ~/workspace/api && smartgit repo pull
```
