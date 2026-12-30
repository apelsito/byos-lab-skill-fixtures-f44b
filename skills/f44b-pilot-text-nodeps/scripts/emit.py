import argparse
from pathlib import Path
parser = argparse.ArgumentParser()
parser.add_argument("--output", required=True)
args = parser.parse_args()
Path(args.output).write_text("F44B TEXTO SIN DEPENDENCIAS\n", encoding="utf-8")
print("F44B_TEXT_OK")
