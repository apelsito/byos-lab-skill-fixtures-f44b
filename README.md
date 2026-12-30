# Offline skill fixture: f44b-pilot-bash-text

This branch contains exactly one synthetic skill under `skills/`. Import branch
`pilot-bash` with `skills_path=skills` through the normal approved workflow.
See `main` for the complete collection and branch table. No private data,
credentials, network access or package installers are present in the scripts.

The expected original output bytes and SHA-256 digest are recorded in
`expected-outputs.json`. Source code is MIT licensed; see [LICENSE](LICENSE).
The declared public dependencies retain their own licenses.

Batch execution is deliberately disabled for this Bash fixture. It is for
inspection and routes that explicitly admit shell. A route that rejects shell
must keep rejecting it; do not wrap this script in another language to bypass
that policy. No model-driven invocation is required or authorized by this fixture.
