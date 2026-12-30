# Offline skill fixtures

Four small, synthetic skills for checking offline skill execution and exact
output delivery. The skills use fixed text, do not accept user content and do
not make network requests. They do not contain credentials or private data.

Import the collection from the `skills` directory (`skills_path=skills`) on
branch `main`. Run the skills sequentially in the order below. Use your normal
skill approval and execution workflow; the collection does not bypass it.

| Skill | Runtime | Dependency |
| --- | --- | --- |
| `f44b-pilot-text-nodeps` | Python standard library | None |
| `f44b-pilot-python-six` | Python | `six==1.17.0` |
| `f44b-pilot-node-number` | Node.js | `is-number@7.0.0` |
| `f44b-pilot-bash-text` | Bash and `tr` | None |

Each skill declares its script and the required `--output result.txt` argument
in `scripts/manifest.json`. Its `SKILL.md` describes the action. The package
declarations belong to the individual skill root; download and verify packages
through the execution platform before offline installation. The scripts do not
install packages themselves.

`expected-outputs.json` records the exact output text, byte lengths, SHA-256
digests, standard output and invocation arguments. Preserve original file bytes
when comparing them. A successful script does not on its own establish that
approval, isolation, package verification or output custody worked.

The source code in this repository is licensed under MIT; see [LICENSE](LICENSE).
The declared public dependencies retain their own licenses.
