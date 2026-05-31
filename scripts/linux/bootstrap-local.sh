#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
env_file="${repo_root}/.env"
secret_dir="${repo_root}/.secrets/pki"

if [[ ! -f "${env_file}" ]]; then
  cp "${repo_root}/.env.example" "${env_file}"
  echo "Created .env from .env.example. Rotate development values before shared use."
fi

mkdir -p "${secret_dir}"

ca_key="${secret_dir}/pqc_ca.key"
ca_cert="${secret_dir}/pqc_ca.crt"

if [[ ! -f "${ca_cert}" ]]; then
  openssl req -x509 -newkey rsa:4096 -sha384 -days 3650 -nodes \
    -keyout "${ca_key}" -out "${ca_cert}" -subj "/CN=pqc-local-root-ca"
fi

for service in pqc_api vault; do
  key="${secret_dir}/${service}.key"
  csr="${secret_dir}/${service}.csr"
  crt="${secret_dir}/${service}.crt"
  ext="${secret_dir}/${service}.ext"
  if [[ ! -f "${crt}" ]]; then
    printf 'subjectAltName=DNS:%s,DNS:%s,DNS:localhost,IP:127.0.0.1\n' \
      "${service}" "${service//_/-}" > "${ext}"
    openssl req -newkey rsa:3072 -nodes -keyout "${key}" -out "${csr}" -subj "/CN=${service}"
    openssl x509 -req -in "${csr}" -CA "${ca_cert}" -CAkey "${ca_key}" \
      -CAcreateserial -out "${crt}" -days 825 -sha384 -extfile "${ext}"
    rm -f "${csr}" "${ext}"
  fi
done

chmod 0644 "${secret_dir}/vault.key" "${secret_dir}/vault.crt" "${secret_dir}/pqc_ca.crt"

echo "Local bootstrap complete. Secrets are stored under .secrets and are intentionally gitignored."
