const fs = require('node:fs');
const isNumber = require('is-number');
if (process.argv.length !== 6 || process.argv[2] !== '--input' || process.argv[4] !== '--output') {
  throw new Error('Expected --input and --output');
}
if (!fs.readFileSync(process.argv[3], 'utf8').includes('F44B_PILOT_INPUT_V1')) {
  throw new Error('Expected the fixed synthetic pilot input');
}
const output = process.argv[5] || 'result.txt';
const payload = {dependency: 'is-number', numeric: isNumber('42'), text: isNumber('f44b')};
fs.writeFileSync(output, JSON.stringify(payload) + '\n', 'utf8');
console.log('F44B_NODE_OK');
