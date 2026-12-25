/**
 * EVROSTAR HEN chain readiness aggregator.
 * This reports integration readiness only; it never launches any stage.
 */
import { inspectWebKitReadiness } from "../webkit/webkit-stage.js";
import { createKernelStage } from "../kernel/kernel-stage.js";
import { inspectLoaderReadiness, canReportHenActive } from "../loader/loader-stage.js";

export function inspectChain({ consoleModel, firmware } = {}) {
  const target = { consoleModel, firmware };
  const stages = [
    inspectWebKitReadiness(target),
    createKernelStage(target),
    inspectLoaderReadiness(target)
  ];
  const ready = stages.every((stage) => stage.state === "approved");
  return Object.freeze({
    project: "EVROSTAR HEN",
    target: Object.freeze({ consoleModel, firmware }),
    stages: Object.freeze(stages),
    approvedStageCount: stages.filter((stage) => stage.state === "approved").length,
    launchAllowed: ready && canReportHenActive(null, null),
    releaseStatus: ready ? "review-required" : "research-only"
  });
}
