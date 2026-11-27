#!/usr/bin/env node
/**
 * scripts/check-health.js
 * ─────────────────────────────────────────────────────────────────────────────
 * Pings each CollabLens service and reports its status.
 *
 * Usage:  npm run health
 * ─────────────────────────────────────────────────────────────────────────────
 */

'use strict';

const http = require('http');

const CHECKS = [
  { label: 'Backend     ', url: 'http://localhost:3001/api/health', fallback: 'http://localhost:3001' },
  { label: 'ML Service  ', url: 'http://localhost:5000/health',     fallback: 'http://localhost:5000' },
  { label: 'Frontend    ', url: 'http://localhost:5173',            fallback: null },
];

console.log('\n\x1b[36m╔══════════════════════════════════════════════════════╗');
console.log(  '║        CollabLens — Health Check                     ║');
console.log(  '╚══════════════════════════════════════════════════════╝\x1b[0m\n');

function ping(url) {
  return new Promise((resolve) => {
    const timeout = setTimeout(() => resolve({ ok: false, status: 'TIMEOUT' }), 4000);
    try {
      http.get(url, (res) => {
        clearTimeout(timeout);
        resolve({ ok: res.statusCode < 500, status: res.statusCode });
        res.resume();
      }).on('error', (e) => {
        clearTimeout(timeout);
        resolve({ ok: false, status: e.code || 'ERROR' });
      });
    } catch (e) {
      clearTimeout(timeout);
      resolve({ ok: false, status: e.message });
    }
  });
}

async function main() {
  let allOk = true;
  for (const { label, url, fallback } of CHECKS) {
    let result = await ping(url);
    if (!result.ok && fallback) {
      result = await ping(fallback);
    }
    const icon   = result.ok ? '\x1b[32m✔\x1b[0m' : '\x1b[31m✖\x1b[0m';
    const colour = result.ok ? '\x1b[32m' : '\x1b[31m';
    console.log(`  ${icon}  ${label}  ${colour}${result.status}\x1b[0m  (${url})`);
    if (!result.ok) allOk = false;
  }
  console.log();
  if (allOk) {
    console.log('\x1b[32m  All services are healthy! 🚀\x1b[0m\n');
  } else {
    console.log('\x1b[31m  Some services are not reachable. Run: npm run dev\x1b[0m\n');
    process.exit(1);
  }
}

main();

