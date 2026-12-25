/**
 * EVROSTAR local audit blockchain.
 * A small append-only, tamper-evident SHA-256 hash chain for project events.
 * It is NOT a decentralized network, cryptocurrency, wallet, or security
 * authorization system. It performs no network access.
 */
import { createHash } from "node:crypto";

const ZERO_HASH = "0".repeat(64);

function digest(value) {
  return createHash("sha256").update(value, "utf8").digest("hex");
}

export class EvrostarAuditChain {
  #blocks = [];

  addEvent(event) {
    if (!event || typeof event !== "object" || Array.isArray(event)) {
      throw new TypeError("Event must be a plain object.");
    }
    const payload = JSON.stringify(event);
    const previousHash = this.#blocks.length
      ? this.#blocks[this.#blocks.length - 1].hash
      : ZERO_HASH;
    const index = this.#blocks.length;
    const hash = digest([index, previousHash, payload].join("|"));
    const block = Object.freeze({
      index,
      previousHash,
      event: JSON.parse(payload),
      hash
    });
    this.#blocks.push(block);
    return block;
  }

  getBlocks() {
    return this.#blocks.map((block) => Object.freeze({
      ...block,
      event: Object.freeze({ ...block.event })
    }));
  }

  verify() {
    let previousHash = ZERO_HASH;
    for (let index = 0; index < this.#blocks.length; index += 1) {
      const block = this.#blocks[index];
      if (block.index !== index || block.previousHash !== previousHash) return false;
      const payload = JSON.stringify(block.event);
      const expected = digest([index, previousHash, payload].join("|"));
      if (block.hash !== expected) return false;
      previousHash = block.hash;
    }
    return true;
  }
}
