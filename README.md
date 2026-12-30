# Offline skill fixture: f44b-pilot-python-six

This branch contains exactly one synthetic skill under `skills/`. Import branch
`pilot-python` with `skills_path=skills` through the normal approved workflow.
See `main` for the complete collection and branch table. No private data,
credentials, network access or package installers are present in the scripts.

The expected original output bytes and SHA-256 digest are recorded in
`expected-outputs.json`. Source code is MIT licensed; see [LICENSE](LICENSE).
The declared public dependencies retain their own licenses.

Direct batch script mode is enabled. Use the single `pilot-input.md` file as
the uploaded source, disable image/vision processing and execute with one worker.
The platform supplies the declared `--input` and `--output` paths. Run the text
branch successfully before importing a branch that declares dependencies.

## Descriptive workspace I/O metadata

The Python and Node fixtures declare `permissions: [file_read, file_write]` to
describe their intended workspace I/O to static analyzers: reading the staged
input and writing the declared result already authorized by the execution host.
This metadata is not a host permission grant, adds no tool names, and grants no
access to platform files. The existing host tool policy and workspace execution
boundary remain authoritative. The four `allowed-tools` names are unchanged.
