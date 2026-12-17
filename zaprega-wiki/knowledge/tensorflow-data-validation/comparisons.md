# Has the population changed?

A schema can allow both cash and card while their proportions change sharply. Choose the reference population before setting a threshold. The [two examples](https://www.tensorflow.org/tfx/data_validation/get_started#checking_data_skew_and_drift) configure a comparator on the feature and pass the corresponding statistics to `validate_statistics`.

| Question | `statistics` | Additional argument | Feature setting |
| --- | --- | --- | --- |
| Do service inputs resemble training data? | Training | `serving_statistics` with service inputs | `skew_comparator` |
| Has training data changed since yesterday? | Today's training batch | `previous_statistics` with yesterday's batch | `drift_comparator` |

The note after the drift example repeats the skew setting. Follow the day-to-day code and the [separate API arguments](https://github.com/tensorflow/data-validation/blob/v1.15.1/tensorflow_data_validation/api/validation_api.py#L235-L328). The [serving environment](schema.md) selects applicable schema rules. Selecting that environment alone supplies no second population.

## Same training data, different answers

Assume only two payment methods. Cash accounted for 29.5% yesterday, 30% in today's training batch and 34% in service. Card accounts for the rest. The categorical L-infinity distance is the largest absolute difference between corresponding category proportions.

- **Skew** is 0.04. Both categories move by four percentage points. The distance exceeds an `infinity_norm.threshold` of 0.01.
- **Drift** is 0.005. Neither category crosses that threshold.

The article's own skew report identifies cash with a maximum gap of 0.0435984. Its 0.01 cutoff illustrates configuration. Choose a tolerance for the feature and sample size in question. For numerical values such as trip distance, the article suggests Jensen–Shannon divergence, which also works for categorical distributions. Calibrate its threshold separately.

A skew alert here warrants checking whether the same regions and hours contributed to both samples. Compare [matching slices](statistics.md) before attributing the difference to a preprocessing defect. Measuring prediction quality still requires outcomes.
