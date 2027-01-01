# Statistics registry

The statistical registry is intended to provide a central catalogue of supported statistical categories and measures.

Names discussed during development include:

- `STATISTICS_REGISTRY`
- `STATISTICS_CATEGORY_NAMES`
- `STATISTICS_MEASURE_NAMES`

The registry design was associated with a module path discussed as `numersy.statistics._registry`. The package namespace recommendation was later revised toward `stats`; confirm the actual source path before publishing a direct import example.

## Registry consistency

Tests should verify that:

- Every registered measure belongs to a known category.
- Category names and measure names are derived consistently.
- There are no unintended duplicate names.
- Public lookup behavior is deterministic.
- Registry entries correspond to implemented operations.

A registry should not advertise a measure as available merely because it appears in a planned taxonomy.
