# Statistical result structure

NUMERSY's statistical result design aims to return related outputs in a consistent, machine-readable structure.

## Design goals

1. Keep the result predictable for application developers.
2. Group related measures by meaning.
3. Represent structured values with explicit fields.
4. Include diagnostics and assumptions where relevant.
5. Make results serializable for APIs and web applications.
6. Avoid forcing consumers to reconstruct information already calculated by the engine.

## Data classes

The project has explored defining result data classes together in a single module. This can make the model layer easy to find during early development. As the model surface grows, keep class names and field responsibilities clear; split modules only when doing so improves maintainability.

For fields containing collections, use factories rather than shared mutable defaults:

```python
from dataclasses import dataclass, field
from typing import Any

@dataclass
class ExampleResult:
    details: dict[str, Any] = field(default_factory=dict)
    items: list[Any] = field(default_factory=list)
```

This is a general Python pattern, not a declaration of the current NUMERSY class names.

## Serialization

Define and test a single serialization contract. Decide whether the public interface returns Python dictionaries, JSON strings, or both. Document handling of NumPy scalar values, arrays, dates, non-finite floats, and nested dataclasses if those types are supported.

## Schema stability

Treat public result fields as part of the library's API. Document changes that rename, remove, or change the type of a field. Add tests for serialization and representative result shapes.
