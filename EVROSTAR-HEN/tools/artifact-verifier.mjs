/**
 * EVROSTAR HEN artifact metadata gate.
 * This validates provenance metadata only; it does not execute payloads.
 */
export function inspectArtifacts(manifest) {
  const errors = [];
  if (!manifest || !Array.isArray(manifest.artifacts)) {
    return { ok: false, errors: ["manifest.artifacts must be an array"] };
  }

  const seen = new Set();
  for (const [index, item] of manifest.artifacts.entries()) {
    const label = `artifacts[${index}]`;
    if (!item || typeof item !== "object") {
      errors.push(`${label} must be an object`);
      continue;
    }
    for (const key of ["name", "source", "revision", "license", "sha256", "firmware"]) {
      if (typeof item[key] !== "string" || item[key].trim() === "") {
        errors.push(`${label} missing ${key}`);
      }
    }
    if (typeof item.sha256 === "string" && !/^[a-f0-9]{64}$/i.test(item.sha256)) {
      errors.push(`${label}.sha256 must be 64 hexadecimal characters`);
    }
    if (typeof item.name === "string") {
      if (seen.has(item.name)) errors.push(`duplicate artifact name: ${item.name}`);
      seen.add(item.name);
    }
    if (item.firmware && item.firmware !== manifest.target?.firmware) {
      errors.push(`${label} firmware does not match manifest target`);
    }
    if (item.permission !== "approved") {
      errors.push(`${label} permission must be explicitly approved`);
    }
  }

  if (manifest.artifacts.length === 0 && manifest.launch_allowed === true) {
    errors.push("launch cannot be enabled with an empty artifact list");
  }
  if (errors.length) return { ok: false, errors };
  return { ok: true, errors: [] };
}
