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
otherwise; when `--remote` is omitted, the project's `GIT_DEFAULT_REMOTE` is used.

Project commands dispatch to every repository in the project concurrently via `asyncio.gather` (see
`SmartProject.afetch`/`aprune`/`apull` in `smartgit.core`), so the command's total time tracks the slowest repo
rather than the sum of all of them.

## `smartgit config` — inspect the resolved configuration

```bash
smartgit config show [--path/--no-path] [--config/--no-config]
```

Prints the configuration file paths that were loaded (`--path` is on by default) and, with `--config`, the
fully-resolved configuration as JSON (off by default). Note this `--config` flag belongs to `config show` and is
unrelated to the global `--config PATH` option above.
