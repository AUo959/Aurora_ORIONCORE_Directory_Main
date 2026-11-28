/**
 * Minimal test harness (node).
 * Run: node test.js
 */
import fs from "fs";
import api, { generateSidebarAlias } from "./THREADCORE_v3.6_macrodrift_plus.js";

const meta = JSON.parse(fs.readFileSync("./example.meta.json", "utf-8"));
const alias = generateSidebarAlias(meta);
console.log("Generated Sidebar Alias:", alias);
