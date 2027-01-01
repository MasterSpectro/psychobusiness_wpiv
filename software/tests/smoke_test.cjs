"use strict";
const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert/strict");

async function main() {
  const htmlPath = path.join(__dirname, "..", "psychobusiness_research_studio.html");
  const html = fs.readFileSync(htmlPath, "utf8");
  assert.match(html, /<html lang="fr">/i, "L'interface doit être en français.");
  assert.doesNotMatch(html, /<script[^>]+src=/i, "Aucun script distant n'est autorisé.");
  const scriptMatch = html.match(/<script>([\s\S]*?)<\/script>/i);
  assert.ok(scriptMatch, "Le script applicatif intégré doit exister.");
  const script = scriptMatch[1];
  assert.doesNotMatch(script, /\bfetch\s*\(|XMLHttpRequest|WebSocket|sendBeacon/i, "Aucun transfert réseau ne doit être présent.");
  assert.doesNotMatch(script, /localStorage|sessionStorage|indexedDB/i, "Aucun stockage persistant ne doit être utilisé.");
  new Function("document", script); // Contrôle syntaxique sans navigateur.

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
  assert.equal(getElementById("cesNumeric").value, "C6120");
  assert.equal(getElementById("cesQual").value, "C6110");
  assert.equal(getElementById("cesWeight").value, "poids");

  getElementById("selfTest").handlers.click();
  assert.match(getElementById("testStatus").innerHTML, /8 tests réussis/);

  getElementById("analyse").handlers.click();
  assert.match(getElementById("analysisStatus").textContent, /Calcul terminé/);
  assert.ok(getElementById("results").innerHTML.length > 100, "Les résultats descriptifs doivent être rendus.");
  assert.ok(getElementById("groups").innerHTML.length > 100, "Le tableau de groupes doit être rendu.");
  assert.ok(getElementById("diagnostics").innerHTML.length > 100, "Les diagnostics doivent être rendus.");
  assert.equal(getElementById("exportJson").disabled, false);
  assert.equal(getElementById("exportCsv").disabled, false);

  getElementById("cesRise").value = "1";
  getElementById("cesSame").value = "3";
  getElementById("cesFall").value = "5";
  getElementById("cesGroup").value = "groupe";
  getElementById("cesCalculate").handlers.click();
  assert.match(getElementById("cesStatus").textContent, /Calcul terminé/);
  assert.match(getElementById("cesResults").innerHTML, /CES-01/);
  assert.match(getElementById("cesResults").innerHTML, /CES-08/);
  assert.match(getElementById("cesResults").innerHTML, /Différence médianes/);

  // Test réel du parseur CSV : séparateur point-virgule, guillemets et décimale française.
  const csv = 'score;groupe;poids\n"1,5";A;2\n2;B;1\n3;A;1';
  await getElementById("file").handlers.change({
    target: { files: [{ name: "test_import.csv", text: async () => csv }] }
  });
  assert.match(getElementById("loadStatus").textContent, /3 lignes chargées/);
  assert.equal(getElementById("valueVar").value, "score");
  getElementById("groupVar").value = "groupe";
  getElementById("weightVar").value = "poids";
  getElementById("analyse").handlers.click();
  assert.match(getElementById("analysisStatus").textContent, /Calcul terminé/);
  assert.ok(getElementById("results").innerHTML.includes("1,5") || getElementById("results").innerHTML.includes("1,50"));
  assert.ok(getElementById("groups").innerHTML.includes("A") && getElementById("groups").innerHTML.includes("B"));

  console.log("PASS: syntaxe, confidentialité locale, cinq tests numériques, jeu synthétique, import CSV réel et analyse par groupes.");
}
main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
