---
name: f44b-pilot-node-number
description: Transform fixed synthetic text and return an exact original for the F4.4B authorized offline pilot.
license: MIT
allowed-tools: list_skill_files read_skill_file run_skill_script save_output_file
run_as_batch: false
---

# F4.4B synthetic offline pilot

This skill accepts no user content and uses no network. Execute
`scripts/emit.cjs` once with `--output result.txt`. Preserve the exact output
bytes, save `result.txt` with `save_output_file` and return its download link.
Report a policy rejection or runtime failure without retrying the script.
Do not fetch packages or change a policy from inside this skill.
