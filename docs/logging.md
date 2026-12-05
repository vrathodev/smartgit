# Logging

SmartGit configures two loggers: `smartgit` (core) and `smartgit-cli` (CLI). The logging configuration is a
standard `logging.config.dictConfig` JSON document, resolved in this order:

1. The file named by `SMARTGIT_LOGGING_CONFIG_PATH`, if set.
2. The default `logging.config.json` that comes with SmartGit.
3. A built-in basic console + file configuration, if neither could be loaded.

The default configuration logs to the console and to `logs/smartgit.log`, a path **relative to the directory you
run SmartGit from**. Missing directories are created automatically.

Logging never stops a command from running. If a configured file is missing or invalid, SmartGit warns and moves
to the next option above; if the log directory can't be created or written to (for example a read-only location),
it warns and logs to the console only.

## Environment variables

| Variable                       | Purpose                                          |
|---------------------------------|---------------------------------------------------|
| `SMARTGIT_LOGGING_CONFIG_PATH`  | Path to a `dictConfig`-style JSON logging config. Replaces the default configuration. |
| `SMARTGIT_LOG_LEVEL`            | Log level of the built-in fallback configuration (used only when no config file could be loaded). |
| `SMARTGIT_LOG_PATH`             | Log file of the built-in fallback configuration (used only when no config file could be loaded). Defaults to `logs/smartgit.log`. |

The `-v`/`-vv`/`-vvv` and `--quiet` CLI flags (see the [CLI reference](cli-reference.md)) override the configured
level for the current invocation.
