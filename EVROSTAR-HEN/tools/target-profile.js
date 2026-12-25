/**
 * EVROSTAR HEN target-profile validator.
 * Validates user-entered console metadata only; it does not probe or exploit a console.
 */
export const SUPPORTED_CONSOLES = Object.freeze(["PS4 Fat", "PS4 Slim", "PS4 Pro"]);

function isResearchRangeFirmware(value) {
  if (typeof value !== "string" || !/^\d{1,2}\.\d{2}$/.test(value)) return false;
  const [major, minor] = value.split(".").map(Number);
  const version = major + minor / 100;
  return version >= 9 && version <= 14.05;
}

export function inspectTargetProfile({ consoleModel, firmware } = {}) {
  const errors = [];
  if (!SUPPORTED_CONSOLES.includes(consoleModel)) errors.push("console-model-unknown");
  if (!isResearchRangeFirmware(firmware)) errors.push("firmware-format-or-range-unknown");

  const knownModel = SUPPORTED_CONSOLES.includes(consoleModel);
  const knownFirmware = isResearchRangeFirmware(firmware);
  const exactResearchTarget = consoleModel === "PS4 Slim" && firmware === "14.05";

  return Object.freeze({
    valid: errors.length === 0,
    consoleModel: knownModel ? consoleModel : null,
    firmware: knownFirmware ? firmware : null,
    targetKey: knownModel && knownFirmware ? `${consoleModel}@${firmware}` : null,
    exactResearchTarget,
    mode: exactResearchTarget ? "research-only" : "compatibility-review",
    errors: Object.freeze(errors),
    launchAllowed: false
  });
}
