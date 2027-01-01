from dataclasses import dataclass


@dataclass(frozen=True)
class ComputationConfig:
    output: str = "summary"

    include_interpretation: bool = True
    include_diagnostics: bool = True
    include_visualization: bool = True
    include_steps: bool = False

    confidence_level: float = 0.95
    alpha: float = 0.05

    missing_values: str = "raise"

    def __post_init__(self):
        if self.output not in {"summary", "full", "visualization"}:
            raise ValueError("Invalid output mode.")

        if not 0 < self.confidence_level < 1:
            raise ValueError("confidence_level must be between 0 and 1.")

        if not 0 < self.alpha < 1:
            raise ValueError("alpha must be between 0 and 1.")