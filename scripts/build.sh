#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
command -v quarto >/dev/null || { echo 'Install Quarto first: https://quarto.org/docs/get-started/'; exit 1; }
quarto render quarto
test -f quarto/_site/index.html
mkdir -p docs-quarto
# Replace only the documentation, leaving the independent root landing page intact.
find docs-quarto -mindepth 1 -maxdepth 1 -exec rm -rf {} +
cp -a quarto/_site/. docs-quarto/
echo 'Documentation built. Review docs-quarto/ and commit the changes.'
