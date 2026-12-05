""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
""" @file smartgit.app.cli.apps.py                                                                                   """
""" SmartGit Typer CLI app instances                                                                                 """
""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""

from typer import Typer

from smartgit.common.constants import SG_VAL_APP_NAME

CLI_APP_REPO = Typer(
    name=f'{SG_VAL_APP_NAME}.repo',
    no_args_is_help=True
)

CLI_APP_PROJECT = Typer(
    name=f'{SG_VAL_APP_NAME}.project',
    no_args_is_help=True
)

CLI_APP_CONFIG = Typer(
    name=f'{SG_VAL_APP_NAME}.config',
    no_args_is_help=True
)

CLI_APP = Typer(
    name=SG_VAL_APP_NAME,
    help='Declarative Git across many repositories. Describe your repositories and projects once in a JSON config, '
         'then clone, fetch, prune and pull them with one command.',
    no_args_is_help=True
)

CLI_APP.add_typer(
    CLI_APP_REPO, name='repo',
    help='Operate on a single repository: a configured one, or the Git repository in the current directory.'
)
CLI_APP.add_typer(
    CLI_APP_PROJECT, name='project',
    help='Operate on every repository of a named project, concurrently.'
)
CLI_APP.add_typer(
    CLI_APP_CONFIG, name='config',
    help='Inspect the resolved SmartGit configuration.'
)
