/**
 * EVROSTAR HEN Core — profile and release-gate logic.
 *
 * This module is intentionally non-privileged: it does not exploit WebKit,
 * access kernel memory, invoke syscalls, fetch payloads, or load executables.
 * It only validates declared target metadata and fails closed.
 */
export const PROJECT = "EVROSTAR HEN";
export const CORE_VERSION = "0.1.0";
export const TARGET = Object.freeze({
  consoleModel: "PS4 Slim",
  firmware: "14.05"
});

const REQUIRED_STAGES = Object.freeze(["webkit", "kernel", "loader"]);

export function validateProfile({ consoleModel, firmware } = {}) {
  const supportedModel = consoleModel === TARGET.consoleModel;
  const supportedFirmware = firmware === TARGET.firmware;

  return Object.freeze({
    valid: supportedModel && supportedFirmware,
    consoleModel: consoleModel ?? null,
    firmware: firmware ?? null,
    targetMatch: supportedModel && supportedFirmware,
    message: supportedModel && supportedFirmware
      ? "Target profile recognized; this does not prove jailbreak compatibility."
      : "Profile is outside the currently declared research target."
  });
}

export function evaluateReleaseGate({ profile, stages } = {}) {
  const validProfile = Boolean(profile && profile.targetMatch === true);
  const stageMap = stages && typeof stages === "object" ? stages : {};
  const missingStages = REQUIRED_STAGES.filter((name) => {
    const stage = stageMap[name];
    return !stage || stage.approved !== true;
  });

  // Release activation remains disabled until a separate console-side
  // verification process is implemented and reviewed.
  return Object.freeze({
    project: PROJECT,
    coreVersion: CORE_VERSION,
    releaseStatus: "research-only",
    launchAllowed: false,
    henActive: false,
    profileAccepted: validProfile,
    missingStages: Object.freeze(missingStages),
    reason: !validProfile
      ? "Target profile is not accepted."
      : missingStages.length
        ? "One or more required stages are not approved."
        : "Console-side activation evidence and release review are still required."
  });
}
