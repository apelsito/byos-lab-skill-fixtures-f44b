---
name: f44b-pilot-node-number
description: Transform fixed synthetic text and return an exact original for the F4.4B authorized offline pilot.
license: MIT
allowed-tools: list_skill_files read_skill_file run_skill_script save_output_file
permissions: [file_read, file_write]
run_as_batch: true
---

# F4.4B synthetic offline pilot

This skill only accepts the fixed synthetic pilot marker and uses no network.
Execute `scripts/generate_number.cjs` once with `--input pilot-input.md --output result.txt`.
In batch script mode the platform supplies the input and output paths. Preserve
the exact output bytes and return the original result file.
Report a policy rejection or runtime failure without retrying the script.
Do not fetch packages or change a policy from inside this skill.
