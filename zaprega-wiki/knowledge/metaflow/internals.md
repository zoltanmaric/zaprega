# Where does Metaflow keep state?

A flow defines the work. The graph parser reads transitions in the source
before task execution. This lets a deployment translate the graph for a
scheduler. A runtime can still decide how many tasks a step needs from the
items in a foreach. For a rejected transition, check the [graph and lint
rules](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/internals/technical-overview.md#graph) and [target orchestrator](production.md)
before debugging the worker.

## Follow one result back to its producer

1. The [Client API](results.md) asks a metadata provider about a run, its
   steps and tasks. A missing run can mean the client is looking at a different
   local directory, service or namespace.
2. The task identifies the saved artifact. Fetching its value also needs
   access to the datastore. Metaflow uses content addresses to reuse identical
   data within a flow. Do not count on deduplication between flows.
   [Datastore](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/internals/technical-overview.md#datastore)
3. The [code package](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/internals/technical-overview.md#code-package)
   captures selected source files and distributes them to workers. The
   environment supplies dependencies. A file path saved as a string still
   refers to an external object. To reproduce a result, keep its version
   identifiable alongside the run and [execution environment](environments.md).
4. A successful step saves artifacts for later steps. Local variables
   disappear. Put boundaries where inspecting or reusing the result justifies
   the cost of saving it. For expensive work within one task, consider
   [checkpoints](reliability.md). [Step design](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/internals/technical-overview.md#step)

## Test an integration or propose a change

For a framework bug, reproduce the interaction through the interface that
failed. For example, a caught exception inside nested branches might reach
the join correctly but disappear when read back through the client.
The [core test harness](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/internals/testing-philosophy.md#specifications)
combines execution contexts, graph shapes, step templates and result checkers.
Assert values inside the step and inspect persisted results through the CLI
or client. Narrow the combination while debugging. Keep qualifiers broad
when testing general behavior. See the [core suite](https://github.com/Netflix/metaflow/tree/e00d81e3bbdab78da7b289f37f680d1ea8a960b8/test/core) for
current contexts and examples.

Check [release notes](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/internals/release-notes.md) for exceptions to the
[public API compatibility promise](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/api/README.md). Treat internal file
layouts and generated scheduler definitions as version-specific. The
[contribution guide](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/internals/contributing.md#contributing-code-and-issues)
asks contributors to check existing issues and agree on substantial work
before implementing it. The [resource directory](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/introduction/metaflow-resources.md)
points to operations material and community support.

The [2026 project ideas](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/internals/gsoc-2026.md) describe proposals,
including metadata pagination, bounded log queries, notebook authoring,
editor and UI features, Kubernetes tests, devcontainers and Nomad.
Verify availability separately. The [applicant guide](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/internals/gsoc-2026-contributor-guide.md)
has program-specific rules on starter issues, end-to-end reproduction,
mentor contact and disclosure of AI assistance.

## Can a configuration generate steps?

The [2.19.41 parser](https://github.com/Netflix/metaflow/blob/e00d81e3bbdab78da7b289f37f680d1ea8a960b8/metaflow/graph.py#L432-L476)
reads source and parses transitions for ordinary multi-step flows.
[Mutators](configuration.md#decide-how-to-share-behavior-across-flows)
can change the decorators on those steps. Use foreach for a runtime
number of items. A static dependency graph from another framework can
contain edges that do not fit structured splits and joins. The
[Kedro trial](sources.md#kedro-integration-trial) separates the order
in which tasks must run from the values they must exchange.
