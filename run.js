const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const isWin = process.platform === 'win32';
const venvPy = isWin 
  ? path.join(__dirname, '.venv', 'Scripts', 'python.exe')
  : path.join(__dirname, '.venv', 'bin', 'python');

const pyCmd = fs.existsSync(venvPy) ? venvPy : 'python';
const targetScript = process.argv[2] || 'server.py';
const extraArgs = process.argv.slice(3);

const child = spawn(pyCmd, [targetScript, ...extraArgs], { stdio: 'inherit', shell: false });
child.on('exit', (code) => process.exit(code || 0));
