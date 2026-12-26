/**
 * EVROSTAR HEN Core — independent, non-privileged profile and release gate.
 *
 * This module does not exploit WebKit, access kernel memory, invoke syscalls,
 * fetch payloads, load executables, or activate HEN. It validates project
 * target metadata only and always fails closed for launch.
 */
export const PROJECT = "EVROSTAR HEN";
export const CORE_VERSION = "0.2.0";
export const TARGET = Object.freeze({
  consoleModel: "PS4 Slim",
  firmware: "14.05"
});
export const TARGET_MATRIX = Object.freeze({
  consoleModels: Object.freeze(["PS4 Fat", "PS4 Slim", "PS4 Pro"]),
  firmwareMin: "13.00",
  firmwareMax: "14.05"
});

const REQUIRED_STAGES = Object.freeze(["webkit", "kernel", "loader"]);

function isTargetFirmware(value) {
  if (typeof value !== "string" || !/^\d{1,2}\.\d{2}$/.test(value)) return false;
  const [major, minor] = value.split(".").map(Number);
  const version = major + minor / 100;
  return version >= 13 && version <= 14.05;
}

export function validateProfile({ consoleModel, firmware } = {}) {
  const supportedModel = TARGET_MATRIX.consoleModels.includes(consoleModel);
  const supportedFirmware = isTargetFirmware(firmware);
  const targetMatch = consoleModel === TARGET.consoleModel && firmware === TARGET.firmware;

  return Object.freeze({
    valid: supportedModel && supportedFirmware,
    consoleModel: consoleModel ?? null,
    firmware: firmware ?? null,
    targetMatch,
    researchTarget: targetMatch,
    compatibilityVerified: false,
    message: supportedModel && supportedFirmware
      ? "Target profile recognized; compatibility and HEN activation are not verified."
      : "Profile is outside the declared EVROSTAR target matrix."
  });
}

export function evaluateReleaseGate({ profile, stages } = {}) {
  const validProfile = Boolean(profile && profile.valid === true);
  const stageMap = stages && typeof stages === "object" ? stages : {};
  const missingStages = REQUIRED_STAGES.filter((name) => {
    const stage = stageMap[name];
    return !stage || stage.approved !== true;
  });

  // Metadata approval is never console-side proof of exploit or HEN execution.
  return Object.freeze({
    project: PROJECT,
    coreVersion: CORE_VERSION,
    releaseStatus: "research-only",
    launchAllowed: false,
    henActive: false,
    compatibilityVerified: false,
    profileAccepted: validProfile,
    missingStages: Object.freeze(missingStages),
    reason: !validProfile
      ? "Target profile is not accepted."
      : missingStages.length
        ? "One or more required stages are not approved."
        : "Console-side activation evidence and independent release review are still required."
  });
}
