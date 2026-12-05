# Quickstart

From zero to a cloned, up-to-date project in four steps. This assumes SmartGit is already installed (see
[Installation](../README.md#installation)) and that `git` works in your terminal.

## 1. Describe your repositories

Create `smartgit.config.json` in the SmartGit directory (or anywhere, and point to it with `--config`, see
[Configuration](configuration.md#locating-the-config-file)):

```json
{
    "properties": {
        "GIT_ROOT": "C:/Users/me/workspace",
        "GIT_REMOTE_BASE_URL": "https://github.com/my-org"
    },
    "repos": {
        "docs-site": null
    },
    "projects": {
        "backend": {
            "repos": { "api": null, "worker": null }
        }
    }
}
```

`GIT_ROOT` is where repositories live on disk and `GIT_REMOTE_BASE_URL` is where missing ones are cloned from
(`<GIT_REMOTE_BASE_URL>/<repo-name>.git`). On Windows use forward slashes (or `\\`) in JSON paths. A `null` repo
simply inherits the properties around it. `docs-site` is a standalone repository that belongs to no project
(`smartgit repo init docs-site` clones it); `backend` is a project made of two repositories.

## 2. Check what SmartGit sees

```bash
smartgit config show --config      # the config file that was loaded, and the fully resolved configuration
```

## 3. Clone and keep the project up to date

```bash
smartgit project init backend      # clones `api` and `worker` into GIT_ROOT (skips any that already exist)
smartgit project fetch backend     # fetches both concurrently
smartgit project pull backend      # pulls the active branch of each
```

## 4. Work on a single repository

```bash
smartgit repo pull --repo api
smartgit repo create-branch feature/login main --repo api --push
```

Run from inside a repository's directory, `--repo` can be left out. Add `-q` to silence the informational log lines
or `-vv`/`-vvv` for more detail.

## Next steps

- [CLI reference](cli-reference.md): every command and option, with examples.
- [Configuration](configuration.md): all properties and how they cascade from global to project to repository.
- [Troubleshooting](troubleshooting.md): common first-run problems.
