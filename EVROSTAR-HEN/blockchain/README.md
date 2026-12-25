# EVROSTAR local audit blockchain

This module is a local, append-only SHA-256 hash chain for recording project
events. It can help detect accidental or unauthorized edits to a recorded
sequence when the expected hashes are retained separately.

It is deliberately **not** a decentralized blockchain, cryptocurrency,
wallet, mining system, or proof of exploit integrity. It has no network
connections and must not be used to authorize executable payloads.

Run tests from the repository root:

```sh
node --test EVROSTAR-HEN/blockchain/audit-chain.test.js
```

The chain stores events in memory in this first version; it does not persist
them to disk or transmit them.
