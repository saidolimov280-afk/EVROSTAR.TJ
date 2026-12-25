/**
 * EVROSTAR HEN chain block — readiness-only orchestrator.
 * It connects stage status contracts; it does not execute exploits,
 * invoke kernel primitives, load payloads, or claim HEN activation.
 */
import { inspectChain } from "./chain-readiness.js";

export function inspectChainBlock({ consoleModel, firmware } = {}) {
  const chain = inspectChain({ consoleModel, firmware });
  const links = chain.stages.map((stage, index) => Object.freeze({
    from: index === 0 ? "target" : chain.stages[index - 1].id,
    to: stage.id,
    state: stage.state === "approved" ? "ready" : "blocked"
  }));
  return Object.freeze({
    name: "EVROSTAR HEN Chain Block",
    target: chain.target,
    stages: chain.stages,
    links: Object.freeze(links),
    approvedStageCount: chain.approvedStageCount,
    launchAllowed: false,
    henActive: false,
    status: "research-only"
  });
}
