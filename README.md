# Offline skill fixtures

Four small, synthetic skills for checking offline skill execution and exact
output delivery. They contain no credentials or private data and do not make
network requests. Python and Node accept only the fixed marker in
`pilot-input.md`; Bash transforms fixed local text.

Import one branch at a time with `skills_path=skills`. Each `pilot-*` branch
contains exactly one skill, so the first import cannot start package resolution.
Run and verify the text case before importing either dependency case.

| Import branch | Skill | Dependency | Direct batch script |
| --- | --- | --- | --- |
| `pilot-text` | `f44b-pilot-text-nodeps` | None | Enabled |
| `pilot-python` | `f44b-pilot-python-six` | `six==1.17.0` | Enabled |
| `pilot-node` | `f44b-pilot-node-number` | `is-number@7.0.0` | Enabled |
| `pilot-bash` | `f44b-pilot-bash-text` | None | Disabled |

`main` contains the complete source collection for review; use the separate
branches for sequential imports. Each branch keeps the same `skills` root.
Use your normal skill approval and execution workflow; these fixtures do not
bypass it.

The Python and Node entry points are `scripts/generate_*` and declare required
`--input`/`--output` path arguments in `scripts/manifest.json`. They support the
existing deterministic batch script contract. Use the supplied `pilot-input.md`
as the single input document, with image/vision processing disabled.

The Bash fixture is provided for inspection and for execution routes that
explicitly admit shell. It is deliberately not opted into a direct batch route
that rejects shell. Do not wrap it in another language to bypass a policy.

`expected-outputs.json` records exact output text, byte lengths, SHA-256 digests,
standard output and invocation arguments. Preserve original bytes when comparing
them. The platform must download and verify the declared public packages before
offline installation; the scripts do not install packages themselves.

Source code is MIT licensed; see [LICENSE](LICENSE). Public dependencies retain
their own licenses. A successful local script does not establish approval,
isolation, package verification or output custody of an execution platform.

## Descriptive workspace I/O metadata

The Python and Node fixtures declare `permissions: [file_read, file_write]` to
describe their intended workspace I/O to static analyzers: reading the staged
input and writing the declared result already authorized by the execution host.
This metadata is not a host permission grant, adds no tool names, and grants no
access to platform files. The existing host tool policy and workspace execution
boundary remain authoritative. The four `allowed-tools` names are unchanged.
