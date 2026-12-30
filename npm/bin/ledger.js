#!/usr/bin/env node
// Thin wrapper: runs the bundled Python reference parser (ledger.py).
const { spawnSync } = require("child_process");
const path = require("path");

const script = path.join(__dirname, "..", "ledger.py");
const py = process.platform === "win32" ? "python" : "python3";
const result = spawnSync(py, [script, ...process.argv.slice(2)], { stdio: "inherit" });

if (result.error) {
  console.error("couldn't start python3. install Python 3 and try again.");
  process.exit(1);
}
process.exit(result.status === null ? 1 : result.status);
