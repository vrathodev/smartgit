# Contributing to SmartGit

Thanks for your interest in SmartGit. Bug reports, questions and pull requests are all welcome.

## Reporting bugs and asking questions

Use the [issue templates](https://github.com/vrathodev/smartgit/issues/new/choose). For a bug, include the exact
command, your config with private names redacted, the output of `smartgit config show`, and the relevant lines of
`logs/smartgit.log` from a run with `-vvv`. See [Troubleshooting](docs/troubleshooting.md) first: it covers the
common first-run problems. Please report security problems privately, see [SECURITY.md](SECURITY.md).

## Development setup

You need Python 3.12 or newer, Git, and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/vrathodev/smartgit.git
cd smartgit
uv sync
uv run smartgit --help
```

The package is installed in editable mode, so changes under `src/smartgit/` take effect immediately.

An easy way to try a change without touching real repositories: create two throwaway bare repositories, point
`GIT_REMOTE_BASE_URL` at them with a `file:///` URL, and use a scratch `GIT_ROOT` in a config passed with `--config`.

## Making a change

1. Open an issue first for anything larger than a small fix, so the approach can be agreed.
2. Branch from `main` (the repository uses prefixes such as `feature/…` and `refactor/…`).
3. Follow the conventions in [`docs/internal/standards/docstrings.md`](docs/internal/standards/docstrings.md)
   (file banner, docstrings, naming) and the formatting rules in [`.editorconfig`](.editorconfig). Match the style of
   the surrounding code.
4. If you change a configuration model (anything under `src/smartgit/config/`), regenerate the schema files:

   ```bash
   uv run python scripts/generate_config_schema.py
   ```

5. Update the documentation under `docs/` and the README when behaviour changes, and add a line to
   [CHANGELOG.md](CHANGELOG.md).
6. Open a pull request against `main` and describe what changed, why, and how you checked it.

Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/), for example
`feat: added …`, `fix: …`, `docs: …`, `refactor: …`.

## Tests

An automated test suite is not part of the public repository yet. Until it is, please describe in your pull request
how you verified the change (the commands you ran and what you observed).

## License

By contributing you agree that your contributions are licensed under the project's [MIT License](LICENSE).
