# JSON and serialization

Structured results are especially useful when computation is consumed by web applications, APIs, or other services.

## Serialization contract

Document whether a result supports:

- Conversion to a Python dictionary.
- Conversion to a JSON string.
- Nested data classes.
- Lists, tuples, and dictionaries.
- NumPy or other third-party scalar and array types, if supported.

## Example response shape

The following is a conceptual example only:

```json
{
  "operation": "descriptive_summary",
  "result": {
    "mean": 18.14,
    "median": 18.0,
    "mode": {
      "values": [15],
      "count": 2,
      "frequency": 2,
      "is_unimodal": true,
      "is_bimodal": false,
      "is_multimodal": false
    }
  }
}
```

Do not treat this as a guaranteed NUMERSY response schema. The exact field names, numeric values, and envelope should be generated from a real execution and documented as a versioned contract.
