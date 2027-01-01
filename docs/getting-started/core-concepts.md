# Core concepts

## Computation

A computation is an operation that accepts input data and applies a mathematical, statistical, symbolic, or numerical method.

## Structured result

NUMERSY's defining product direction is to expose a structured result rather than only a final answer. A result may contain several related fields, for example:

- The primary computed value.
- Supporting descriptive measures.
- Intermediate calculation details.
- Confidence intervals or test statistics, where relevant.
- Assumptions and diagnostic outcomes.
- Interpretation or explanatory text.
- Visualization-ready data.
- Metadata describing the method or inputs.

Not every result will contain every field. The result schema should be specific to the operation and documented explicitly.

## Categories and measures

The statistical taxonomy discussed for NUMERSY separates broad categories from individual measures. Categories considered include location, position, dispersion, shape, frequency, distribution, data quality, outliers, visualizations, and interpretation. Measures such as mean and confidence intervals belong within the relevant category.

## Validation

Inputs should be checked before computation. Documentation for each operation should state accepted types, dimensionality, missing-value behavior, minimum sample size, and other relevant constraints.

## Interpretation

Interpretation should explain what a result means without overstating what the data establish. Statistical significance, practical importance, assumptions, and limitations should be distinguished.
