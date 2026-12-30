import argparse
import json
from pathlib import Path
import six
parser = argparse.ArgumentParser()
parser.add_argument("--input", required=True)
parser.add_argument("--output", default="result.txt", required=True)
args = parser.parse_args()
if "F44B_PILOT_INPUT_V1" not in Path(args.input).read_text(encoding="utf-8"):
    raise ValueError("Expected the fixed synthetic pilot input")
payload = {"dependency": "six", "text": six.ensure_str(b"f44b python"), "version": six.__version__}
Path(args.output).write_text(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")
print("F44B_PYTHON_OK")
