#!/usr/bin/env bash
# Installs a tool from the archive of its GitHub release, checked against the checksums that
# were published with it, and puts it on the path of the steps that follow. The actions that
# install a tool share it.
#
# Usage: install-release.sh <tool> <address of the release's files> <archive> <checksums file>
set -euo pipefail

tool=$1 base=$2 archive=$3 checksums=$4
cd "$RUNNER_TEMP"

# A stalled download fails within minutes instead of holding the job until the runner's
# timeout; a passing network error is retried a few times.
fetch() {
    curl -sSfLO --connect-timeout 15 --max-time 300 \
        --retry 3 --retry-delay 5 --retry-all-errors "$1"
}
fetch "$base/$archive"
fetch "$base/$checksums"
grep " $archive\$" "$checksums" | sha256sum --check --strict
mkdir -p bin
tar -xzf "$archive" -C bin "$tool"
echo "$RUNNER_TEMP/bin" >> "$GITHUB_PATH"
