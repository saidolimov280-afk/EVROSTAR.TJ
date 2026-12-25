/**
 * EVROSTAR HEN — loader-stage contract.
 *
 * This is NOT a GoldHEN loader and does not load executable code.
 * It validates the hand-off metadata and always fails closed until a
 * permission-cleared, firmware-compatible loader is reviewed and approved.
 */
export const LOADER_STAGE_ID = "evrostar-ps4-1405-loader-stage";
const TARGET = Object.freeze({ console: "PS4 Slim", firmware: "14.05" });

export function inspectLoaderReadiness({ consoleModel, firmware, artifact } = {}) {
  if (consoleModel !== TARGET.console || firmware !== TARGET.firmware) {
    return Object.freeze({
      id: LOADER_STAGE_ID,
      state: "unsupported",
      detail: "Console or firmware does not match the declared target."
    });
  }

  if (artifact !== undefined) {
    return Object.freeze({
      id: LOADER_STAGE_ID,
      state: "rejected",
      detail: "No loader artifact is approved in the EVROSTAR manifest."
    });
  }

  return Object.freeze({
    id: LOADER_STAGE_ID,
    state: "not-integrated",
    detail: "No permission-cleared, verified 14.05 loader artifact is approved."
  });
}

export function canReportHenActive(loaderResult, kernelResult) {
  // The web page cannot assert activation. This contract intentionally has
  // no success state; console-side evidence must be independently verified.
  return false;
}
