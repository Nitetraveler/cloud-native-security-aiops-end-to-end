#!/bin/sh
set -eu

HBA="$PGDATA/pg_hba.conf"

cp "$HBA" "$HBA.aiops-original"

awk '
    $1 == "host" &&
    $2 == "all" &&
    $3 == "all" &&
    ($4 == "127.0.0.1/32" || $4 == "::1/128") &&
    $5 == "trust" {
        $5 = "scram-sha-256"
    }
    { print }
' "$HBA" > "$HBA.aiops-new"

chmod 600 "$HBA.aiops-new"
mv "$HBA.aiops-new" "$HBA"

ERRORS=$(PGPASSWORD="$POSTGRES_PASSWORD" \
    psql -X -U vaultadmin -d shopdb \
    -v ON_ERROR_STOP=1 \
    -Atc "SELECT count(*) FROM pg_hba_file_rules
          WHERE error IS NOT NULL;")

if test "$ERRORS" != 0
then
    cp "$HBA.aiops-original" "$HBA"
    echo "STOP: Invalid authentication configuration"
    exit 1
fi

pg_ctl reload -D "$PGDATA"

echo "PASS: Authentication configuration reloaded"
