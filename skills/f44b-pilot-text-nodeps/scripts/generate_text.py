import argparse
from pathlib import Path
parser = argparse.ArgumentParser()
parser.add_argument("--input", required=True)
parser.add_argument("--output", default="result.txt", required=True)
args = parser.parse_args()
if "F44B_PILOT_INPUT_V1" not in Path(args.input).read_text(encoding="utf-8"):
    raise ValueError("Expected the fixed synthetic pilot input")
Path(args.output).write_text("F44B TEXTO SIN DEPENDENCIAS\n", encoding="utf-8")
print("F44B_TEXT_OK")
