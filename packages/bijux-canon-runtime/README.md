# bijux-canon-runtime

<!-- bijux-canon-badges:generated:start -->
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776AB?logo=python&logoColor=white)](https://pypi.org/project/bijux-canon-runtime/)
[![Typing: typed](https://img.shields.io/badge/typing-typed%20(PEP%20561)-0A7BBB)](https://pypi.org/project/bijux-canon-runtime/)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-0F766E)](https://github.com/bijux/bijux-canon/blob/main/LICENSE)
[![CI Status](https://github.com/bijux/bijux-canon/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/bijux/bijux-canon/actions/workflows/verify.yml?query=branch%3Amain)
[![GitHub Repository](https://img.shields.io/badge/github-bijux%2Fbijux--canon-181717?logo=github)](https://github.com/bijux/bijux-canon)

[![bijux-canon-runtime](https://img.shields.io/pypi/v/bijux-canon-runtime?label=runtime&logo=pypi)](https://pypi.org/project/bijux-canon-runtime/)
[![bijux-canon](https://img.shields.io/pypi/v/bijux-canon?label=bijux--canon&logo=pypi)](https://pypi.org/project/bijux-canon/)
[![bijux-canon-agent](https://img.shields.io/pypi/v/bijux-canon-agent?label=agent&logo=pypi)](https://pypi.org/project/bijux-canon-agent/)
[![bijux-canon-ingest](https://img.shields.io/pypi/v/bijux-canon-ingest?label=ingest&logo=pypi)](https://pypi.org/project/bijux-canon-ingest/)
[![bijux-canon-reason](https://img.shields.io/pypi/v/bijux-canon-reason?label=reason&logo=pypi)](https://pypi.org/project/bijux-canon-reason/)
[![bijux-canon-index](https://img.shields.io/pypi/v/bijux-canon-index?label=index&logo=pypi)](https://pypi.org/project/bijux-canon-index/)
[![agentic-flows](https://img.shields.io/pypi/v/agentic-flows?label=agentic--flows&logo=pypi)](https://pypi.org/project/agentic-flows/)
[![bijux-agent](https://img.shields.io/pypi/v/bijux-agent?label=bijux--agent&logo=pypi)](https://pypi.org/project/bijux-agent/)
[![bijux-rag](https://img.shields.io/pypi/v/bijux-rag?label=bijux--rag&logo=pypi)](https://pypi.org/project/bijux-rag/)
[![bijux-rar](https://img.shields.io/pypi/v/bijux-rar?label=bijux--rar&logo=pypi)](https://pypi.org/project/bijux-rar/)
[![bijux-vex](https://img.shields.io/pypi/v/bijux-vex?label=bijux--vex&logo=pypi)](https://pypi.org/project/bijux-vex/)

[![bijux-canon-runtime OCI release bundle](https://img.shields.io/badge/runtime-oci%20bundle-181717?logo=github)](https://github.com/bijux/bijux-canon/pkgs/container/bijux-canon%2Fbijux-canon-runtime)
[![bijux-canon OCI release bundle](https://img.shields.io/badge/bijux--canon-oci%20bundle-181717?logo=github)](https://github.com/bijux/bijux-canon/pkgs/container/bijux-canon%2Fbijux-canon)
[![bijux-canon-agent OCI release bundle](https://img.shields.io/badge/agent-oci%20bundle-181717?logo=github)](https://github.com/bijux/bijux-canon/pkgs/container/bijux-canon%2Fbijux-canon-agent)
[![bijux-canon-ingest OCI release bundle](https://img.shields.io/badge/ingest-oci%20bundle-181717?logo=github)](https://github.com/bijux/bijux-canon/pkgs/container/bijux-canon%2Fbijux-canon-ingest)
[![bijux-canon-reason OCI release bundle](https://img.shields.io/badge/reason-oci%20bundle-181717?logo=github)](https://github.com/bijux/bijux-canon/pkgs/container/bijux-canon%2Fbijux-canon-reason)
[![bijux-canon-index OCI release bundle](https://img.shields.io/badge/index-oci%20bundle-181717?logo=github)](https://github.com/bijux/bijux-canon/pkgs/container/bijux-canon%2Fbijux-canon-index)
[![agentic-flows OCI release bundle](https://img.shields.io/badge/agentic--flows-oci%20bundle-181717?logo=github)](https://github.com/bijux/bijux-canon/pkgs/container/bijux-canon%2Fagentic-flows)
[![bijux-agent OCI release bundle](https://img.shields.io/badge/bijux--agent-oci%20bundle-181717?logo=github)](https://github.com/bijux/bijux-canon/pkgs/container/bijux-canon%2Fbijux-agent)
[![bijux-rag OCI release bundle](https://img.shields.io/badge/bijux--rag-oci%20bundle-181717?logo=github)](https://github.com/bijux/bijux-canon/pkgs/container/bijux-canon%2Fbijux-rag)
[![bijux-rar OCI release bundle](https://img.shields.io/badge/bijux--rar-oci%20bundle-181717?logo=github)](https://github.com/bijux/bijux-canon/pkgs/container/bijux-canon%2Fbijux-rar)
[![bijux-vex OCI release bundle](https://img.shields.io/badge/bijux--vex-oci%20bundle-181717?logo=github)](https://github.com/bijux/bijux-canon/pkgs/container/bijux-canon%2Fbijux-vex)

[![bijux-canon-runtime docs](https://img.shields.io/badge/docs-runtime-2563EB?logo=materialformkdocs&logoColor=white)](https://bijux.io/bijux-canon/06-bijux-canon-runtime/)
[![bijux-canon-agent docs](https://img.shields.io/badge/docs-agent-2563EB?logo=materialformkdocs&logoColor=white)](https://bijux.io/bijux-canon/05-bijux-canon-agent/)
[![bijux-canon-ingest docs](https://img.shields.io/badge/docs-ingest-2563EB?logo=materialformkdocs&logoColor=white)](https://bijux.io/bijux-canon/02-bijux-canon-ingest/)
[![bijux-canon-reason docs](https://img.shields.io/badge/docs-reason-2563EB?logo=materialformkdocs&logoColor=white)](https://bijux.io/bijux-canon/04-bijux-canon-reason/)
[![bijux-canon-index docs](https://img.shields.io/badge/docs-index-2563EB?logo=materialformkdocs&logoColor=white)](https://bijux.io/bijux-canon/03-bijux-canon-index/)
<!-- bijux-canon-badges:generated:end -->

`bijux-canon-runtime` is the package that decides whether and how a flow runs,
what gets recorded about that run, and how a later replay should be judged. It
is the authority layer for execution, replay, runtime persistence, and
non-determinism governance.

If you need to understand plan versus run modes, replay acceptance, trace
capture, execution-store behavior, or non-determinism policy enforcement, start
here.

## Installation profiles

The base wheel is the complete `offline-lexical` installation. It does not
install or load an embedding model:

```bash
python -m pip install bijux-canon-runtime
```

Install `bijux-canon-runtime[local-cpu]` for the FAISS exact/ANN, local dense,
and local hybrid profiles. Install `bijux-canon-runtime[api]` for the HTTP
server and start it with the installed `bijux-canon-runtime-server` command.
On Linux, install the official CPU-only PyTorch wheel first so the
resolver does not select CUDA runtime packages:

```bash
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
python -m pip install 'bijux-canon-runtime[local-cpu]'
```

The repository workspace installer selects hash-locked official CPU wheels
from `configs/runtime/pytorch-cpu.json` when `local-cpu` is selected on Linux
x86_64 or ARM64, for Python 3.11–3.14. Other extras and platforms keep their
existing acquisition behavior. The universal workspace lock still contains
optional GPU dependencies for generic embedding installations; their presence
does not qualify a CPU installation. The installed CPU capability probe checks
`torch.version.cuda` and rejects installed NVIDIA distributions.

The `local-cpu` extra provides code and native libraries; model acquisition
remains an explicit `bijux-canon-index model acquire` operation. On macOS,
`local-cpu` is supported on Python 3.11 only: newer FAISS wheels conflict with
PyTorch's OpenMP runtime, and the safe FAISS 1.7.4 wheel has no newer Python
ABI. The base lexical and API profiles remain supported on Python 3.11–3.14.
The `bijux-cli` dependency publishes a Linux x86_64 wheel; Linux ARM64 hosts
currently need a C build toolchain so pip can build that dependency from its
source distribution.

## Authority Model

```mermaid
flowchart LR
    manifest["FlowManifest"] --> resolver["contract + dataset resolution"]
    resolver --> plan["ExecutionPlan"]
    plan --> execution["budgeted execution"]
    execution --> arbitration["verification arbitration"]
    arbitration --> store["DuckDB run + artifact store"]
    store --> replay["replay envelope + verdict"]
```

The manifest declares flow and tenant identity, state, determinism level,
replay acceptability, entropy budget, replay envelope, dataset descriptor,
agents, dependencies, retrieval contracts, verification gates, allowed
variance, nondeterminism intent, and replay mode. It is immutable structural
input; resolution and execution enforce semantic validity.

Runtime authority is narrower than arbitrary orchestration power. Authority
tokens constrain who may execute or override a decision. Verification rules
run at declared phases, and arbitration determines whether findings block,
qualify, or permit continuation. Human intervention is recorded as replayable
state rather than an invisible exception.

## Run Modes

| Mode | Execution | Persistence and authority posture |
| --- | --- | --- |
| `plan` | resolves and constructs the immutable plan | no step execution |
| `dry-run` | exercises preparation and checks | no normal live side effects |
| `live` | runs declared steps | full policy, trace, verification, and persistence path |
| `observe` | observes execution evidence | does not silently acquire live authority |
| `unsafe` | permits explicitly reduced guarantees | remains labelled unsafe in the run record |

Plan and dry-run do not invoke lower-package intelligence. Observe evaluates a
supplied run. Those modes can prove planning, synthetic execution records, or
verification behavior without proving that live package adapters are
callable. Live and unsafe execution cross the adapter boundary when their
steps require agent, retrieval, vector-contract, or reasoning work.

## Executable Product Boundary

```mermaid
flowchart LR
    request["typed v2 request"] --> plan["deterministic operation plan"]
    plan --> ingest["durable corpus"]
    ingest --> index["profile-selected index"]
    index --> retrieval["bounded evidence"]
    retrieval --> reason["grounded claims + citations"]
    reason --> agent["bounded research workflow"]
    agent --> records["run, attempt, artifacts, events"]
```

The installed v2 application composes the canonical ingest, index, reason, and
agent packages behind one durable job authority. `offline-lexical` executes the
complete local path without an embedding model, hosted provider, or secret.
Dense profiles are admitted only after readiness validates their locked model
and backend requirements. Every accepted operation retains its request, plan,
run, attempt, transition artifacts, and terminal result in the configured
workspace.

## CLI Workflow

```bash
bijux-canon-runtime init --workspace ./canon-workspace --json
export BIJUX_CANON_RUNTIME_WORKING_ROOT=./canon-workspace

bijux-canon-runtime v2 run \
  "What evidence does this corpus support?" \
  --source-directory ./documents \
  --profile offline-lexical \
  --wait --wait-timeout-seconds 30
```

The command emits one JSON job-status document. Use its `job_id` with
`v2 result JOB_ID` to resolve the run and attempt identities, then use
`v2 inspect`, `v2 replay`, and `v2 compare` for bounded audit and comparison.
The same product path is available as separate `v2 ingest`, `v2 index`,
`v2 search`, `v2 ask`, and `v2 research` commands. Every submission also
accepts `--request FILE` for strict request-file automation.

The legacy manifest commands remain parseable for compatibility but are hidden
from top-level help. New integrations should use the v2 command group.

## HTTP Contract

Initialize one workspace, then start the loopback-only default server:

```bash
bijux-canon-runtime init --workspace ./canon-workspace --json
bijux-canon-runtime-server --workspace ./canon-workspace
```

The installed v2 HTTP application exposes the same typed corpus, index, retrieval,
answer, research, run, inspection, replay, comparison, job, and evaluation
operations as the shared application service. Submission responses are bounded
job documents; result and inspection payloads require deliberate follow-up and
inspection collections are paginated. The CLI-only backup and restore commands
operate on local filesystem authority and are not HTTP endpoints. A governed
backup requires a quiescent workspace and retains the DuckDB authority, every
admitted CAS payload, workspace controls, local indexes, replay state, and
workspace-owned model state. Restore verifies that inventory before activating
an absent destination and preserves the logical workspace identity while
rewriting governed machine-local paths.

The server command exposes `/api/v2` only. The older v1 ASGI module remains a
separate compatibility contract whose run and replay endpoints return `501 Not
Implemented`; the installed server does not mount it. New integrations should
use the v2 schema pinned under
[`apis/bijux-canon-runtime/v2/`](../../apis/bijux-canon-runtime/v2/).

## Evaluate A Runtime Claim

| Claim | Evidence to inspect | What is not enough |
| --- | --- | --- |
| execution was authorized | authority token, manifest, resolved plan, mode, policy fingerprint | a completed lower-package call |
| the run is accepted | finalized trace, verification results, arbitration, certifiability | trace finalization alone |
| resume preserved identity | tenant, manifest, plan, dataset, policy, checkpoint, store | reusing a run ID |
| replay is exact | original envelope, retained inputs, event/artifact identity, verdict | similar final output |
| bounded replay is acceptable | original variance declaration and evaluated semantic diff | tolerance chosen after divergence |

Runtime records and judges declared execution. It cannot make an external tool
transactional, recover state that was never captured, or infer determinism
from a seed alone.

## Minimal Example

```python
from bijux_canon_runtime import RunMode, execute_flow
from bijux_canon_runtime.application.execute_flow import ExecutionConfig

result = execute_flow(
    manifest=my_manifest,
    config=ExecutionConfig(
        mode=RunMode.PLAN,
        determinism_level=my_manifest.determinism_level,
    ),
)
print(result.resolved_flow.manifest.flow_id)
assert result.trace is None
assert result.run_id is None
```

The default `execute_flow(manifest)` selects live, strict execution; it is not a
preview. Executable modes need a write store and the verification, authority,
and nondeterminism resources required by their policy.

The dependency-light package root exposes exactly `FlowManifest`, `RunMode`,
and `execute_flow`; the latter two are resolved lazily. Broader runtime models,
stores, policies, and service adapters remain in their owning modules. This
small root is an integration contract, not evidence that runtime hides the
lower-package boundaries it governs.

Treat result status as a lattice of distinct facts: step execution, trace
finalization, verification arbitration, certifiability, acceptance, and replay
verdict. A consumer that stores only “success” loses the distinction needed to
audit or safely replay the run.

## Package Continuity

[`bijux-canon`](https://pypi.org/project/bijux-canon/) and
[`agentic-flows`](https://pypi.org/project/agentic-flows/) are exact-version
compatibility distributions for this package. They preserve the
`bijux_canon` / `agentic_flows` import roots and the `bijux-canon` /
`agentic-flows` commands while delegating to runtime's modules and CLI. Neither
is an umbrella install for the complete package family or a separate runtime
implementation.

Use `bijux_canon_runtime` and `bijux-canon-runtime` in new integrations. See
the [compatibility catalog](https://bijux.io/bijux-canon/08-compat-packages/catalog/)
for verified mappings and the
[migration guide](https://bijux.io/bijux-canon/08-compat-packages/migration/migration-guidance/)
for consumer changes. The former
[`bijux/agentic-flows`](https://github.com/bijux/agentic-flows) repository is
historical; current implementation authority is this repository.

## Package Boundary

Runtime owns flow planning, execution authority, verification arbitration,
trace finalization, execution persistence, resume, and replay verdicts. It
consumes ingest, index, reason, and agent artifacts without redefining their
domain semantics. The execution store records external effects; it cannot roll
them back, so live executors require idempotency or compensation at their own
boundary.

## Persistence And Replay Evidence

- execution traces use stable event identity and causal ordering
- semantic run and request-plan identities include the effective Runtime
  configuration hash; changing retrieval policy, model, resource policy, or
  workspace authority cannot reuse an older execution as if behavior were
  unchanged
- artifacts carry tenant, type, scope, producer, parent, and content-hash
  identity; the artifact model does not contain the content payload
- the DuckDB execution store persists run and dataset identity, steps, events
  and their JSON payloads, checkpoints, artifact metadata, evidence metadata,
  entropy, tool invocations, and claim identifiers
- the run row retains the verification-policy fingerprint and arbitration
  decision, while verification and intervention detail may appear in events;
  there are no dedicated per-engine verification-result or replay-analysis
  tables in the current schema
- replay compares stored and current policy, dataset, environment, plan,
  entropy, and artifact identities before issuing a verdict
- crash recovery and partial failure retain recorded state rather than
  presenting an incomplete run as complete

The installed local composition stores immutable payloads in the workspace CAS
and registers every verified descriptor and dependency in the same DuckDB that
owns durable jobs and execution metadata. Job requests and results are CAS
objects linked by foreign keys, not private JSON in a second live database. A
legacy `jobs.sqlite` file is read only as migration input; new job transitions
are authoritative in `runtime.duckdb`. Moving or restoring a workspace therefore
requires the governed backup/restore path; a database file without its verified
CAS is not a complete Runtime authority.

Workspace format 5 hashes logical path roles separately from their resolved
machine locations, so equivalent relative and absolute spelling reopens the
same workspace identity after restart. Directly moving or copying a workspace
directory to a new root is not supported in this release: initialization names
`layout.root` as incompatible and leaves the moved copy unchanged. Use the
governed backup/restore path when relocation is required. Backup refuses
queued or running jobs and model state outside the workspace rather than
claiming an incomplete offline restore.

The v2 execution profile determines the index contract before work is queued.
`offline-lexical` workspaces may be initialized with only `--workspace`; their
index, retrieval, answer, and research plans never contain embedding or dense
steps. Corpus preparation retains a deterministic source archive containing the
verified original bytes, and each snapshot depends on both that archive and its
parsed preparation. The standalone SQLite FTS5 artifact retains the resulting
snapshot and citation lineage. `v2 ready --operation retrieve --profile offline-lexical`
therefore does not require a model or an active dense generation. Local hybrid
profiles instead preflight the locked model, installed archive backends, model
identity, and vector dimension before durable submission.

Installed research traces persist the complete candidate-adjudication reports,
not merely retrieval hit identifiers. Verification recomputes each report and
classification identity and requires coverage of every candidate across the
search history. The trace therefore retains the exact citation locator and text
hash behind supporting, opposing, limiting, irrelevant, ambiguous, or
unclassified evidence; a completed state cannot conceal material unclassified
content.

Installed grounded answers persist numbered, human-readable citations as well
as their machine authority. Each reference retains the retrieval, document,
chunk, source descriptor, exact locator and quote hashes, bibliography,
license, and provenance. Runtime inspection recomputes the citation set and
presentation from the persisted retrieval dependency; it refuses an internally
consistent claim graph that is detached from that dependency.

The inspection `provenance` record also traverses every citation from the claim
graph through retrieval, index, corpus snapshot, chunk mapping, and byte spans in
the retained source archive. It reports the parent durable job, authoritative
run, configuration, model lock (or explicit absence for lexical execution), and
artifact identities.
New-format runs fail inspection when any causal edge, identity, locator mapping,
source range, or retained byte digest is inconsistent. Older retained runs remain
inspectable with `legacy-unresolved` provenance because they predate source-byte
retention.

Runtime projects the request timeout, artifact ceiling, retrieval count, and
per-search candidate bound into an explicit installed Agent budget. Agent
reserves the complete call and result envelope before each planning, retrieval,
or convergence port invocation, charges only admitted work, and persists the
content-addressed policy, every reservation/charge decision, and measured usage
in the research trace. Verification replays that ledger exactly and rejects
altered usage, omitted decisions, or a terminal exhaustion that differs from
the ledger.

If cancellation arrives during an Agent-owned tool call, Agent records the
attempted call, retains any result that completed before the signal, prevents
later calls, and emits a typed `cancelled` research trace. Runtime accepts that
partial-success artifact only through the Agent adapter's explicit cancellation
validator; queued descendants remain cancelled. The exact signal and terminal
identity are persisted and can be verified independently.

The research artifact separates Agent disposition from Reason's convergence
observation. Its `status` is the typed Agent outcome, while
`convergence_status` and the bound convergence record retain the underlying
Reason decision. Runtime verification reconstructs the content-addressed
remaining-work record from observed requirements, material candidate
classifications, blocking gaps, and important unsearched claims; a coherent
but incomplete run cannot erase that work by relabeling itself completed.
The bound v2 convergence evidence also retains exact satisfied and remaining
requirement identities, candidate and classification denominators, unresolved
classification and gap identities, revised-answer verification, material
conflicts, and per-search marginal evidence values. Runtime recomputes these
facts from the persisted trace and refuses tampered or semantically divergent
termination records.
If cancellation or an Agent ledger limit prevents a Reason evaluation, Runtime
validates the separately versioned Agent terminal identity and the exact
remaining-work and budget records without claiming that semantic convergence
ran.

## Source Map

- [`src/bijux_canon_runtime/model`](https://github.com/bijux/bijux-canon/tree/main/packages/bijux-canon-runtime/src/bijux_canon_runtime/model) for durable runtime models
- [`src/bijux_canon_runtime/runtime`](https://github.com/bijux/bijux-canon/tree/main/packages/bijux-canon-runtime/src/bijux_canon_runtime/runtime) for execution engines and lifecycle logic
- [`src/bijux_canon_runtime/application`](https://github.com/bijux/bijux-canon/tree/main/packages/bijux-canon-runtime/src/bijux_canon_runtime/application) for orchestration and replay coordination
- [`src/bijux_canon_runtime/observability`](https://github.com/bijux/bijux-canon/tree/main/packages/bijux-canon-runtime/src/bijux_canon_runtime/observability) for trace capture, analysis, and storage support
- [`src/bijux_canon_runtime/interfaces`](https://github.com/bijux/bijux-canon/tree/main/packages/bijux-canon-runtime/src/bijux_canon_runtime/interfaces) and [`src/bijux_canon_runtime/api`](https://github.com/bijux/bijux-canon/tree/main/packages/bijux-canon-runtime/src/bijux_canon_runtime/api) for boundaries
- [`tests`](https://github.com/bijux/bijux-canon/tree/main/packages/bijux-canon-runtime/tests) and [`examples`](https://github.com/bijux/bijux-canon/tree/main/packages/bijux-canon-runtime/examples) for executable expectations and teaching material

## Read this next

- [Package guide](https://bijux.io/bijux-canon/06-bijux-canon-runtime/)
- [Ownership boundary](https://bijux.io/bijux-canon/06-bijux-canon-runtime/foundation/ownership-boundary/)
- [Architecture overview](https://bijux.io/bijux-canon/06-bijux-canon-runtime/architecture/)
- [Interface contracts](https://bijux.io/bijux-canon/06-bijux-canon-runtime/interfaces/)
- [Release and versioning](https://bijux.io/bijux-canon/06-bijux-canon-runtime/operations/release-and-versioning/)
- [Compatibility packages](https://bijux.io/bijux-canon/08-compat-packages/)
- [Changelog](https://github.com/bijux/bijux-canon/blob/main/packages/bijux-canon-runtime/CHANGELOG.md)

## Primary entrypoint

- console script: `bijux-canon-runtime`
- package history: [`CHANGELOG.md`](CHANGELOG.md)
