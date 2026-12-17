# Should the next run proceed?

Google separates [triggers](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#ml_pipeline_triggers) from [checks on data and models](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#data_and_model_validation). A trigger explains why a run started. It grants no permission to replace a working model.

## What changed?

| Signal at the shop | First decision |
| --- | --- |
| An analyst requests a comparison | Run on demand and record the selected data and settings. |
| Each month closes a return window | Schedule the fit if the labels arrive predictably. Check completeness when the job starts. |
| A partner sends outcomes irregularly | Use arrival of a complete batch as the trigger. A calendar date cannot establish readiness. |
| Errors on settled orders increase | Compare recent cases with the previous period and investigate which groups changed. |
| Product mix changes before labels arrive | Examine the input shift. A fresh fit may be useful once representative labels exist. |

A batch with no order amount violates the shop's input contract. Stop it before fitting and identify the producer. A batch with more expensive orders may be valid. Google treats significant distribution changes as a reason to retrain. A shift in the prices alone cannot establish that the chance of return at a given price changed.

One check can change the diagnosis. If the median jumped from 30 to 3,000, check whether a supplier switched from euros to cents before teaching the model about a supposed new customer population. A numeric type check would pass both values.

## Which model should serve?

For the shop, suppose the decision rule allows no region to lose accuracy. Evaluate both models on the same settled orders at the same decision threshold.

| Region | Orders | Current errors | Candidate errors |
| --- | ---: | ---: | ---: |
| North | 800 | 80 | 56 |
| South | 200 | 20 | 30 |
| Total | 1,000 | 100 | 86 |

The error rate falls from 10% to 8.6%. In the south it rises from 10% to 15%. The candidate fails the shop's rule. If only the total mattered it would pass this comparison. The rule and counts are illustrative. Google asks for checks across segments and leaves the acceptable tradeoff to the application.

A passing candidate still has to work with the target service. Test the request format, environment and capacity. A canary exposes a small share of traffic to catch problems before a broad rollout. A controlled comparison can instead ask whether changing the model changes business outcomes. Record the assigned version and wait for the return window to close before judging returns. [Delivery and monitoring](delivery.md)
