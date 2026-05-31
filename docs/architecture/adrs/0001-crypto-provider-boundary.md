# ADR 0001: Crypto Provider Boundary

## Status

Accepted

## Context

The platform must remain cryptographically realistic and standards-compliant.
It must support OpenSSL, liboqs, oqs-provider, PKCS#11, Vault, and SoftHSM
without inventing cryptographic semantics.

## Decision

All cryptographic operations are performed through a crypto provider broker or
through a standards-compliant TLS stack. Application services do not implement
cryptographic primitives directly.

The broker owns:

- OpenSSL provider lifecycle and library contexts.
- Provider capability discovery.
- Provider binary hash verification.
- PKCS#11 token integration.
- Vault Transit and PKI integration.
- Versioned algorithm profiles.
- Structured evidence for provider operations.

## Consequences

- Provider switching is a configuration and policy operation, not a code change.
- Algorithms are enabled only when a conformant provider advertises support.
- FN-DSA is standards-gated until official final FIPS 206 and provider evidence
  are available.
- The broker becomes a high-trust service and must run in the crypto zone.

