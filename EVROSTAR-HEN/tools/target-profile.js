/**
 * EVROSTAR HEN target-profile validator.
 * Validates user-entered console metadata only; it does not probe or exploit a console.
 */
export const SUPPORTED_CONSOLES = Object.freeze(["PS4 Fat", "PS4 Slim", "PS4 Pro"]);
export const RESEARCH_FIRMWARE_RANGE = Object.freeze(["9.00", "14.05"]);

const firmwarePattern = /^(?:9\.(?:00|03|04|50|51|52|60|61|62)|10\.(?:00|01|50|70|71)|11\.00|12\.(?:00|02)|13\.(?:00|02|XX)|14\.(?:00|01|02|04|05))$/;

export function inspectTargetProfile({ consoleModel, firmware } = {}) {
  const errors = [];
  if (!SUPPORTED_CONSOLES.includes(consoleModel)) {
    errors.push("console-model-unknown");
  }
  if (typeof firmware !== "string" || !firmwarePattern.test(firmware)) {
    errors.push("firmware-format-or-range-unknown");
  }

  const knownModel = SUPPORTED_CONSOLES.includes(consoleModel);
  const knownFirmware = typeof firmware === "string" && firmwarePattern.test(firmware);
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
