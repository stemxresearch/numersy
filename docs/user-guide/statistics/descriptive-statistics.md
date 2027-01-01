# Descriptive statistics

Descriptive statistics summarize the main characteristics of a dataset. NUMERSY's statistical result design has been discussed as a comprehensive response rather than a single-value return.

## Measures and result areas

The statistical taxonomy developed in the project includes these broad areas:

| Category | Purpose | Examples to document |
|---|---|---|
| Location | Describe a typical or central value | Mean, median, mode |
| Position | Describe relative standing | Quartiles and percentiles |
| Dispersion | Describe variability | Range, variance, standard deviation, IQR |
| Shape | Describe distribution form | Skewness and kurtosis |
| Frequency | Describe occurrence counts | Frequency tables |
| Distribution | Describe distribution characteristics | Distribution summaries |
| Data quality | Identify data concerns | Missingness and validity summaries |
| Outliers | Identify unusual observations | Outlier flags and method |
| Visualizations | Supply plot-ready information | Histogram and box-plot data |
| Interpretation | Explain results | Plain-language interpretation |

This table is a documentation taxonomy, not a claim that every measure is already implemented.

## Mean

The arithmetic mean is:

\[
\qquad \bar{x} = \frac{1}{n}\sum_{i=1}^{n}x_i
\]

Document the exact behavior for empty input, non-numeric values, missing values, and non-finite values.

## Confidence interval for the mean

A confidence interval estimates a range of plausible population means under stated assumptions. The documentation for an implemented method should identify the interval formula, confidence level, standard error, degrees of freedom where applicable, and assumptions.

Assumptions discussed for a mean confidence interval include independent observations and random sampling from the population. The method and assumptions must be stated precisely for the implementation actually used.

## Median confidence interval

A median confidence interval is not generally calculated using the same formula as a mean confidence interval. Document the method, sample-size requirements, and any approximation or distributional assumptions used by the implementation.

## Mode

A mode result design discussed for NUMERSY uses a structured object with:

- `values`: the modal value or values.
- `count`: the occurrence count.
- `frequency`: the frequency.
- `is_unimodal`: whether one mode is reported.
- `is_bimodal`: whether two modes are reported.
- `is_multimodal`: whether more than two modes are reported.

An illustrative shape is:

```python
mode = {
    "values": [25],
    "number_of_modes": 2,
    "frequency": 2,
    "is_unimodal": True,
    "is_bimodal": False,
    "is_multimodal": False,
}
```

The exact tie-handling and distinction between `count` and `frequency` should be specified in the implementation and kept consistent.

## Visualization data

The project discussions included returning data useful for histograms and box plots. Document the exact schema, binning method, quartile convention, and outlier rule rather than assuming a plotting library's defaults.
