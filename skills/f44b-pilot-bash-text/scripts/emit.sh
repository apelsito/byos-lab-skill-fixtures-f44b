#!/bin/bash
set -eu
if [ "$#" -ne 2 ] || [ "$1" != '--output' ]; then exit 2; fi
printf 'f44b bash local text\n' | tr '[:lower:]' '[:upper:]' > "$2"
printf 'F44B_BASH_OK\n'
