# Author: Tariq Hussain
# Permit reading exactly one KV v2 secret.

path "secret/data/shop/db" {
  capabilities = ["read"]
}
