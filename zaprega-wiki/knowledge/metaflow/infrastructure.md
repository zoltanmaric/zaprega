# What needs to keep running when the laptop closes?

Start with the smallest setup that tests the real constraint. A quick experiment
in one notebook may need no framework. Metaflow becomes useful when the work
outgrows one machine, missing a result matters, or several people need to
reproduce it. The authors recommend testing realistic workloads early and
adding infrastructure as the value becomes clear.
[When to use Metaflow](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/introduction/what-is-metaflow.md#should-i-use-metaflow)

## Choose who coordinates the tasks

| Requirement | Start here | What changes |
| --- | --- | --- |
| Test the graph and inspect results alone | [Local install](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/getting-started/install.md) with `python -m pip install metaflow` on macOS or Linux | Local processes run tasks. Files hold artifacts and run metadata. |
| One step needs a larger machine | [AWS prototype](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/getting-started/infrastructure.md#low-maintenance-scalable-prototyping-powered-by-aws) with S3 and [selective Batch execution](scaling.md) | The local process still decides which task runs next. Keep it alive. |
| A team must find each other's runs | Add a [metadata service](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/internals/technical-overview.md#metadata-provider) and shared object storage | The service indexes executions. The datastore holds the bytes. A client needs the right provider, [namespace and storage access](results.md). |
| Scheduled work must finish unattended on AWS | [Step Functions and Batch](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/getting-started/infrastructure.md#low-maintenance-full-stack-powered-by-aws) | Deploy the graph to a durable orchestrator. Choose [how to start it](production.md) separately. |
| Existing cluster policies or native Metaflow event triggers matter | [Kubernetes with Argo Workflows](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/getting-started/infrastructure.md#customizable-full-stack-on-aws-powered-by-kubernetes) | Budget for cluster operations. Configure [Argo Events](events.md) for reactive flows. |

The infrastructure guide pairs EKS with S3, AKS with Azure Blob Storage,
and GKE with Google Cloud Storage. It also describes on-premises clusters
using an S3-compatible store. Its [component table](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/getting-started/infrastructure.md#supported-infrastructure-components)
is a starting point. Check the [orchestrator guide](production.md) for
additional integrations and graph restrictions.

## Exercise the integration before deploying

For a local graph, use `python flow.py show` to read the steps and
`python flow.py check` to validate the graph. The latter can pass without
Pylint. It cannot establish that the remote image has your dependencies or
that workers can read inputs. For a missing file, inspect the archive with
the same options as the launcher, for example
`python flow.py --package-suffixes=.py,.txt package list --archive`.
The [package command](https://github.com/Netflix/metaflow/blob/e00d81e3bbdab78da7b289f37f680d1ea8a960b8/metaflow/plugins/package_cli.py#L16-L55)
builds the archive without uploading it. Check the [environment](environments.md)
separately. A packaged file and a file supplied as a run parameter have
[different lifetimes](sources.md#local-execution-check).

For a test that needs the UI, shared metadata, Kubernetes or Argo, the authors
suggest the [dev stack](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/getting-started/devstack.md#how-to-set-up-the-dev-stack).
With Docker running, start `metaflow-dev up`. Leave that terminal open for
port forwarding. Use `metaflow-dev shell` in another terminal for the
configured session. Tilt links to the UIs. This also supports isolated CI
tests. The checked [Makefile](https://github.com/Netflix/metaflow/blob/e00d81e3bbdab78da7b289f37f680d1ea8a960b8/devtools/Makefile#L173-L217) uses Minikube.
It does not exercise AWS Batch or Step Functions.

## Find a small working example

Use `metaflow tutorials list`, `metaflow tutorials info 00-helloworld`
and `metaflow tutorials pull` to inspect examples from the installed version.
In the [local series](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/getting-started/tutorials/README.md), start with
Hello World to check installation. Compare Playlist's fixed branches with
Statistics' per-genre tasks. Run Statistics before Playlist Redux, which
reads its results. Playlist Plus isolates an extra library with Conda.

The [cloud series](https://github.com/Netflix/metaflow/blob/e00d81e3bbdab78da7b289f37f680d1ea8a960b8/metaflow/tutorials) moves one step and then all
steps to Kubernetes, inspects runs in a dashboard and deploys to Argo.
[Episode 6](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/getting-started/tutorials/season-2-scaling-out-and-up/episode06.md)
limits parallel workers while the developer controls the run.
[Episode 8](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/getting-started/tutorials/season-2-scaling-out-and-up/episode08.md)
uses `argo-workflows create` and a separate `trigger`. Choose a cluster
with those services available. An AWS account alone does not provide them.
