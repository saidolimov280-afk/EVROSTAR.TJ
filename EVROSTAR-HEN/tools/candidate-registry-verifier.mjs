/**
 * Validate candidate research registry safety invariants.
 * This gate does not fetch, execute, or trust candidate code.
 */
export function inspectCandidateRegistry(registry) {
  const errors = [];
  if (!registry || typeof registry !== "object") {
    return { ok: false, errors: ["registry must be an object"] };
  }
  if (registry.policy?.launch_allowed !== false) {
    errors.push("registry policy must keep launch_allowed false");
  }
  if (registry.policy?.execute_candidate !== false) {
    errors.push("registry policy must keep execute_candidate false");
  }
  if (registry.policy?.copy_or_bundle_unverified_payloads !== false) {
    errors.push("registry policy must prohibit unverified payload bundling");
  }
  if (!Array.isArray(registry.candidates)) {
    errors.push("registry.candidates must be an array");
  } else {
    const ids = new Set();
    for (const [index, candidate] of registry.candidates.entries()) {
      const label = `candidates[${index}]`;
      if (!candidate || typeof candidate !== "object") {
        errors.push(`${label} must be an object`);
        continue;
      }
      for (const key of ["id", "repository", "pinned_revision", "audit_status", "decision"]) {
        if (typeof candidate[key] !== "string" || !candidate[key].trim()) {
          errors.push(`${label} missing ${key}`);
        }
      }
      if (ids.has(candidate.id)) errors.push(`duplicate candidate id: ${candidate.id}`);
      ids.add(candidate.id);
      if (candidate.release_manifest_eligible !== false) {
        errors.push(`${label} must not be release-manifest eligible by default`);
      }
      if (candidate.findings?.ps4_slim_14_05_console_tested_by_evrostar !== false) {
        errors.push(`${label} console-test evidence must remain explicitly unverified`);
      }
      if (candidate.findings?.binary_and_font_provenance_verified !== false) {
        errors.push(`${label} binary/font provenance must remain explicitly unverified`);
      }
    }
  }
  return { ok: errors.length === 0, errors };
}
