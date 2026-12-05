# Changelog

All notable changes to SmartGit are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project aims to follow
[Semantic Versioning](https://semver.org/) once it reaches 1.0.

## [0.1.0]

### Added

- `smartgit` command-line tool with three command groups, each with `--help`:
  - `smartgit repo`: `init`, `pull`, `create-branch`, `delete-branch` for a single repository.
  - `smartgit project`: `init`, `fetch`, `prune`, `pull` across every repository of a named project, run
    concurrently.
  - `smartgit config show`: shows the loaded configuration files and the fully resolved configuration.
- Declarative JSON configuration (`smartgit.config.json`) with properties that cascade from global to project to
  repository scope: `GIT_ROOT`, `GIT_REMOTE_BASE_URL`, `GIT_DEFAULT_REMOTE`, `GIT_DEFAULT_BRANCH`,
  `GIT_SUBMODULE_INIT`, `GIT_FETCH_JOBS`, `GIT_READONLY_MODE`.
- Smart init: finds an existing repository under `GIT_ROOT`, otherwise clones it from `GIT_REMOTE_BASE_URL`, and
  optionally initializes submodules.
- Generated JSON Schema and an example configuration under `docs/generated/schema/`.
- Configurable logging (`SMARTGIT_LOGGING_CONFIG_PATH`, `-v`/`-vv`/`-vvv`, `-q`).
- Documentation: README, quickstart guide, configuration, CLI reference, logging, troubleshooting.
