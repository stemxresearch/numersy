# NUMERSY

## Scientific computing, simplified.

NUMERSY is a Python library being developed to make mathematical and scientific computation easier to integrate into software applications.

The central design idea is to return useful, structured computation results—not merely an isolated number. Depending on the operation and its implementation, a result may include the computed value, supporting measures, intermediate calculations, statistical diagnostics, assumptions, interpretation, or data suitable for visualization.

<div class="grid cards" markdown>

-   :material-rocket-launch: **Get started**

    Install the package and learn the basic workflow.

    [Getting started](getting-started/index.md)

-   :material-chart-box: **Statistical computing**

    Explore descriptive statistics and structured statistical results.

    [Statistics guide](user-guide/statistics/descriptive-statistics.md)

-   :material-api: **API reference**

    Understand the package's documented interfaces and result models.

    [API reference](api-reference/index.md)

-   :material-code-braces: **Examples**

    Follow practical Python examples.

    [Examples](examples/index.md)

</div>

## Product direction

NUMERSY is intended to support developers building applications that need mathematical and scientific computation. The broader product direction includes mathematics, statistics, symbolic methods, numerical methods, and scientific disciplines.

The exact availability of each discipline depends on the released implementation. This documentation marks forward-looking areas as planned rather than presenting them as already available.

## A structured-result approach

A typical NUMERSY operation is intended to make it possible for an application to work with more than a final scalar value. For example, a descriptive-statistics result may be designed to expose measures such as mean, median, mode, quartiles, and dispersion, alongside relevant metadata and diagnostics.

See [Core concepts](getting-started/core-concepts.md) for the terminology used throughout this documentation.
