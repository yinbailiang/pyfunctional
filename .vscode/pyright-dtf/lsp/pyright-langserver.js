#!/usr/bin/env node
// pyright-langserver.js — run the pyright-dtf language server from the project venv.
//
// Pylance runs this file with its own Node runtime and the `--node-ipc` flag.
// The file name and the second line matter: Pylance resolves
// `python.analysis.pyrightVersion` to a local `.js` file and checks that the
// second line contains "pyright-langserver.js".
const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..', '..', '..');
const siteRoots = [path.join(root, '.venv', 'lib'), path.join(root, '.venv', 'Lib')];

let server;
for (const siteRoot of siteRoots) {
    if (!fs.existsSync(siteRoot)) {
        continue;
    }

    if (path.basename(siteRoot) === 'Lib') {
        const candidate = path.join(siteRoot, 'site-packages', 'pyright_dtf', 'dist', 'langserver.index.js');
        if (fs.existsSync(candidate)) {
            server = candidate;
            break;
        }
        continue;
    }

    for (const pythonDir of fs.readdirSync(siteRoot)) {
        const candidate = path.join(
            siteRoot,
            pythonDir,
            'site-packages',
            'pyright_dtf',
            'dist',
            'langserver.index.js',
        );
        if (fs.existsSync(candidate)) {
            server = candidate;
            break;
        }
    }

    if (server) {
        break;
    }
}

if (!server) {
    console.error('pyright-dtf is not installed in .venv; run `uv sync` first.');
    process.exit(1);
}

require(server);
