# Article and review scope

Google Cloud Architecture Center, [MLOps: Continuous delivery and automation pipelines in machine learning](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning), updated 9 December 2026. Reviewed 17 December 2026. The link follows the publisher’s live edition.

| Article passage | Question in this reading |
| --- | --- |
| System context and Figure 1, [DevOps comparison](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#devops_versus_mlops), [data science steps](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#data_science_steps_for_ml) | [Why can predictions deteriorate while the service works?](levels.md) [How does EDA guide preparation and feature choices?](levels.md#start-with-one-experiment) |
| [Manual process](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#mlops_level_0_manual_process) and [pipeline automation](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#mlops_level_1_ml_pipeline_automation), Figures 2–3 | [What does a person still hand over?](levels.md#level-0) |
| [Additional components](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#additional_components) and triggers | [Which checks stop a run?](validation.md) Which [features and execution records](records.md) do readers need? |
| [Pipeline delivery](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#mlops_level_2_cicd_pipeline_automation), Figures 4–5, integration and delivery tests | [Which release changed?](delivery.md) |
| [Design considerations](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#design_considerations) | [Which services does Google suggest?](delivery.md#how-does-google-map-this-onto-its-platform) |

Coverage includes the article text, captions and surrounding explanations of the figures. The shop, identifiers, acceptance rule and numbers are worked examples for this reading. The platform mapping reports the article's recommendations. The initial article review excluded product manuals and further reading.

## Targeted product reference checks

The discovery audit checked three linked product references. These checks cover documented behavior. No cloud resources were provisioned.

- [Agent Platform Pipelines, Track the lineage of ML artifacts](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction#track_the_lineage_of_ml_artifacts) describes the lineage graph and the metadata store for each project and region.
- [Cloud Deploy, What goes into a custom target?](https://docs.cloud.google.com/deploy/docs/custom-targets#what_goes_into_a_custom_target) describes user-provided deployment tasks and supported promotion and approvals.
- [Feature Store, Serve historical feature values](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-historical-features) marks offline serving Preview and documents registered BigQuery data and distinct timestamps per entity.

[Back to the framework](index.md)
