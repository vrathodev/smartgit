# SmartGit

**A declarative, asynchronous orchestrator for Git operations across multiple repositories and projects.**

Managing a dozen related repositories shouldn't mean `cd`-ing through folders, writing brittle `for` loops, or
maintaining a clone script for every new machine and CI pipeline.

You describe your repositories and projects (named groups of related repositories) once, in a JSON file. SmartGit
runs Git operations across them as an orchestrator rather than a script runner:

- **Repo-level configuration.** Settings (clone URL base, default remote, submodule init, read-only mode) cascade
  from global to project to repository. `smartgit config show --config` prints what each repo resolved to.
- **Guardrails.** Branch creation validates the base reference and skips existing branches, deletion is safe unless
  you pass `--force`, and `GIT_READONLY_MODE` blocks branch changes on any scope you mark read-only.
- **Fills in the gaps.** Missing input comes from your config and defaults (remote, repository, root directory), and
  missing repositories are cloned first, so every command is safe to repeat.
- **Concurrent.** Project commands run on all repositories at once; total time tracks the slowest one.

## How it compares

Command runners ([mani](https://github.com/alajmo/mani), [gita](https://pypi.org/project/gita/),
[myrepos](https://manpages.debian.org/man/1/mr)) run whatever you tell them to in every repo. Manifest tools
([vcstool](https://github.com/dirk-thomas/vcstool),
[west](https://docs.zephyrproject.org/latest/develop/west/why.html), Google's `repo`) sync a workspace to the
revisions a manifest names. SmartGit sits between them: declarative like the latter, operational like the former,
with the operations built in. Details, and when another tool fits better, are in
[how SmartGit compares](docs/comparison.md).

## What SmartGit is not

- **Not "GitOps" in the Argo CD / Flux sense:** it deploys nothing and reconciles no system; it runs when you run it.
- **Not a general command runner:** you can't yet run an arbitrary command in each repo.
- **Not a revision pinner:** there is no lock file; it works with branches.
- **Not a bulk-change tool:** it doesn't edit code or open pull requests.
- **Pre-1.0:** the interface may still change.

## Who it's for

- **Developers juggling many related repos** — SDKs split across languages, a service split into several
  repositories, or simply a personal workspace with dozens of independent clones — who are tired of `cd`-ing into
  each one to run the same Git command.
- **Platform/DevOps engineers** doing fleet-wide Git hygiene — nightly fetch + prune across every repo an
  organization owns, or standardized branch creation/cleanup across a project's repos.
- **Teams standardizing repo setup** — onboarding a new machine or environment by declaring "these repos, from this
  base URL, into this layout" once, instead of scripting a series of `git clone` calls.
- **CI/CD pipelines bootstrapping source environments** — a pipeline stage that needs a full, up-to-date checkout of
  every repository a build/test job depends on can call `smartgit project init`/`fetch` against the same config used
  locally, instead of maintaining a bespoke clone script per pipeline.

If your workflow is "one repo, occasionally," a plain `git` CLI is all you need. SmartGit earns its keep once you're
regularly running the *same* Git operation across a *set* of repositories — locally or in an automated environment.

## Requirements

- Python >= 3.12
- Git installed and available on `PATH`

## Installation

SmartGit is not published to PyPI yet. Clone the repository and install it from source:

```bash
git clone https://github.com/vrathodev/smartgit.git
cd smartgit
uv sync                    # creates .venv and installs the `smartgit` command into it
uv run smartgit --help
```

Without [uv](https://docs.astral.sh/uv/): create and activate a virtual environment, then `pip install -e .`
(activate with `.venv\Scripts\activate` on Windows, `source .venv/bin/activate` on macOS/Linux). The `smartgit`
command is then available whenever that environment is active.

## Quickstart

Describe your repositories in one JSON file, then clone and update a whole project with a single command:

```bash
smartgit project init backend      # clone every repository of the `backend` project
smartgit project fetch backend     # fetch them all concurrently
```

The [Quickstart guide](docs/quickstart.md) walks through writing the config file and the first commands.

## Roadmap

SmartGit is a command-line tool today. Its core is being shaped so that an MCP server, AI agents and skills can later
be built on top of it; none of that is available yet.

## Documentation

- [Quickstart](docs/quickstart.md) — write your first config and run your first commands.
- [How SmartGit compares](docs/comparison.md) — where it fits next to mani, gita, myrepos, vcstool, west and others.
- [Configuration](docs/configuration.md) — config file resolution, layered properties, dotenv overrides.
- [CLI command reference](docs/cli-reference.md) — every `smartgit repo`/`project`/`config` command and option.
- [Logging](docs/logging.md) — log configuration, verbosity flags, environment variables.
- [Troubleshooting](docs/troubleshooting.md) — common first-run problems and how to fix them.
- [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security policy](SECURITY.md)

## License

MIT — see [LICENSE](LICENSE).
