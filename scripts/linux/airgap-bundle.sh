#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
bundle_dir="${repo_root}/dist/airgap"

mkdir -p "${bundle_dir}"
tar --exclude='.git' --exclude='.venv' --exclude='data' --exclude='dist' \
  --exclude='liboqs/.git' -czf "${bundle_dir}/pqc-platform-source.tar.gz" -C "${repo_root}" .
sha256sum "${bundle_dir}/pqc-platform-source.tar.gz" > "${bundle_dir}/SHA256SUMS"

echo "Air-gap source bundle written to ${bundle_dir}."

