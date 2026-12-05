# Security Policy

## Supported versions

SmartGit is pre-1.0. Security fixes are made on the latest release (and on `main`) only.

## Reporting a vulnerability

Please **do not open a public issue** for a security problem. Report it privately by email to
[vrathod.professional@gmail.com](mailto:vrathod.professional@gmail.com) with the subject "SmartGit security".

Include what you found, the steps to reproduce it, the SmartGit version or commit, and the impact you expect. The
maintainer reviews every report; once an issue is confirmed, a fix and a coordinated disclosure follow.

## Security notes for users

- SmartGit runs your installed `git` with your credentials and has no credential store of its own. Authenticate with
  a credential helper or an SSH agent.
- **Do not put access tokens or passwords in `GIT_REMOTE_BASE_URL`** or anywhere else in `smartgit.config.json`.
  Git's error output (printed to the terminal and CI logs on a failed clone) and SmartGit's debug logs include the
  repository URLs they use.
