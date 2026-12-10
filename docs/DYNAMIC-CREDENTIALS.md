# Vault Dynamic Database Credentials

Author: Tariq Hussain

## Implementation

- PostgreSQL 16 running as non-root.
- Vault database secrets engine.
- Dynamic credential path database/creds/shop-api.
- Default and maximum credential TTL of five minutes.
- Vault Agent renders credentials into an in-memory volume.
- Application credential file permissions remain 0600.
- SCRAM-SHA-256 password authentication.

## Verification

- Initial dynamic credential accepted.
- Incorrect password rejected.
- Six-minute observation interval completed.
- Automatic username rotation observed.
- New dynamic credential accepted.
- Expired credential rejected.
- Application remains operational.
- No manual lease revocation used during the test.

## Troubleshooting

The initial negative authentication verification failed.

Investigation showed that loopback SCRAM authentication
was already correctly configured.

The direct negative authentication test was verified and
used in the corrected rotation procedure.

Original failure evidence and subsequent verification
results are preserved in evidence/challenge3.

## Laboratory limitations

Vault is operating in development mode.
PostgreSQL uses ephemeral storage.
Database transport does not use TLS.
The database administrator bootstrap password resides
in a Kubernetes Secret in namespace data.

The shop application reads dynamic credentials but
does not itself implement SQL queries. Actual database
authentication is verified independently using psql.

Production operation requires hardened Vault deployment,
persistent database storage and encrypted transport.
