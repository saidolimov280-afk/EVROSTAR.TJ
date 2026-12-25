import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import vm from "node:vm";

const pagePaths = ["EVROSTAR-HEN/index.html", "ps4-hen.html"];
const pages = pagePaths.map((path) => readFileSync(path, "utf8"));

test("main and standalone PS4 pages stay byte-identical", () => {
  assert.equal(pages[0], pages[1]);
});

test("PS4 page keeps the launch path fail-closed", () => {
  const page = pages[0];
  assert.match(page, /launch_allowed/);
  assert.match(page, /launch_allowed!==false/);
  assert.match(page, /запуск HEN остаётся заблокированным/i);
  assert.match(page, /HEN ещё не фаъол нест|HEN ҳанӯз фаъол нест/i);
  assert.match(page, /0 из 3 этапов допущено/);
  assert.match(page, /никаких exploit, kernel-команд или payload/i);
});

test("diagnostic controls and output fields remain present", () => {
  const page = pages[0];
  for (const id of ["diagBtn", "diagResult", "copyReport", "selectReport", "reportText", "integrityStatus", "chainBlockStatus"]) {
    assert.ok(page.includes('id="' + id + '"'), "missing element: " + id);
  }
  assert.match(page, /Отчёт формируется на устройстве и ничего автоматически не отправляет/);
});

test("all inline JavaScript parses without executing browser actions", () => {
  const scripts = [...pages[0].matchAll(/<script>([\s\S]*?)<\/script>/gi)];
  assert.ok(scripts.length > 0, "no inline scripts found");
  scripts.forEach((match, index) => {
    assert.doesNotThrow(() => new vm.Script(match[1], { filename: "inline-script-" + index + ".js" }));
  });
});

test("PS4 browser page does not use dynamic import", () => {
  assert.doesNotMatch(pages[0], /\bimport\s*\(/);
});
