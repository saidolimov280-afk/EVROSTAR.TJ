/**
 * EVROSTAR HEN — kernel-stage adapter contract.
 *
 * SAFETY: This module contains no exploit, syscall primitive, kernel memory
 * access, privilege escalation, or payload loader. It is an explicit
 * fail-closed boundary for a future, separately reviewed implementation.
 */
export const KERNEL_STAGE_ID = "evrostar-ps4-1405-kernel-stage";
export const TARGET = Object.freeze({ console: "PS4 Slim", firmware: "14.05" });

const allowedStates = new Set(["unsupported", "not-integrated", "failed"]);

export function createKernelStage({ firmware, consoleModel, provider } = {}) {
  if (firmware !== TARGET.firmware || consoleModel !== TARGET.console) {
    return Object.freeze({
      id: KERNEL_STAGE_ID,
      state: "unsupported",
      detail: "Target mismatch; kernel stage was not called."
    });
  }

  // A provider is deliberately not accepted from the web page. The only
  // valid current result is not-integrated until a reviewed native component
  // and signed release metadata exist.
  if (provider !== undefined) {
    return Object.freeze({
      id: KERNEL_STAGE_ID,
      state: "failed",
      detail: "Unreviewed provider rejected."
    });
  }

  return Object.freeze({
    id: KERNEL_STAGE_ID,
    state: "not-integrated",
    detail: "No approved 14.05 kernel component is installed; no privileged operation was attempted."
  });
}

export function isNonPrivilegedKernelResult(result) {
  return Boolean(
    result &&
    result.id === KERNEL_STAGE_ID &&
    allowedStates.has(result.state) &&
    typeof result.detail === "string"
  );
}
