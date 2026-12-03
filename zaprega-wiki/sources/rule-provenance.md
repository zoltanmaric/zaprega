# Tracing rules to evidence

Copper Sushi’s provenance record distinguishes observed incidents, repeated incidents and explicitly requested defaults. One deployment repair corrected a live configuration while leaving the template stale. The project documented the reconciliation procedure in the existing runbook. Repeated wiki writes into an occupied checkout led to a standing checkout rule, with a recorded limitation: an apparently clean checkout can acquire a concurrent writer after the status check. These examples show why a rule’s evidence, owner, and residual failure matter when another consumer adopts or deletes it. The record is a project account of the incidents. It contains no frequency estimate for other repositories. [Provenance record at the adoption revision](https://github.com/zoltanmaric/coppersushi/blob/85a673874511434b68876c15b65addeaa7e79a09/coppersushi-wiki/rule-provenance.md)

## Kedro-Viz dataset previews

The owner requested the [Verify public dataset previews rule](../../.apm/skills/kedro/SKILL.md#verify-public-dataset-previews) after reporting that 9 of 24 dataset previews were empty in a forecast review and that another review checked only an input. Copper Sushi's public PR records a subsequent check of 46 previews across six selectors. The PR does not record the earlier count. [Copper Sushi validation](https://github.com/zoltanmaric/coppersushi/pull/393)

## Remove dangling Docker images

The owner authorized [dangling Docker image cleanup](../../.apm/instructions/docker-cleanup.instructions.md#remove-dangling-docker-images) after a local Czarphage preview build ran out of Docker disk space. Removing dangling images reclaimed 9.8 GB and the build succeeded on retry. The amount reclaimed reflects that local Docker engine at the time of the incident.

## Kedro workflow ownership and registration

On 2026-12-03, the owner requested a shared default after reviewing Czarphage’s workflow layout. Keep the executable graph with the component that owns the workflow, and use the explicit registry to show which factory builds each public workflow. A public name used only by the registry can stay there. This is a placement and traceability rule. [Kedro skill](../../.apm/skills/kedro/SKILL.md) · [Pipeline guide](../knowledge/kedro/pipelines.md#organising-public-pipelines)
