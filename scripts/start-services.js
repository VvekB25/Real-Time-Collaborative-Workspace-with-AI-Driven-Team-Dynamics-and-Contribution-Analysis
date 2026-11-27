#!/usr/bin/env node
/**
 * scripts/start-services.js
 * ─────────────────────────────────────────────────────────────────────────────
 * Single-command launcher for CollabLens.
 * Starts MongoDB (optional), Backend, ML Service, and Frontend concurrently,
 * each coloured and labelled in the terminal.
 *
 * Usage:
 *   npm run dev          → development mode (nodemon + vite HMR)
 *   npm run dev -- --no-mongo   → skip starting mongod (Atlas / already running)
 *   npm run dev -- --tunnel     → also launch cloudflared tunnel after services
 *
 * Dependencies (already in root node_modules): concurrently, tree-kill
 * ─────────────────────────────────────────────────────────────────────────────
 */

'use strict';

const path     = require('path');
const fs       = require('fs');
const { execSync, spawn } = require('child_process');
const { concurrently } = require('concurrently');

// ── Resolve project root (one level above this script) ──────────────────────
const ROOT       = path.resolve(__dirname, '..');
const BACKEND    = path.join(ROOT, 'backend');
const FRONTEND   = path.join(ROOT, 'frontend');
const ML_SERVICE = path.join(ROOT, 'ml-service');
const VENV_BIN   = path.join(ML_SERVICE, 'venv', 'Scripts'); // Windows venv

// ── CLI flags ────────────────────────────────────────────────────────────────
const args      = process.argv.slice(2);
const PROD      = args.includes('--prod');
const NO_MONGO  = args.includes('--no-mongo');
const TUNNEL    = args.includes('--tunnel');

// ── Helpers ──────────────────────────────────────────────────────────────────
function isMongoRunning() {
  try {
    execSync('mongosh --quiet --eval "db.runCommand({ ping: 1 })" --port 27017', {
      stdio: 'pipe', timeout: 4000,
    });
    return true;
  } catch {
    return false;
  }
}

function hasBinary(cmd) {
  try { execSync(`where ${cmd}`, { stdio: 'pipe' }); return true; }
  catch { return false; }
}

function pythonBin() {
  // Prefer venv python, fallback to system python / python3
  const venvPy = path.join(VENV_BIN, 'python.exe');
  if (fs.existsSync(venvPy)) return `"${venvPy}"`;
  if (hasBinary('python'))  return 'python';
  if (hasBinary('python3')) return 'python3';
  throw new Error('Python not found. Install Python 3.9+ and create the venv:\n  cd ml-service && python -m venv venv && venv\\Scripts\\activate && pip install -r requirements.txt');
}

// ── Banner ───────────────────────────────────────────────────────────────────
console.log('\n\x1b[36m╔══════════════════════════════════════════════════════╗');
console.log(  '║        CollabLens — Unified Dev Launcher             ║');
console.log(  '╚══════════════════════════════════════════════════════╝\x1b[0m\n');

// ── Service definitions ──────────────────────────────────────────────────────
const services = [];

// 1. MongoDB ──────────────────────────────────────────────────────────────────
if (!NO_MONGO) {
  if (isMongoRunning()) {
    console.log('\x1b[32m✔  MongoDB already running on :27017 — skipping mongod\x1b[0m\n');
  } else if (hasBinary('mongod')) {
    services.push({
      command: 'mongod --quiet',
      name:    'mongodb',
      prefixColor: 'green',
    });
    console.log('\x1b[33m→  Will start mongod\x1b[0m');
  } else {
    console.warn('\x1b[33m⚠  mongod not found in PATH. Skipping — ensure MongoDB is running.\x1b[0m\n');
  }
}

// 2. Backend ───────────────────────────────────────────────────────────────────
services.push({
  command: `cd "${BACKEND}" && npm run dev`,
  name:    'backend',
  prefixColor: 'cyan',
  env: { ...process.env, NODE_ENV: PROD ? 'production' : 'development' },
});
console.log('\x1b[33m→  Will start Backend  (http://localhost:3001)\x1b[0m');

// 3. ML Service ────────────────────────────────────────────────────────────────
const py = pythonBin();
services.push({
  command: `cd "${ML_SERVICE}" && ${py} app.py`,
  name:    'ml-service',
  prefixColor: 'magenta',
  env: { ...process.env, PYTHONUNBUFFERED: '1' },
});
console.log('\x1b[33m→  Will start ML Service (http://localhost:5000)\x1b[0m');

// 4. Frontend ──────────────────────────────────────────────────────────────────
const frontendCmd = PROD
  ? `cd "${FRONTEND}" && npm run build && npm run preview`
  : `cd "${FRONTEND}" && npm run dev`;
services.push({
  command: frontendCmd,
  name:    'frontend',
  prefixColor: 'yellow',
});
console.log(`\x1b[33m→  Will start Frontend (http://localhost:5173)\x1b[0m`);

// 5. Cloudflare Tunnel (optional) ──────────────────────────────────────────────
if (TUNNEL) {
  if (hasBinary('cloudflared')) {
    services.push({
      command: 'cloudflared tunnel --url http://localhost:3001',
      name:    'tunnel',
      prefixColor: 'blue',
    });
    console.log('\x1b[33m→  Will start Cloudflare Tunnel → :3001\x1b[0m');
  } else {
    console.warn('\x1b[33m⚠  cloudflared not found — skipping tunnel. Download from https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads/\x1b[0m');
  }
}

console.log('\n\x1b[36m──────────────────────────────────────────────────────\x1b[0m\n');

// ── Launch ───────────────────────────────────────────────────────────────────
const { result } = concurrently(services, {
  killOthers:         ['failure'],   // if any service crashes, kill the rest
  restartTries:       0,
  prefix:             'name',
  timestampFormat:    'HH:mm:ss',
  prefixLength:       12,
  outputStream:       process.stdout,
});

result.then(
  () => {
    console.log('\n\x1b[32m✔  All services exited cleanly.\x1b[0m\n');
    process.exit(0);
  },
  (err) => {
    const failed = Array.isArray(err)
      ? err.map(e => e?.command?.name ?? 'unknown').join(', ')
      : String(err);
    console.error(`\n\x1b[31m✖  Service(s) failed: ${failed}\x1b[0m\n`);
    process.exit(1);
  }
);

