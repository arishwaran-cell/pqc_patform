ui = true
disable_mlock = false

storage "file" {
  path = "/vault/file"
}

listener "tcp" {
  address = "0.0.0.0:8200"
  tls_disable = false
  tls_cert_file = "/vault/tls/vault.crt"
  tls_key_file = "/vault/tls/vault.key"
  tls_client_ca_file = "/vault/tls/pqc_ca.crt"
}

api_addr = "https://vault:8200"
cluster_addr = "https://vault:8201"
