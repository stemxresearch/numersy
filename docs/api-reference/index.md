# API reference

This section documents the public Python interface.

The final reference should be generated from stable public modules and supplemented with conceptual explanations. Avoid exposing private modules (names beginning with `_`) as supported public API.

## Current project notes

- The package/import name selected for the project is `numersy`.
- The preferred alias discussed for examples is `import numersy as nsy`.
- A statistical namespace recommendation was `stats`, for example `nsy.stats...`; this is illustrative until confirmed in the package source.
- A statistical registry design has been discussed with names including `STATISTICS_REGISTRY`, `STATISTICS_CATEGORY_NAMES`, and `STATISTICS_MEASURE_NAMES`.

See [Statistics registry](statistics-registry.md), [Result models](result-models.md), and [Generated Python API](python-api.md).
