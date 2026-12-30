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
