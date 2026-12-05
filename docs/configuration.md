# Configuration

SmartGit reads a JSON configuration file (`smartgit.config.json` by default) describing global properties, standalone
repositories, and projects. To create one, copy
[`smartgit.config.example.json`](generated/schema/smartgit.config.example.json) and edit it. The
[JSON Schema](generated/schema/smartgit.config.schema.json) next to it can be used for editor validation and
completion. At least one of `repos` or `projects` must be defined.

## Locating the config file

On startup SmartGit resolves a config file in this order:

1. `--config <path>` passed explicitly to the CLI
2. `SMARTGIT_CONFIG_PATH` environment variable
3. `smartgit.config.json` in the current working directory
4. `smartgit.config.json` in the SmartGit directory itself (the repository root, when running from a clone)

`smartgit config show` prints which file was loaded.

An optional dotenv file (`smartgit.config.env` by default, resolved the same way via `SMARTGIT_DOTENV_PATH`) can
override any property using the `GIT_` prefix (e.g. `GIT_DEFAULT_REMOTE=upstream`).

## Example `smartgit.config.json`

```json
{
    "properties": {
        "GIT_ROOT": "C:/Users/example/workspace",
        "GIT_REMOTE_BASE_URL": "https://github.com/my-org",
        "GIT_SUBMODULE_INIT": true
    },
    "repos": {
        "my-repo": {
            "properties": {
                "GIT_READONLY_MODE": true
            }
        }
    },
    "projects": {
        "my-project": {
            "repos": {
                "this-repo": null,
                "that-repo": null
            },
            "properties": {
                "GIT_FETCH_JOBS": 5,
                "GIT_SUBMODULE_INIT": true
            }
        }
    }
}
```

- `repos` — standalone repositories, each with an optional property override. A `null` value inherits the resolved
  global properties.
- `projects` — named groups of repositories. Each project can override properties for itself and for the repos it
  lists; a project-listed repo not otherwise found reuses the matching entry from the global `repos` section.
- `properties` — the base property set, cascaded down to every project and repo unless overridden.

Properties cascade **global → project → repository**, with the most specific scope winning on conflicts.

## Properties

| Property               | Type      | Default            | Description                                                                  |
|------------------------|-----------|--------------------|------------------------------------------------------------------------------|
| `GIT_ROOT`             | path      | current directory  | Base directory under which repositories are located or cloned.               |
| `GIT_REMOTE_BASE_URL`  | string    | —                  | Base URL used to derive a clone URL: `<GIT_REMOTE_BASE_URL>/<repo-name>.git`.|
| `GIT_DEFAULT_REMOTE`   | string    | `origin`           | Remote used when a command does not specify one.                             |
| `GIT_DEFAULT_BRANCH`   | string    | `main`             | Branch used when a command or config entry does not specify one.             |
| `GIT_SUBMODULE_INIT`   | bool      | `false`            | Initialize submodules after clone / smart-init.                              |
| `GIT_FETCH_JOBS`       | int       | `5`                | Parallel jobs for submodule updates, and for `git fetch --all` when no remote is named. |
| `GIT_READONLY_MODE`    | bool      | `false`            | Blocks `repo create-branch` and `repo delete-branch` on this scope. Fetch, pull, prune and init are not affected. |

`GIT_ROOT` is created if it does not exist. The clone URL is always `<GIT_REMOTE_BASE_URL>/<repo-name>.git`, so
the base URL can be an HTTPS or SSH prefix (for example `git@github.com:my-org`).

Write paths in JSON with forward slashes (`"C:/Users/me/workspace"`) or escaped backslashes
(`"C:\\Users\\me\\workspace"`). SmartGit calls your installed `git`, so clone authentication (credential helper,
SSH agent, tokens) is whatever your `git` is already set up with.

A repo/project name that is *not* found in `repos` or any `projects.<name>.repos` list falls back to sensible
defaults derived from the current working directory.

See also: [CLI command reference](cli-reference.md) · [Logging](logging.md)
