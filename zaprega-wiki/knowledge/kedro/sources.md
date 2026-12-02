# Kedro 1.8.0 source inventory

The versioned site lists **160 distinct pages**. Its home navigation reaches 151. The sitemap adds seven execution diagrams, the Marimo guide and the documentation build guide. Although the sitemap emits canonical URLs under `/stable/`, each page below was retrieved under `/en/1.8.0/` and checked for the Read the Docs version marker. The tagged source supplies the authored examples and diagrams. The generated API pages expand the Python docstrings. [Versioned sitemap](https://docs.kedro.org/en/1.8.0/sitemap.xml) · [Tagged documentation source](https://github.com/kedro-org/kedro/tree/1.8.0/docs)

The inventory covers 93 authored pages outside deployment, 18 deployment pages and 49 generated API pages. A row identifies what to look for on its page. For an answer spanning chapters, start with [following a result](index.md). The additional Kedro-Viz sources cited there cover previews and Workflow at tag `v12.6.0`. External course videos, linked projects’ full manuals and production cloud trials are outside this inventory. Local 1.8.0 checks cover the [batch example and missing-output rerun](pipelines.md), [empty catalog lookup](catalog.md) and [worker hooks](api.md). Upstream examples were read as documentation. Embedded framework source was inspected selectively to resolve discrepancies.

## Getting started

| Source | What it covers |
| --- | --- |
| [Documentation home](https://docs.kedro.org/en/1.8.0/) | Start with the guide, interactive builder, course or API according to the reader’s task. |
| [Set up Kedro](https://docs.kedro.org/en/1.8.0/getting-started/install/) | Create an isolated project environment and use kedro info to verify which installation supplies the CLI. |
| [Kedro concepts](https://docs.kedro.org/en/1.8.0/getting-started/kedro_concepts/) | The node, pipeline and catalog examples connect function arguments with named stored values. |
| [Kedro cheatsheet](https://docs.kedro.org/en/1.8.0/getting-started/cheatsheet/) | The two-page illustration connects project layout with commands for selecting, inspecting and packaging pipelines. |
| [Learn Kedro with hands-on video](https://docs.kedro.org/en/1.8.0/getting-started/course/) | The video course index follows the Spaceflights exercise from installation to catalog and pipeline construction. |
| [Frequently asked questions](https://docs.kedro.org/en/1.8.0/getting-started/faq/) | Routes common installation, notebook, configuration, graph and catalog questions to the relevant guides. |
| [Kedro Pipeline Builder](https://docs.kedro.org/en/1.8.0/getting-started/pipeline_builder/) | The browser canvas validates a sketch and exports a project scaffold for local implementation. |
| [Kedro's command line interface](https://docs.kedro.org/en/1.8.0/getting-started/commands_reference/) | Distinguishes global from project commands and documents run filters and catalog inspection options. |
| [Kedro architecture overview](https://docs.kedro.org/en/1.8.0/getting-started/architecture_overview/) | The framework supplies startup and lifecycle management around components also usable as libraries. |
| [Kedro glossary](https://docs.kedro.org/en/1.8.0/getting-started/glossary/) | Distinguishes execution dependencies, tags and modular pipelines from dataset layers used for visual grouping. |

## Project creation

| Source | What it covers |
| --- | --- |
| [Create a new Kedro project](https://docs.kedro.org/en/1.8.0/create/new_project/) | Explains how project name, selected tools and example code determine what new generates. |
| [Create a minimal Kedro project](https://docs.kedro.org/en/1.8.0/create/minimal_kedro_project/) | Builds a minimal registered pipeline without adopting every starter directory. |
| [Customise a new project](https://docs.kedro.org/en/1.8.0/create/customise_project/) | Supplies project creation answers in YAML and shows where explicit CLI options take precedence. |
| [Tools to customise a new Kedro project](https://docs.kedro.org/en/1.8.0/create/new_project_tools/) | Describes the actual files and dependencies added by each optional scaffold tool. |
| [Kedro starters](https://docs.kedro.org/en/1.8.0/create/starters/) | Selects an official or custom template and pins its revision with --checkout. |

## Spaceflights tutorial

| Source | What it covers |
| --- | --- |
| [Next steps: spaceflights tutorial](https://docs.kedro.org/en/1.8.0/tutorials/spaceflights_tutorial/) | Sets out the end-to-end price prediction exercise and where to enter it. |
| [Set up the spaceflights project](https://docs.kedro.org/en/1.8.0/tutorials/tutorial_template/) | Creates the tutorial project from the starter and locates shared versus local configuration. |
| [Set up the data](https://docs.kedro.org/en/1.8.0/tutorials/set_up_data/) | Registers company, shuttle and review data and checks that the catalog can actually read the files. |
| [Create a data processing pipeline](https://docs.kedro.org/en/1.8.0/tutorials/create_a_pipeline/) | Two preprocessing functions supply a join that produces a named model input table. |
| [Create a data science pipeline](https://docs.kedro.org/en/1.8.0/tutorials/add_another_pipeline/) | Separates splitting, training and evaluation and shows how to reuse the calculation with another parameter set. |
| [Project settings](https://docs.kedro.org/en/1.8.0/tutorials/settings/) | Distinguishes package settings from the project metadata used during bootstrap. |
| [Test a Kedro project](https://docs.kedro.org/en/1.8.0/tutorials/test_a_project/) | Uses fixtures for node tests and a session to exercise a pipeline under test configuration. |
| [Spaceflights tutorial frequently asked questions](https://docs.kedro.org/en/1.8.0/tutorials/spaceflights_tutorial_faqs/) | Diagnoses missing files, unregistered names and unavailable adapter dependencies separately. |
| [Use a Jupyter notebook for Kedro project experiments](https://docs.kedro.org/en/1.8.0/tutorials/notebooks_tutorial/) | Explores a running project and reconstructs a selected node from inputs available in the catalog. |

## Configuration

| Source | What it covers |
| --- | --- |
| [Configuration](https://docs.kedro.org/en/1.8.0/configure/configuration_basics/) | Configuration families are gathered recursively and merged across the base and selected environments. |
| [Parameters and credentials](https://docs.kedro.org/en/1.8.0/configure/parameters_and_credentials/) | Separates values supplied to node functions from secrets needed to open storage. |
| [Templating with OmegaConfigLoader](https://docs.kedro.org/en/1.8.0/configure/templating/) | Compares interpolation within one configuration family, globals, runtime values and custom resolvers. |
| [How to configure your project](https://docs.kedro.org/en/1.8.0/configure/how_to_configure_project/) | Changes the source or environment and chooses soft or destructive merging per family. |
| [How to work with parameters and credentials](https://docs.kedro.org/en/1.8.0/configure/how_to_use_parameters_and_credentials/) | Resolves runtime overrides and explains dataclass and Pydantic construction for typed parameters. |
| [How to work with templating](https://docs.kedro.org/en/1.8.0/configure/how_to_use_templating/) | Shows required runtime values, fallbacks and resolver restrictions in credentials and serving. |
| [Migration guide for config loaders](https://docs.kedro.org/en/1.8.0/configure/config_loader_migration/) | Translates older config-loader patterns, globals and template syntax to OmegaConfigLoader. |

## Building pipelines

| Source | What it covers |
| --- | --- |
| [Nodes](https://docs.kedro.org/en/1.8.0/build/nodes/) | Maps function arguments and returned keys to datasets, and covers streaming generators and experimental previews. |
| [Pipeline objects](https://docs.kedro.org/en/1.8.0/build/pipeline_introduction/) | Resolves independent and dependent calculations from the dataset graph and composes pipelines. |
| [Run a pipeline](https://docs.kedro.org/en/1.8.0/build/run_a_pipeline/) | Compares process, thread and sequential execution, async I/O and how to retrieve the returned values. |
| [Modular pipelines](https://docs.kedro.org/en/1.8.0/build/modular_pipelines/) | Recommends one folder per pipeline and shows the scaffold for the factory, node functions, tests and parameters. |
| [Reuse pipelines and group nodes with namespaces](https://docs.kedro.org/en/1.8.0/build/namespaces/) | Exposes or remaps shared inputs while isolating repeated subgraphs and nested groups. |
| [The pipeline registry](https://docs.kedro.org/en/1.8.0/build/pipeline_registry/) | Defines the registry mapping, shows how discovery calls a package's factory, and explains how selective discovery changes imports. |
| [Slice a pipeline](https://docs.kedro.org/en/1.8.0/build/slice_a_pipeline/) | Demonstrates how several starting inputs can still induce recomputation of a supplied input. |
| [LLM context nodes](https://docs.kedro.org/en/1.8.0/build/llm_context_node/) | Loads prompts, tools and a model into a context object consumed by a separate execution node. |

## Data Catalog

| Source | What it covers |
| --- | --- |
| [Data Catalog](https://docs.kedro.org/en/1.8.0/catalog-data/introduction/) | Routes catalog questions to concepts, YAML recipes and Python operations. |
| [Introduction to the Data Catalog](https://docs.kedro.org/en/1.8.0/catalog-data/data_catalog/) | Binds names to adapter classes, paths, load/save arguments, credentials and supported versioning. |
| [Kedro dataset factories](https://docs.kedro.org/en/1.8.0/catalog-data/kedro_dataset_factories/) | Gives the ordering of user patterns, a single catch-all and the runtime fallback. |
| [Partitioned and incremental datasets](https://docs.kedro.org/en/1.8.0/catalog-data/partitioned_and_incremental_datasets/) | Distinguishes lazy partition readers from eager incremental reads and explicit checkpoint advancement. |
| [Lazy loading](https://docs.kedro.org/en/1.8.0/catalog-data/lazy_loading/) | Configured dataset objects are instantiated on access, which defers some configuration errors. |
| [How to configure the Data Catalog](https://docs.kedro.org/en/1.8.0/catalog-data/how_to_configure_the_data_catalog/) | Pins load versions and lists stored versions for supported adapters. |
| [How to use dataset factories](https://docs.kedro.org/en/1.8.0/catalog-data/how_to_use_dataset_factories/) | Uses catalog commands to explain which pattern actually supplied each entry. |
| [How to use partitioned and incremental datasets](https://docs.kedro.org/en/1.8.0/catalog-data/how_to_use_partitioned_and_incremental_datasets/) | Demonstrates lazy writes, checkpoint overrides and confirmation after downstream validation. |
| [How to access the Data Catalog in code](https://docs.kedro.org/en/1.8.0/catalog-data/how_to_access_the_data_catalog_in_code/) | Shows materialisation, loading, saving, filtering, version selection and serialization of configuration. |
| [Dataset validation](https://docs.kedro.org/en/1.8.0/catalog-data/dataset_validation/) | Describes validation on load or save, retained failure detail and explicit checks for CI. |
| [Data Catalog YAML examples](https://docs.kedro.org/en/1.8.0/catalog-data/data_catalog_yaml_examples/) | Covers storage recipes, write-through caching and shared paths for transcoding readers. |

## Development

| Source | What it covers |
| --- | --- |
| [Dependencies](https://docs.kedro.org/en/1.8.0/develop/dependencies/) | Separates core, dataset-specific extras and project dependencies and explains lock generation. |
| [Logging](https://docs.kedro.org/en/1.8.0/develop/logging/) | Selects a Python logging configuration and controls which modules can supply logging objects. |
| [Automated testing](https://docs.kedro.org/en/1.8.0/develop/automated_testing/) | Sets up pytest, fixtures, integration tests and coverage for project code. |
| [Code formatting and linting](https://docs.kedro.org/en/1.8.0/develop/linting/) | Configures Ruff for checks and formatting and automates them with pre-commit. |
| [Debugging](https://docs.kedro.org/en/1.8.0/develop/debugging/) | Directs readers to notebook, IDE or hook-based debugging according to where the failure occurs. |
| [Vibe coding with Kedro-MCP](https://docs.kedro.org/en/1.8.0/develop/vibe_coding_with_mcp/) | Describes guided notebook conversion and migration through an editor’s MCP client. |
| [Vibe coding with skills](https://docs.kedro.org/en/1.8.0/develop/vibe_coding_with_skills/) | Distributes static editing guidance and manages updates when a local skill file has changed. |

## Project inspection

| Source | What it covers |
| --- | --- |
| [Inspect a Kedro project](https://docs.kedro.org/en/1.8.0/inspect/inspect-project/) | Extracts graph structure, optional source locations, catalog details and parameter keys without running the pipeline. |

## Extensions and sessions

| Source | What it covers |
| --- | --- |
| [Common use cases](https://docs.kedro.org/en/1.8.0/extend/common_use_cases/) | Chooses between lifecycle hooks, a new adapter, a CLI extension and a starter. |
| [Advanced: Tutorial to create a custom dataset](https://docs.kedro.org/en/1.8.0/extend/how_to_create_a_custom_dataset/) | Builds an image adapter and extends it for remote filesystems, partitions and versioned paths. |
| [Introduction to Hooks](https://docs.kedro.org/en/1.8.0/extend/hooks/introduction/) | Describes lifecycle event signatures, project registration, plugin discovery and ordering controls. |
| [Common use cases](https://docs.kedro.org/en/1.8.0/extend/hooks/common_use_cases/) | Demonstrates attaching a debugger, reading catalog metadata and obtaining credentials through hooks. |
| [Hooks examples](https://docs.kedro.org/en/1.8.0/extend/hooks/examples/) | Illustrates timing, validation, memory measurement and replacing loaded inputs before a node runs. |
| [Lifecycle management with KedroSession and KedroServiceSession](https://docs.kedro.org/en/1.8.0/extend/session/) | Compares single-run and reusable service sessions, project bootstrap and installed-package setup. |
| [Serving Kedro pipelines over HTTP](https://docs.kedro.org/en/1.8.0/extend/serving/) | Documents health, snapshot and run endpoints including failures, config caching and injection rules. |
| [Kedro plugins](https://docs.kedro.org/en/1.8.0/extend/plugins/) | Adds reusable CLI commands and hooks through package entry points, with lazy loading for heavy commands. |
| [Create a Kedro starter](https://docs.kedro.org/en/1.8.0/extend/create_a_starter/) | Defines template variables and extends the starter aliases available to the project generator. |

## Deployment

| Source | What it covers |
| --- | --- |
| [Deployment](https://docs.kedro.org/en/1.8.0/deploy/) | Index distinguishes single-machine and distributed routes and marks Argo and Batch legacy. |
| [Distributed deployment](https://docs.kedro.org/en/1.8.0/deploy/distributed/) | Separate tasks need shared catalog storage and explicit graph scheduling. |
| [Nodes grouping in Kedro: pipelines, tags, and namespaces](https://docs.kedro.org/en/1.8.0/deploy/nodes_grouping/) | Validate boundaries and cycles in the target environment before deployment. |
| [Package an entire Kedro project](https://docs.kedro.org/en/1.8.0/deploy/package_a_project/) | Produces a wheel and separate configuration archive. Check the [actual exclusion pattern](deployment.md) before sharing local configuration. |
| [Single-machine deployment](https://docs.kedro.org/en/1.8.0/deploy/single_machine/) | Container, package and checkout are alternative execution routes. |
| [Apache Airflow](https://docs.kedro.org/en/1.8.0/deploy/supported-platforms/airflow/) | The plugin generates an Airflow DAG grouped by memory connections or namespace. Astro uses a shared disk, MWAA needs remote storage, and the Kubernetes examples run selected nodes in separate pods. |
| [Amazon EMR Serverless](https://docs.kedro.org/en/1.8.0/deploy/supported-platforms/amazon_emr_serverless/) | EMR ignores the image’s `CMD` and `ENTRYPOINT`. The Spark recipe aligns image and EMR versions, supplies an S3 entry point and configuration, and checks job status and stored outputs. Separate jobs need scheduling. |
| [Amazon SageMaker integration](https://docs.kedro.org/en/1.8.0/deploy/supported-platforms/amazon_sagemaker/) | External kedro-sagemaker plugin supplies integration. |
| [Argo Workflows (outdated documentation that needs review)](https://docs.kedro.org/en/1.8.0/deploy/supported-platforms/argo/) | Outdated recipe creates one container per node with external storage. |
| [AWS Batch](https://docs.kedro.org/en/1.8.0/deploy/supported-platforms/aws_batch/) | The driver submits namespace groups with dependencies and stays online until they finish. The deployment index marks the recipe as legacy. |
| [AWS Step Functions](https://docs.kedro.org/en/1.8.0/deploy/supported-platforms/aws_step_functions/) | CDK maps namespace groups to Lambda tasks that exchange files through S3. Each group must fit Lambda limits, and each level waits for the entire preceding level. |
| [Azure ML pipelines](https://docs.kedro.org/en/1.8.0/deploy/supported-platforms/azure/) | External kedro-azureml plugin supports image and code-upload workflows. |
| [Dagster](https://docs.kedro.org/en/1.8.0/deploy/supported-platforms/dagster/) | Community plugin translates a project into Dagster. |
| [Dask](https://docs.kedro.org/en/1.8.0/deploy/supported-platforms/dask/) | The custom runner uses scheduler-backed datasets and worker hook managers. The scheduler-side `_load` fallback omits a return, and the resume example calls catalog methods absent from the 1.8.0 [catalog API](https://docs.kedro.org/en/1.8.0/api/io/kedro.io.DataCatalog/). |
| [Deploying Kedro on Databricks](https://docs.kedro.org/en/1.8.0/deploy/supported-platforms/databricks/) | Covers Git folders, Databricks Connect with remote Spark and shared data paths, and the community plugin that builds Asset Bundles and Jobs. |
| [Kubeflow Pipelines](https://docs.kedro.org/en/1.8.0/deploy/supported-platforms/kubeflow/) | External kedro-kubeflow plugin runs pipelines on Kubeflow. |
| [Prefect](https://docs.kedro.org/en/1.8.0/deploy/supported-platforms/prefect/) | Flow recipe was tested on Kedro 0.18.10 and Prefect 2.10.17. |
| [VertexAI](https://docs.kedro.org/en/1.8.0/deploy/supported-platforms/vertexai/) | External kedro-vertexai plugin supplies the Vertex AI route. |

## Python API

| Source | What it covers |
| --- | --- |
| [Overview](https://docs.kedro.org/en/1.8.0/api/) | Index of framework modules and warning types. |
| [kedro.config.AbstractConfigLoader](https://docs.kedro.org/en/1.8.0/api/config/kedro.config.AbstractConfigLoader/) | Config loader subclasses implement abstract methods. |
| [kedro.config.MissingConfigException](https://docs.kedro.org/en/1.8.0/api/config/kedro.config.MissingConfigException/) | No matching config files raises this exception. |
| [kedro.config.OmegaConfigLoader](https://docs.kedro.org/en/1.8.0/api/config/kedro.config.OmegaConfigLoader/) | Loads and merges base and environment YAML or JSON. |
| [kedro.config](https://docs.kedro.org/en/1.8.0/api/config/kedro.config/) | Lists configuration loader interfaces. |
| [kedro.framework.cli](https://docs.kedro.org/en/1.8.0/api/framework/kedro.framework.cli/) | Catalog commands can list and resolve factory patterns. |
| [kedro.framework.context](https://docs.kedro.org/en/1.8.0/api/framework/kedro.framework.context/) | Context exposes catalog and scoped parameter validation. |
| [kedro.framework.hooks](https://docs.kedro.org/en/1.8.0/api/framework/kedro.framework.hooks/) | Lifecycle hooks cover catalog, datasets, nodes and pipelines. |
| [kedro.framework](https://docs.kedro.org/en/1.8.0/api/framework/kedro.framework/) | Lists CLI, context, hooks, project, session and startup. |
| [kedro.framework.project](https://docs.kedro.org/en/1.8.0/api/framework/kedro.framework.project/) | Configures project and discovers modular pipelines. |
| [kedro.framework.session](https://docs.kedro.org/en/1.8.0/api/framework/kedro.framework.session/) | Session manages run lifecycle and offers service session. |
| [kedro.framework.startup](https://docs.kedro.org/en/1.8.0/api/framework/kedro.framework.startup/) | Bootstrap returns project metadata from pyproject.toml. |
| [kedro.inspection](https://docs.kedro.org/en/1.8.0/api/inspection/kedro.inspection/) | Inspects a project definition and checks proposed deployment boundaries. |
| [kedro.inspection.models](https://docs.kedro.org/en/1.8.0/api/inspection/kedro.inspection.models/) | Node source locations are optional project-relative ranges. |
| [kedro.io.AbstractDataset](https://docs.kedro.org/en/1.8.0/api/io/kedro.io.AbstractDataset/) | Dataset load and save failures carry DatasetError. |
| [kedro.io.AbstractVersionedDataset](https://docs.kedro.org/en/1.8.0/api/io/kedro.io.AbstractVersionedDataset/) | Version listing is newest first and can fail for missing or inaccessible versions. |
| [kedro.io.CachedDataset](https://docs.kedro.org/en/1.8.0/api/io/kedro.io.CachedDataset/) | Wraps a dataset with an in-memory cache. |
| [kedro.io.CatalogConfigResolver](https://docs.kedro.org/en/1.8.0/api/io/kedro.io.CatalogConfigResolver/) | Factory patterns sort by specificity, placeholder count and name. |
| [kedro.io.CatalogProtocol](https://docs.kedro.org/en/1.8.0/api/io/kedro.io.CatalogProtocol/) | Protocol defines catalog load, save, confirm and other operations. |
| [kedro.io.DataCatalog](https://docs.kedro.org/en/1.8.0/api/io/kedro.io.DataCatalog/) | Catalog supports lazy datasets, factories and validation. |
| [kedro.io.DatasetAlreadyExistsError](https://docs.kedro.org/en/1.8.0/api/io/kedro.io.DatasetAlreadyExistsError/) | Adding an existing dataset raises this DatasetError subclass. |
| [kedro.io.DatasetError](https://docs.kedro.org/en/1.8.0/api/io/kedro.io.DatasetError/) | Base input/output exception should carry instructive context. |
| [kedro.io.DatasetNotFoundError](https://docs.kedro.org/en/1.8.0/api/io/kedro.io.DatasetNotFoundError/) | Using an unknown dataset raises this DatasetError subclass. |
| [kedro.io.MemoryDataset](https://docs.kedro.org/en/1.8.0/api/io/kedro.io.MemoryDataset/) | In-memory data is ephemeral. |
| [kedro.io.SharedMemoryCatalogProtocol](https://docs.kedro.org/en/1.8.0/api/io/kedro.io.SharedMemoryCatalogProtocol/) | Extends catalog protocol with manager setup and validation. |
| [kedro.io.SharedMemoryDataCatalog](https://docs.kedro.org/en/1.8.0/api/io/kedro.io.SharedMemoryDataCatalog/) | Validates process serialization and shared memory compatibility. |
| [kedro.io.Version](https://docs.kedro.org/en/1.8.0/api/io/kedro.io.Version/) | Load and save versions are separate named tuple fields. |
| [kedro.io](https://docs.kedro.org/en/1.8.0/api/io/kedro.io/) | Lists datasets, catalog protocols and errors. |
| [kedro.ipython](https://docs.kedro.org/en/1.8.0/api/ipython/kedro.ipython/) | Extension injects Kedro variables into IPython scope. |
| [kedro.ipython.load_ipython_extension](https://docs.kedro.org/en/1.8.0/api/ipython/kedro.ipython.load_ipython_extension/) | Entry point for loading the IPython extension. |
| [kedro.ipython.magic_load_node](https://docs.kedro.org/en/1.8.0/api/ipython/kedro.ipython.magic_load_node/) | Line magic loads node code in supported notebook environments. |
| [kedro.ipython.magic_reload_kedro](https://docs.kedro.org/en/1.8.0/api/ipython/kedro.ipython.magic_reload_kedro/) | Line magic reloads Kedro project variables. |
| [kedro.ipython.reload_kedro](https://docs.kedro.org/en/1.8.0/api/ipython/kedro.ipython.reload_kedro/) | Underlying reload function is intended for the magic, not direct import. |
| [kedro.KedroDeprecationWarning](https://docs.kedro.org/en/1.8.0/api/kedro.KedroDeprecationWarning/) | Custom warning for deprecated Kedro features. |
| [kedro.KedroPythonVersionWarning](https://docs.kedro.org/en/1.8.0/api/kedro.KedroPythonVersionWarning/) | Custom warning for Python incompatibilities. |
| [kedro.load_ipython_extension](https://docs.kedro.org/en/1.8.0/api/kedro.load_ipython_extension/) | Top-level IPython extension entry is listed without prose. |
| [kedro.logging](https://docs.kedro.org/en/1.8.0/api/kedro.logging/) | RichHandler formats logs and warnings. |
| [kedro.utils](https://docs.kedro.org/en/1.8.0/api/kedro.utils/) | Utilities include project discovery, object loading and experimental warnings. |
| [kedro.pipeline.Pipeline](https://docs.kedro.org/en/1.8.0/api/pipeline/kedro.pipeline.Pipeline/) | Graph supports topological inspection, slicing and modular composition. |
| [kedro.pipeline](https://docs.kedro.org/en/1.8.0/api/pipeline/kedro.pipeline/) | Lists Node, Pipeline and LLM context module. |
| [kedro.pipeline.llm_context](https://docs.kedro.org/en/1.8.0/api/pipeline/kedro.pipeline.llm_context/) | Builds an LLM context from datasets and constructed tools. |
| [kedro.pipeline.node](https://docs.kedro.org/en/1.8.0/api/pipeline/kedro.pipeline.node/) | Node wraps callable inputs and outputs, and may expose a preview. |
| [kedro.runner.AbstractRunner](https://docs.kedro.org/en/1.8.0/api/runner/kedro.runner.AbstractRunner/) | Runner base defines common execution and resume support. |
| [kedro.runner.ParallelRunner](https://docs.kedro.org/en/1.8.0/api/runner/kedro.runner.ParallelRunner/) | Reference says process runner skips hooks, but 1.8.0 worker source registers and invokes them. |
| [kedro.runner.SequentialRunner](https://docs.kedro.org/en/1.8.0/api/runner/kedro.runner.SequentialRunner/) | Runs nodes in topological order sequentially. |
| [kedro.runner.ThreadRunner](https://docs.kedro.org/en/1.8.0/api/runner/kedro.runner.ThreadRunner/) | Thread runner does not support asynchronous threaded I/O. |
| [kedro.runner](https://docs.kedro.org/en/1.8.0/api/runner/kedro.runner/) | Lists sequential, thread and process runners. |
| [kedro.server](https://docs.kedro.org/en/1.8.0/api/server/kedro.server/) | Optional FastAPI server has programmatic configuration precedence. |
| [kedro.server.models](https://docs.kedro.org/en/1.8.0/api/server/kedro.server.models/) | Run request excludes server-level environment and config source. |

## Integrations and notebooks

| Source | What it covers |
| --- | --- |
| [Kedro for notebook users](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/notebooks_and_ipython/) | Routes readers adding Kedro to a notebook or opening an existing Kedro project interactively. |
| [Use a Jupyter notebook for Kedro project experiments](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/notebooks_and_ipython/kedro_and_notebooks/) | Uses a project kernel, reload and node magics, persisted inputs and an interactive debugger. |
| [Add Kedro features to a notebook](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/notebooks_and_ipython/notebook-example/add_kedro_to_a_notebook/) | Extracts data access and hard-coded settings from an existing notebook before dividing its calculation into functions. |
| [PySpark integration](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/pyspark_integration/) | Keeps lazy Spark DataFrames in memory between transformations and shares the Spark context through threads. |
| [How to add MLflow to your Kedro workflow](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/mlflow/) | Distinguishes run logging, artifacts saved as node outputs and models loaded by run ID. |
| [Data and pipeline versioning with Kedro and DVC](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/dvc/) | Compares tracking individual files with declaring code, data and parameter dependencies in DVC stages. |
| [Data versioning with Delta Lake](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/deltalake_versioning/) | Selects a transaction version and explains why in-node Delta updates bypass dataset-save hooks. |
| [Data versioning with Iceberg](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/iceberg_versioning/) | Wraps PyIceberg in a custom adapter and reads a table at a chosen snapshot ID. |
| [How to validate data in your Kedro workflow using Great Expectations](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/great_expectations/) | Reuses expectation suites from lifecycle hooks or explicit validation nodes in the graph. |
| [How to validate data using Pandera in your Kedro workflow](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/pandera/) | Compares catalog, hook, function and explicit-node validation of dataframe contracts. |
| [How to use Kedro from Marimo and non-Jupyter environments](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/marimo/) | Loads project configuration and a session from plain Python without IPython magics. |

## Editors

| Source | What it covers |
| --- | --- |
| [Set up Visual Studio Code and Cursor](https://docs.kedro.org/en/1.8.0/ide/set_up_vscode/) | Locates the project in multi-root workspaces and uses the language server to check catalog configuration. |
| [Set up PyCharm](https://docs.kedro.org/en/1.8.0/ide/set_up_pycharm/) | Sets up CLI run configurations, local or remote interpreters and catalog schema mapping. |

## Project policies and migration

| Source | What it covers |
| --- | --- |
| [Kedro security model](https://docs.kedro.org/en/1.8.0/about/security_model/) | Defines trust in project code and installed extensions and assigns infrastructure controls to the deployer. |
| [Kedro's Technical Steering Committee](https://docs.kedro.org/en/1.8.0/about/technical_steering_committee/) | Defines maintainer, committer and advisor roles and how project and dataset decisions are voted on. |
| [Experimental APIs in Kedro](https://docs.kedro.org/en/1.8.0/about/experimental/) | Experimental functions and classes emit a warning on first use and can change between minor versions. |
| [Migration guide](https://docs.kedro.org/en/1.8.0/about/migration/) | Maps old catalog, runner, hook and configuration conventions to the 1.x interfaces. |
| [Anonymous telemetry](https://docs.kedro.org/en/1.8.0/about/telemetry/) | Identifies collected events and documents environment-wide and per-project consent controls. |

## Execution diagrams

| Source | What it covers |
| --- | --- |
| [Installed kedro project](https://docs.kedro.org/en/1.8.0/diagrams/installed-kedro-project/) | A third-party script locates configuration and creates a session for an installed project. |
| [Kedro ipython](https://docs.kedro.org/en/1.8.0/diagrams/kedro-ipython/) | The extension bootstraps the project and exposes a session, context, catalog and pipelines. |
| [Kedro no project](https://docs.kedro.org/en/1.8.0/diagrams/kedro-no-project/) | The CLI collects global commands and plugins before checking for project metadata. |
| [Kedro plugin](https://docs.kedro.org/en/1.8.0/diagrams/kedro-plugin/) | A project command can read project metadata and create a session when it needs runtime settings. |
| [Kedro run](https://docs.kedro.org/en/1.8.0/diagrams/kedro-run/) | Shows session creation, filtering, catalog construction and hooks around the runner. |
| [Kedro with project](https://docs.kedro.org/en/1.8.0/diagrams/kedro-with-project/) | Project discovery adds package-specific commands to the global command collection. |
| [Python m project](https://docs.kedro.org/en/1.8.0/diagrams/python-m-project/) | Module execution finds the project run command and starts the default session path. |

## Documentation build

| Source | What it covers |
| --- | --- |
| [Readme](https://docs.kedro.org/en/1.8.0/readme/) | Describes building the documentation locally with Zensical. |
