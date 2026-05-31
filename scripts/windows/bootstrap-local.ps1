Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$repoRoot = Resolve-Path (Join-Path $PSScriptRoot "..\..")
$envFile = Join-Path $repoRoot ".env"
$secretDir = Join-Path $repoRoot ".secrets\pki"

if (-not (Test-Path $envFile)) {
  Copy-Item (Join-Path $repoRoot ".env.example") $envFile
  Write-Host "Created .env from .env.example. Rotate the generated development values before shared use."
}

New-Item -ItemType Directory -Force -Path $secretDir | Out-Null

$caKey = Join-Path $secretDir "pqc_ca.key"
$caCert = Join-Path $secretDir "pqc_ca.crt"

if (-not (Test-Path $caCert)) {
  openssl req -x509 -newkey rsa:4096 -sha384 -days 3650 -nodes `
    -keyout $caKey -out $caCert -subj "/CN=pqc-local-root-ca"
}

$services = @("pqc_api", "vault")
foreach ($service in $services) {
  $key = Join-Path $secretDir "$service.key"
  $csr = Join-Path $secretDir "$service.csr"
  $crt = Join-Path $secretDir "$service.crt"
  $ext = Join-Path $secretDir "$service.ext"
  if (-not (Test-Path $crt)) {
    "subjectAltName=DNS:$service,DNS:$($service -replace '_','-'),DNS:localhost,IP:127.0.0.1" | Out-File -Encoding ascii $ext
    openssl req -newkey rsa:3072 -nodes -keyout $key -out $csr -subj "/CN=$service"
    openssl x509 -req -in $csr -CA $caCert -CAkey $caKey -CAcreateserial -out $crt -days 825 -sha384 -extfile $ext
    Remove-Item $csr, $ext
  }
}

icacls (Join-Path $secretDir "vault.key") /grant "*S-1-1-0:R" | Out-Null
icacls (Join-Path $secretDir "vault.crt") /grant "*S-1-1-0:R" | Out-Null
icacls (Join-Path $secretDir "pqc_ca.crt") /grant "*S-1-1-0:R" | Out-Null

Write-Host "Local bootstrap complete. Secrets are stored under .secrets and are intentionally gitignored."
