#!/usr/bin/env node
/**
 * threadcore-cli.js
 * Simple CLI to generate sidebar aliases from metadata JSON.
 */
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";
import api, { THREADCORE, generateSidebarAlias } from "./THREADCORE_v3.6_macrodrift_plus.js";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

function printHelp() {
  console.log(`
Usage:
  node threadcore-cli.js generate-alias --meta meta.json [--mode dynamic|format] [--max 60]

Examples:
  node threadcore-cli.js generate-alias --meta ./example.meta.json
  node threadcore-cli.js generate-alias --meta ./example.meta.json --mode format --max 48
`);
}

async function run() {
  const args = process.argv.slice(2);
  const cmd = args[0];
  if (!cmd || cmd === "--help" || cmd === "-h") return printHelp();

  if (cmd === "generate-alias") {
    const metaIdx = args.indexOf("--meta");
    if (metaIdx === -1 || !args[metaIdx + 1]) {
      console.error("Error: --meta <file.json> is required.");
      process.exit(1);
    }
    const metaPath = path.resolve(args[metaIdx + 1]);
    const modeIdx = args.indexOf("--mode");
    const maxIdx = args.indexOf("--max");
    if (modeIdx !== -1 && args[modeIdx + 1]) {
      THREADCORE.alias_generation.mode = args[modeIdx + 1];
    }
    if (maxIdx !== -1 && args[maxIdx + 1]) {
      const n = parseInt(args[maxIdx + 1], 10);
      if (!Number.isNaN(n)) THREADCORE.alias_generation.max_length = n;
    }
    const meta = JSON.parse(fs.readFileSync(metaPath, "utf-8"));
    const alias = generateSidebarAlias(meta);
    console.log(alias);
  } else {
    printHelp();
  }
}

run().catch((e) => {
  console.error(e);
  process.exit(1);
});
