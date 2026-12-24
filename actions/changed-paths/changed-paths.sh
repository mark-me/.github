#!/usr/bin/env bash
# Says whether a pull request changes more than documentation: code=true or code=false in
# $GITHUB_OUTPUT. $DOCUMENTATION holds the patterns of what counts as documentation.
#
# Any doubt runs everything: an event other than a pull request (a push, a tag, a call by the
# Docker workflow), a pull request without files, or a diff that cannot be made.
#
# It reads the merge commit actions/checkout checks out for a pull request: its first parent is
# the base, its second the pull request's head, and HEAD^1...HEAD^2 is what the pull request
# changes since it branched off.
set -euo pipefail

answer() {
    echo "code=$1" >> "$GITHUB_OUTPUT"
    echo "Code to test: $1 ($2)"
    exit 0
}

is_documentation() {  # file
    [[ $1 == *.md && $1 != */* ]] && return 0
    local pattern
    while read -r pattern; do
        # Unquoted on the right: it is a pattern
        # shellcheck disable=SC2053
        [[ -n $pattern && $1 == $pattern ]] && return 0
    done <<< "$DOCUMENTATION"
    return 1
}

[[ $EVENT_NAME == pull_request ]] || answer true "a $EVENT_NAME, not a pull request"
# Without renames, a file moved into the documentation also counts where it came from
files=$(git diff --name-only --no-renames 'HEAD^1...HEAD^2') || answer true "the diff could not be made"
[[ -n $files ]] || answer true "the pull request changes no files"
echo "::group::Changed files"
echo "$files"
echo "::endgroup::"
while IFS= read -r file; do
    is_documentation "$file" || answer true "$file is not documentation"
done <<< "$files"
answer false "every changed file is documentation"
