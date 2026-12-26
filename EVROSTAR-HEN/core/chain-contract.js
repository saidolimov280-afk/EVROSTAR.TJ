/**
 * EVROSTAR HEN — independent chain contract (safe scaffold).
 *
 * This module is deliberately non-executing. It does not implement or invoke
 * WebKit vulnerabilities, kernel privilege escalation, syscalls, payloads,
 * executable loading, or HEN activation.
 *
 * It defines the evidence contract required before a component can even be
 * considered for an independently reviewed release.
 */

export const CHAIN_VERSION = "0.1.0";

export const CHAIN_STAGES = Object.freeze([
  Object.freeze({ id: "webkit", title: "WebKit userland" }),
  Object.freeze({ id: "kernel", title: "Kernel boundary" }),
  Object.freeze({ id: "loader", title: "EVROSTAR loader contract" })
]);

const SHA256 = /^[a-f0-9]{64}$/i;
const URL_PROTOCOLS = new Set(["https:"]);

function validSourceUrl(value) {
  try {
    const url = new URL(value);
    return URL_PROTOCOLS.has(url.protocol);
  } catch {
    return false;
  }
}

/**
 * Validate documentary provenance only. A valid record is not proof that
 * code is safe, compatible, or executable on a console.
 */
export function validateStageEvidence(stageId, evidence = {}) {
  const knownStage = CHAIN_STAGES.some((stage) => stage.id === stageId);
  if (!knownStage) {
    return Object.freeze({ valid: false, approved: false, reason: "Unknown stage." });
  }

  const checks = {
    sourceUrl: validSourceUrl(evidence.sourceUrl),
    license: typeof evidence.license === "string" && evidence.license.trim().length > 0,
    sha256: typeof evidence.sha256 === "string" && SHA256.test(evidence.sha256),
    reviewReference: typeof evidence.reviewReference === "string" &&
      evidence.reviewReference.trim().length > 0
  };

  const missing = Object.keys(checks).filter((key) => !checks[key]);
  return Object.freeze({
    valid: missing.length === 0,
    approved: false,
    checks: Object.freeze(checks),
    missing: Object.freeze(missing),
    reason: missing.length
      ? "Evidence is incomplete; stage remains blocked."
      : "Provenance fields are present; independent technical and license review is still required."
  });
}

/**
 * Build a status report only. Never calls adapters or runs stage code.
 * Metadata cannot approve a stage or enable launch.
 */
export function buildChainReport(profile, evidenceByStage = {}) {
  const profileAccepted = Boolean(profile && profile.valid === true);
  const stages = CHAIN_STAGES.map(({ id, title }) => {
    const evidence = validateStageEvidence(id, evidenceByStage[id]);
    return Object.freeze({
      id,
      title,
      status: evidence.valid ? "review-required" : "blocked",
      approved: false,
      missingEvidence: evidence.missing
    });
  });

  return Object.freeze({
    version: CHAIN_VERSION,
    profileAccepted,
    stages: Object.freeze(stages),
    stagesApproved: 0,
    launchAllowed: false,
    henActive: false,
    status: "research-only",
    reason: profileAccepted
      ? "No stage is executable or approved by this scaffold."
      : "A valid declared console profile is required before reviewing evidence."
  });
}
