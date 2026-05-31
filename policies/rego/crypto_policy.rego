package pqc.crypto

default allow := false

allow if {
  input.actor.role in {"security-admin", "crypto-officer"}
  input.command.policy_bundle_hash != ""
  not denied_algorithm
}

requires_human_approval if {
  input.command.kind in {"provider-profile-change", "key-generation", "production-rollout"}
}

denied_algorithm if {
  input.command.algorithm.status == "disabled"
}

denied_algorithm if {
  input.command.algorithm.standard == "FIPS 206"
  input.command.algorithm.status != "approved"
}

