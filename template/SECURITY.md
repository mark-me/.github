# Security Policy

## Supported versions

Only the newest release receives security fixes. If you run an older version, please update before reporting. The Docker image `ghcr.io/mark-me/my-app` of the newest release is rebuilt every Monday, so `:latest` also picks up security fixes for Debian and its packages between releases.

## Reporting a vulnerability

Please **do not open a public issue** for a security problem.

Report it privately through GitHub: on the [Security tab](https://github.com/mark-me/my-app/security) of the repository, choose **Report a vulnerability**, or go straight to <https://github.com/mark-me/my-app/security/advisories/new>. Only the maintainer can read the report. Describe what you found, how to reproduce it and what an attacker could do with it.

This is a one-person project maintained in spare time. You can expect an acknowledgement within a week; a fix follows as soon as possible, and you will be credited in the release notes unless you prefer not to be.

## What is in scope

My App is meant to be self-hosted. In scope is anything that lets someone do or see what they should not, such as cross-site scripting. Out of scope are problems that need access to the server itself.

## How the project keeps its dependencies safe

The Python packages the app runs on are scanned with Trivy for known vulnerabilities on every pull request, and weekly; the Docker image is scanned before it is published, and the published image weekly. A high or critical vulnerability with a fix stops the image from being built. The workflows are checked with zizmor, the code with CodeQL, and the whole history for committed secrets with gitleaks. Dependabot proposes updates.
