# Quickstart

This page describes the intended developer workflow. The exact operation names below are illustrative and must be aligned with the implemented public API before publication.

## 1. Import NUMERSY

The preferred documentation alias discussed for examples is `nsy`:

```python
import numersy as nsy
```

## 2. Provide data and request a computation

An illustrative descriptive-statistics workflow might look like:

```python
observations = [12, 15, 15, 18, 20, 22, 25]

# Illustrative only: replace with the implemented public API.
result = nsy.stats.descriptive.analyze(observations)
```

## 3. Inspect the result

A structured result should be straightforward to inspect from Python:

```python
# Illustrative only; available attributes depend on the result model.
print(result)
```

## 4. Serialize when supported

The project has discussed JSON-friendly result output. If the public result type implements a serializer, document its exact method here. An earlier illustrative design used:

```python
# Illustrative only; confirm the serializer method in source.
payload = result.to_json()
```

## What to document for every operation

- A small, reproducible input.
- The exact call and parameter types.
- The complete returned structure.
- The mathematical or statistical method used.
- Assumptions and diagnostics.
- Interpretation of the result.
- Error cases and edge conditions.
