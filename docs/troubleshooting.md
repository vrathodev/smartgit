# Troubleshooting

Start with these two commands. Between them they answer most "why did it do that?" questions:

```bash
smartgit config show --config      # which config file was loaded, and what every repo/project resolved to
smartgit -vvv project fetch <name> # the same command with debug logging (see "Reading the logs" below)
```

## `ImportError: Bad git executable`

SmartGit runs your installed `git`, and it isn't on `PATH`. Install Git, open a new terminal, and check that
`git --version` works. If Git lives somewhere unusual, set the `GIT_PYTHON_GIT_EXECUTABLE` environment variable to
the full path of the `git` executable.

## `Error: Project <name> is not configured in <file>` / `Error: Repo <name> is not configured in <file>`

The name you typed isn't in the config file named in the message. Names are case-sensitive and must match a key
under `projects` (for `smartgit project …`) or `repos` (for `smartgit repo --repo …` and `repo init`). Run
`smartgit config show --config` to see what was loaded.

If `<file>` is not the file you expected, see the next entry.

## SmartGit is using the wrong config file

SmartGit takes the first config it finds in this order: `--config`, the `SMARTGIT_CONFIG_PATH` environment
variable, `smartgit.config.json` in the current directory, then `smartgit.config.json` in the SmartGit directory
itself. A leftover file in the current directory silently wins over the one in the SmartGit directory. See
[Locating the config file](configuration.md#locating-the-config-file). Pass `--config <path>` to be explicit.

## Repositories end up in the wrong folder

Repositories are placed under `GIT_ROOT`, which defaults to the directory you run SmartGit from. If you didn't set
`GIT_ROOT` (or it is set at the wrong level), repos are cloned next to wherever you happened to be. Set it under the
top-level `properties`, and check the resolved value for your project with `smartgit config show --config`. A
`GIT_ROOT` set under a project or a repo overrides the top-level one for that scope only.

## A project doesn't pick up the global `properties`

Settings cascade global → project → repository. Check the resolved values with `smartgit config show --config`; the
effective `GIT_ROOT`, `GIT_REMOTE_BASE_URL`, etc. are shown per project and per repo. See
[Configuration](configuration.md).

## Clone or fetch fails: `Error: Cmd('git') failed due to: exit code(128)`

This is Git's own error, passed through. The `stderr:` part of the message says what Git objected to. Typical
causes:

- **Wrong URL.** The clone URL is always `<GIT_REMOTE_BASE_URL>/<repo-name>.git`. Look at the `cmdline:` line in
  the message and open that URL (or run that exact `git clone`) yourself.
- **Authentication.** SmartGit has no credentials of its own. It uses whatever your `git` uses: a credential
  helper, an SSH agent/key, or a token in the URL. If `git clone <url>` works in your terminal, SmartGit's will too.
  For private repos, prefer an SSH base URL such as `git@github.com:my-org` once your key is loaded. Don't put a
  token in `GIT_REMOTE_BASE_URL`: this very error message prints the URL, and it ends up in terminal and CI logs.
- **Repository doesn't exist**, or its name differs from the key in your config.

## `Error: Must specify whether to prune branches and/or tags`

`smartgit project prune` does nothing unless you say what to prune. Add `--branches`, `--tags`, or both.

## "Skipping creation" / branch not created

`repo create-branch` logs a warning and skips if the branch already exists locally or on the remote, and fails if
the base reference isn't a valid branch, commit or tag. A repository (or project) marked `GIT_READONLY_MODE: true`
refuses to create or delete branches.

## A command printed `Error: …` but my script or CI job succeeded

Known limitation: SmartGit currently exits with status `0` even when a command fails, so scripts can't detect
failure from the exit code. Until this is fixed, check the output for `Error:`. See
[Known limitations](../README.md#known-limitations).

## Windows: paths in the config file

JSON treats a backslash as an escape character. Write `"C:/Users/me/workspace"` or `"C:\\Users\\me\\workspace"`,
never `"C:\Users\me\workspace"`.

## Reading the logs

- By default SmartGit prints informational lines to the console and records everything it logs to
  `logs/smartgit.log`, relative to the directory you ran it from. See [Logging](logging.md).
- `-vv` shows INFO and `-vvv` shows DEBUG, which includes every `git` command SmartGit runs. `-q` silences the
  informational lines (errors are still printed).
- The `Failed to load any of the default dotenv configuration sources, skipping` warning is harmless: the dotenv
  file is optional.

## Still stuck?

Open an [issue](https://github.com/vrathodev/smartgit/issues/new/choose) and include the command you ran, your
config with any private names redacted, the output of `smartgit config show`, and the relevant lines from
`logs/smartgit.log` (run with `-vvv`).
