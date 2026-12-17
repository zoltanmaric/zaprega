# Can the same commit produce a different agent?

Yes. [Git version tracking](https://mlflow.org/docs/latest/genai/version-tracking/track-application-versions-with-mlflow/) creates or reuses a LoggedModel, captures local changes and links traces to that version. A prompt alias, model route or external tool can change independently. For a failed request, recover the resolved versions alongside the code, including [which model served the request](ml-serving.md).

- **Prompt.** A [prompt version](https://mlflow.org/docs/latest/genai/prompt-registry/create-and-edit-prompts/) fixes its template. [`prompts:/returns@production`](https://mlflow.org/docs/latest/genai/prompt-registry/manage-prompt-lifecycles-with-aliases/#aliases) can move. Record both the numbered version and the [model configuration](https://mlflow.org/docs/latest/genai/prompt-registry/#managing-model-configuration) actually used. The configuration can change in place. A registered [`response_format`](https://mlflow.org/docs/latest/genai/prompt-registry/structured-output/) documents a schema. Pass the schema to a compatible provider and validate the returned data in the application.
- **Tools.** An experimental [MCP Registry endpoint](https://mlflow.org/docs/latest/genai/mcp-registry/connect-to-servers/) can follow an alias or pin a server configuration. If access endpoints exist but none targets the selected version, tool refresh fails without trying the advertised remotes. MLflow's [own MCP server](https://mlflow.org/docs/latest/genai/mcp/) lets agents query MLflow data.
- **Skills.** The experimental [Skill Registry](https://mlflow.org/docs/latest/genai/skill-registry/) numbers bundles. [Pulling](https://mlflow.org/docs/latest/genai/skill-registry/pull-skills/) writes files to a new or empty directory. Moving the alias later leaves that local copy untouched.

## Why did two workers use different prompts after rollout?

By default, [prompt lookups](https://mlflow.org/docs/latest/genai/prompt-registry/#prompt-caching) cache aliases for 60 seconds and numbered versions indefinitely. Compare the worker’s resolved version and settings with a fresh [`load_prompt`](https://mlflow.org/docs/latest/api_reference/python_api/mlflow.genai.html#mlflow.genai.load_prompt) call using `cache_ttl_seconds=0`. A fresh lookup establishes the current registry state. Only the recorded request can tell you what ran earlier.

## What should be packaged?

For a framework-independent model with streaming events and intermediate tool outputs, MLflow recommends [ResponsesAgent](https://mlflow.org/docs/latest/genai/flavors/responses-agent-intro/) over older chat interfaces. Check the [framework flavor](https://mlflow.org/docs/latest/genai/flavors/) when preserving a native object. For example, [compiled LangGraph graphs](https://mlflow.org/docs/latest/genai/flavors/langchain/) require models from code. For a standalone HTTP application, [AgentServer](https://mlflow.org/docs/latest/genai/serving/agent-server/) exposes an invocation route. Check the [gateway route](ai-gateway.md) separately.

[Sources and limits](sources.md)
