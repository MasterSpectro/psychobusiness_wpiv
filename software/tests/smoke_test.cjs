"use strict";
const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert/strict");

const htmlPath = path.join(__dirname, "..", "psychobusiness_research_studio.html");
const html = fs.readFileSync(htmlPath, "utf8");
assert.match(html, /<html lang="fr">/i, "L'interface doit être en français.");
assert.doesNotMatch(html, /<script[^>]+src=/i, "Aucun script distant n'est autorisé.");
const scriptMatch = html.match(/<script>([\s\S]*?)<\/script>/i);
assert.ok(scriptMatch, "Le script applicatif intégré doit exister.");
const script = scriptMatch[1];
assert.doesNotMatch(script, /\bfetch\s*\(|XMLHttpRequest|WebSocket|sendBeacon/i, "Aucun transfert réseau ne doit être présent.");
assert.doesNotMatch(script, /localStorage|sessionStorage|indexedDB/i, "Aucun stockage persistant ne doit être utilisé.");
new Function("document", script); // contrôle syntaxique sans exécuter le navigateur.

const elements = new Map();
function getElementById(id) {
  if (!elements.has(id)) elements.set(id, {
    id, value: "", innerHTML: "", textContent: "", disabled: false, className: "",
    handlers: {},
    addEventListener(event, handler) { this.handlers[event] = handler; },
    appendChild() {}
  });
  return elements.get(id);
}
const documentMock = {
  getElementById,
  createElement() { return { value: "", textContent: "" }; }
};
new Function("document", script)(documentMock);

getElementById("loadSample").handlers.click();
assert.equal(getElementById("valueVar").value, "perception_economie");
assert.equal(getElementById("groupVar").value, "groupe");
assert.equal(getElementById("weightVar").value, "poids");

getElementById("selfTest").handlers.click();
assert.match(getElementById("testStatus").innerHTML, /5 tests réussis/);

getElementById("analyse").handlers.click();
assert.match(getElementById("analysisStatus").textContent, /Calcul terminé/);
assert.ok(getElementById("results").innerHTML.length > 100, "Les résultats descriptifs doivent être rendus.");
assert.ok(getElementById("groups").innerHTML.length > 100, "Le tableau de groupes doit être rendu.");
assert.ok(getElementById("diagnostics").innerHTML.length > 100, "Les diagnostics doivent être rendus.");
assert.equal(getElementById("exportJson").disabled, false);
assert.equal(getElementById("exportCsv").disabled, false);

console.log("PASS: syntaxe, confidentialité locale, cinq tests numériques, exemple, analyse et exports activés.");
