const fs = require('node:fs');
const isNumber = require('is-number');
if (process.argv.length !== 4 || process.argv[2] !== '--output') throw new Error('Expected --output');
const payload = {dependency: 'is-number', numeric: isNumber('42'), text: isNumber('f44b')};
fs.writeFileSync(process.argv[3], JSON.stringify(payload) + '\n', 'utf8');
console.log('F44B_NODE_OK');
