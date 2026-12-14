#!/usr/bin/env node
"use strict";

const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");

const REPO_ROOT = path.resolve(__dirname, "..");
const SOURCE_SKILLS = path.join(REPO_ROOT, ".agents", "skills");
const PKG = JSON.parse(fs.readFileSync(path.join(REPO_ROOT, "package.json"), "utf8"));

function getSkillCount() {
  return fs.readdirSync(SOURCE_SKILLS, { withFileTypes: true }).filter((d) => d.isDirectory()).length;
}

function printHelp() {
  process.stdout.write(`universal-ai-skills v${PKG.version}

Install and manage ${getSkillCount()} model-agnostic AI coding & AI engineering skills.

Usage:
  universal-ai-skills list [--json]
  universal-ai-skills init [target-dir] [--claude] [--dry-run] [--force]
  universal-ai-skills global-antigravity [--dry-run]
  universal-ai-skills --help | --version

Examples:
  universal-ai-skills list
  universal-ai-skills init . --claude
  universal-ai-skills global-antigravity
`);
}

function parseSkillMeta(skillDir) {
  const skillFile = path.join(SOURCE_SKILLS, skillDir, "SKILL.md");
  const raw = fs.readFileSync(skillFile, "utf8");
  const match = raw.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  const meta = { name: skillDir, description: "" };
  if (!match) return meta;
  for (const line of match[1].split(/\r?\n/)) {
    const idx = line.indexOf(":");
    if (idx === -1) continue;
    const key = line.slice(0, idx).trim();
    let val = line.slice(idx + 1).trim();
    if ((val.startsWith('"') && val.endsWith('"')) || (val.startsWith("'") && val.endsWith("'"))) {
      val = val.slice(1, -1);
    }
    if (key === "name" || key === "description") meta[key] = val;
  }
  return meta;
}

function listSkills(asJson) {
  const dirs = fs.readdirSync(SOURCE_SKILLS, { withFileTypes: true })
    .filter((d) => d.isDirectory())
    .map((d) => d.name)
    .sort();
  const skills = dirs.map(parseSkillMeta);
  if (asJson) {
    process.stdout.write(`${JSON.stringify({ count: skills.length, skills }, null, 2)}\n`);
    return;
  }
  process.stdout.write(`Available universal AI skills (${skills.length}):\n\n`);
  for (const skill of skills) {
    process.stdout.write(`- ${skill.name}: ${skill.description}\n`);
  }
}

function copyDirRecursive(src, dest) {
  fs.mkdirSync(dest, { recursive: true });
  for (const entry of fs.readdirSync(src, { withFileTypes: true })) {
    const srcPath = path.join(src, entry.name);
    const destPath = path.join(dest, entry.name);
    if (entry.isDirectory()) {
      copyDirRecursive(srcPath, destPath);
    } else {
      fs.copyFileSync(srcPath, destPath);
    }
  }
}

function copyFileIfWanted(src, dest, force) {
  if (!force && fs.existsSync(dest)) return false;
  fs.copyFileSync(src, dest);
  return true;
}

function initProject(args) {
  let target = process.cwd();
  let includeClaude = false;
  let dryRun = false;
  let force = false;

  for (const arg of args) {
    if (arg === "--claude") includeClaude = true;
    else if (arg === "--dry-run") dryRun = true;
    else if (arg === "--force") force = true;
    else if (arg.startsWith("-")) {
      process.stderr.write(`Unknown option for init: ${arg}\n`);
      process.exit(2);
    } else {
      target = path.resolve(arg);
    }
  }

  const agentsDest = path.join(target, ".agents", "skills");
  const claudeDest = path.join(target, ".claude", "skills");
  if (dryRun) {
    const count = getSkillCount();
    process.stdout.write(`[dry-run] Would install ${count} skills into ${agentsDest}\n`);
    if (includeClaude) {
      process.stdout.write(`[dry-run] Would mirror ${count} skills into ${claudeDest}\n`);
    }
    return;
  }

  copyDirRecursive(SOURCE_SKILLS, agentsDest);
  copyFileIfWanted(path.join(REPO_ROOT, "AGENTS.md"), path.join(target, "AGENTS.md"), force);
  if (includeClaude) {
    copyDirRecursive(SOURCE_SKILLS, claudeDest);
    copyFileIfWanted(path.join(REPO_ROOT, "CLAUDE.md"), path.join(target, "CLAUDE.md"), force);
  }
  process.stdout.write(`Installed universal AI skills into ${target}\n`);
}

function registerGlobalAntigravity(dryRun) {
  const configDir = path.join(os.homedir(), ".gemini", "config");
  const manifestPath = path.join(configDir, "skills.json");
  const normalized = SOURCE_SKILLS.replace(/\\/g, "/");

  let manifest = { entries: [] };
  if (fs.existsSync(manifestPath)) {
    manifest = JSON.parse(fs.readFileSync(manifestPath, "utf8"));
    if (!Array.isArray(manifest.entries)) manifest.entries = [];
  }

  const exists = manifest.entries.some((entry) => entry && entry.path === normalized);
  if (dryRun) {
    process.stdout.write(`[dry-run] ${manifestPath} -> ${normalized} (alreadyPresent=${exists})\n`);
    return;
  }

  if (!exists) {
    fs.mkdirSync(configDir, { recursive: true });
    manifest.entries.push({ path: normalized });
    fs.writeFileSync(manifestPath, `${JSON.stringify(manifest, null, 2)}\n`, "utf8");
  }
  process.stdout.write(`Registered ${normalized} in ${manifestPath}\n`);
}

function main() {
  const argv = process.argv.slice(2);
  if (argv.length === 0 || argv.includes("-h") || argv.includes("--help")) {
    printHelp();
    return;
  }
  if (argv.includes("-v") || argv.includes("--version")) {
    process.stdout.write(`${PKG.version}\n`);
    return;
  }

  const [cmd, ...rest] = argv;
  if (cmd === "list") {
    listSkills(rest.includes("--json"));
    return;
  }
  if (cmd === "init") {
    initProject(rest);
    return;
  }
  if (cmd === "global-antigravity") {
    registerGlobalAntigravity(rest.includes("--dry-run"));
    return;
  }

  process.stderr.write(`Unknown command: ${cmd}\nRun --help for usage.\n`);
  process.exit(2);
}

main();
