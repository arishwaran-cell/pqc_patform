# Crypto-Agility Platform Architecture Pack

This directory contains the enterprise architecture for a production-grade,
local-first, air-gap compatible crypto-agility and post-quantum migration
platform.

## Documents

- [Enterprise architecture](enterprise-architecture.md): end-to-end platform
  architecture, trust boundaries, topology, security model, sequence flows,
  state machines, deployment model, operations, and roadmap.
- [ADRs](adrs/): architectural decision records for the core platform choices.

## Standards Posture

The platform design treats official specifications as execution constraints,
not suggestions. Cryptographic operations are delegated to OpenSSL, liboqs,
oqs-provider, PKCS#11 tokens, Vault, or SoftHSM. TLS behavior follows RFC 8446
and provider behavior follows OpenSSL provider semantics.
Implementation work must check current NIST errata and provider release notes
before enabling or certifying an algorithm profile.

FN-DSA is represented as a standards-gated capability. NIST has publicly
identified FIPS 206 as the forthcoming Falcon-based FN-DSA standard, but the
architecture does not invent FN-DSA behavior. Production enablement requires an
official final FIPS 206 artifact, a conformant provider capability, policy
approval, and interoperability evidence.
