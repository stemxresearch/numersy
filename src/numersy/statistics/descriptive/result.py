import json
from typing import Any


class DescriptiveResult:
    """
    Structured result returned by descriptive.analyze().
    """

    def __init__(
        self,
        *,
        results: dict[str, Any],
        metadata: dict[str, Any],
        output: str,
    ):
        self.results = results
        self.metadata = metadata
        self.output = output

    def to_dict(self) -> dict[str, Any]:
        return {
            "analysis": "descriptive_statistics",
            "output": self.output,
            "metadata": self.metadata,
            "results": self.results,
        }

    def to_json(self, indent: int = 2) -> str:
        return json.dumps(
            self.to_dict(),
            indent=indent,
            ensure_ascii=False,
            allow_nan=False,
        )

    def __repr__(self) -> str:
        return (
            f"DescriptiveResult("
            f"output={self.output!r}, "
            f"sections={list(self.results)})"
        )