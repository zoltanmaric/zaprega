# Microsoft Agent Package Manager

Microsoft documents project dependencies containing several kinds of agent content. Instructions under `.apm/instructions/` supply standing guidance. Skills provide task-triggered procedures. Packages may also contain hooks. The target determines how these reach the agent. [Package primitives](https://microsoft.github.io/apm/producer/write-primitives/)

A normal install of a matching locked Git dependency reuses its recorded commit. Frozen installation checks manifest and deployment consistency. Updating re-resolves the declared Git ref, so a branch dependency can move while a commit pin stays fixed. Compilation combines instructions for the selected targets and can write to a separate root, which allows a consumer to compare output before integrating it into a handwritten file. [Install](https://microsoft.github.io/apm/reference/cli/install/) · [Update](https://microsoft.github.io/apm/reference/cli/update/) · [Compile](https://microsoft.github.io/apm/reference/cli/compile/)

Patch export maps changes to verbatim deployments back to upstream files. Generated instructions can combine multiple inputs and fall outside that mapping. The export workflow is documented by Microsoft. The [Copper Sushi adoption](../sources/copper-sushi-adoption.md) exercised install, update and scratch compilation. [Patch export](https://microsoft.github.io/apm/reference/cli/export-patch/)

Package governance can restrict which dependencies are permitted. Agent settings can enforce separate platform constraints. Compliance with a prose workflow needs its own evidence from a check or replay. [APM governance](https://github.com/microsoft/apm#readme) · [Claude managed settings](https://code.claude.com/docs/en/settings)
