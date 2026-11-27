#!/usr/bin/env node
/**
 * scripts/stop-services.js
 * ─────────────────────────────────────────────────────────────────────────────
 * Gracefully stops all CollabLens services that were started by the launcher.
 * Works by killing processes listening on the known ports + mongod.
 *
 * Usage:  npm run stop
 * ─────────────────────────────────────────────────────────────────────────────
 */

'use strict';

const { execSync } = require('child_process');
const kill         = require('tree-kill');

const PORTS = [
  { port: 3001,  label: 'Backend'     },
  { port: 5000,  label: 'ML Service'  },
  { port: 5173,  label: 'Frontend'    },
  { port: 4173,  label: 'Frontend (preview)' },
  { port: 27017, label: 'MongoDB'     },
];

console.log('\n\x1b[36m╔══════════════════════════════════════════════════════╗');
console.log(  '║        CollabLens — Stopping Services                ║');
console.log(  '╚══════════════════════════════════════════════════════╝\x1b[0m\n');

function getPidOnPort(port) {
  try {
    // netstat -ano lists PID in last column for LISTENING entries
    const out = execSync(
      `netstat -ano | findstr ":${port} " | findstr "LISTENING"`,
      { encoding: 'utf8', stdio: ['pipe','pipe','pipe'] }
    );
    const lines = out.trim().split('\n').filter(Boolean);
    if (!lines.length) return null;
    const pid = parseInt(lines[0].trim().split(/\s+/).pop(), 10);
    return isNaN(pid) ? null : pid;
  } catch {
    return null;
  }
}

let stopped = 0;

for (const { port, label } of PORTS) {
  const pid = getPidOnPort(port);
  if (!pid) {
    console.log(`\x1b[90m  ${label.padEnd(22)} :${port}  — not running\x1b[0m`);
    continue;
  }
  try {
    kill(pid, 'SIGTERM', (err) => {
      if (err) {
        // fallback: taskkill
        try { execSync(`taskkill /PID ${pid} /F /T`, { stdio: 'pipe' }); } catch {}
      }
    });
    console.log(`\x1b[32m  ✔ Stopped ${label.padEnd(20)} :${port}  (PID ${pid})\x1b[0m`);
    stopped++;
  } catch (e) {
    console.error(`\x1b[31m  ✖ Failed to stop ${label} on :${port}: ${e.message}\x1b[0m`);
  }
}

console.log(`\n\x1b[36m  Done. ${stopped} service(s) stopped.\x1b[0m\n`);

