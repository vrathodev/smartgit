# How SmartGit compares

Several good tools manage many Git repositories. They solve overlapping but different problems, so the honest
answer to "which one?" depends on the job. This page says what each does well and where SmartGit fits.

*Last reviewed: December 2026. Other tools evolve; check their own documentation for current details.*

## The landscape

| Kind | Tools | What they are good at |
|------|-------|-----------------------|
| **Command runners** | [mani](https://github.com/alajmo/mani), [gita](https://pypi.org/project/gita/), [myrepos (`mr`)](https://manpages.debian.org/man/1/mr) | Running commands across repos. You decide what each command does. |
| **Workspace manifests** | [vcstool](https://github.com/dirk-thomas/vcstool), [west](https://docs.zephyrproject.org/latest/develop/west/why.html), Google's `repo` | Describing a workspace and syncing it to a set of revisions, reproducibly. |
| **Bulk-change tools** | [multi-gitter](https://github.com/lindell/multi-gitter), [git-xargs](https://github.com/gruntwork-io/git-xargs) | Running a script across many repos and opening pull requests with the result. |
| **GitOps controllers** | Argo CD, Flux ([OpenGitOps](https://opengitops.dev/)) | Continuously reconciling a running system to the desired state stored in Git. |

In a bit more detail:

- **mani** keeps projects, tags and tasks in a YAML file, runs commands or tasks over all projects or a tagged
  subset, runs them concurrently with `--parallel`, and clones missing projects with `mani sync`.
- **gita** shows the status of many repos side by side and runs any Git command (`gita super`) or shell command
  (`gita shell`) across all repos or a named group, asynchronously when several repos are targeted.
- **myrepos** reads an INI-style `.mrconfig` where each repo section defines the shell commands for actions such as
  checkout and update, and runs them in parallel with `-j`.
- **vcstool** and **west** describe a workspace in a single file (`.repos` / a west manifest). vcstool can export and
  re-import the exact versions of a set of repositories; west is a meta-tool that augments Git for multi-repo work.
- **multi-gitter** and **git-xargs** are for changing code across repositories (run a script, commit, open pull
  requests), not for keeping clones in sync.
- **Argo CD and Flux** implement GitOps as defined by OpenGitOps: desired state is declared, versioned, pulled
  automatically, and continuously reconciled by agents. They manage deployed systems, not your clones.

## Where SmartGit fits

SmartGit sits between runners and manifests. Like a manifest tool it is **declarative**: you describe repositories,
projects and rules once. Like a runner it is **operational**: it does the day-to-day work. The difference is that the
operations are built in and understand that model (see the [README](../README.md#smartgit)). Cloning missing
repositories and running in parallel are things most of the tools above also do; they are not the reason to choose
SmartGit.

## When another tool is the better choice

- You need to run **arbitrary commands** in each repo: use mani, gita or myrepos.
- You need **reproducible, version-pinned workspaces** (a lock of exact commits): use vcstool, west or `repo`.
- You need to **change code across repos and open pull requests**: use multi-gitter or git-xargs.
- You need to **deploy and reconcile a system** from Git: use Argo CD or Flux.

## Limits of SmartGit today

- There are no cross-repo `status`, `diff`, `commit` or `push` commands, and no way to target a subset of a project
  (no tags or filters; the project is the unit).
- There is no revision pinning or lock file.
- All repositories in a project run at once; there is no concurrency cap yet.
- It is pre-1.0, and the command-line interface may change.

## Sources

- mani: <https://github.com/alajmo/mani>
- gita: <https://pypi.org/project/gita/>
- myrepos: <https://manpages.debian.org/man/1/mr>
- vcstool: <https://github.com/dirk-thomas/vcstool>
- west: <https://docs.zephyrproject.org/latest/develop/west/why.html>
- multi-gitter: <https://github.com/lindell/multi-gitter>
- git-xargs: <https://github.com/gruntwork-io/git-xargs>
- OpenGitOps principles: <https://opengitops.dev/>
