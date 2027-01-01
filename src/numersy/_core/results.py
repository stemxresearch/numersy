from dataclasses import dataclass, field
from typing import Any

from numersy._core.serialization import (
    serialize_json,
    to_json_compatible,
)


@dataclass
class ComputationResult:
    operation: str
    status: str
    method: str | None = None

    input: dict[str, Any] = field(default_factory=dict)
    results: dict[str, Any] = field(default_factory=dict)

    interpretation: Any = None
    diagnostics: Any = None
    visualization: Any = None
    steps: Any = None

    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self):
        return to_json_compatible(self)

    def to_json(self, *, indent=2):
        return serialize_json(self, indent=indent)