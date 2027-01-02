"""
Computational configuration models.

Defines settings controlling how numerical and statistical
computations are performed, including numerical methods,
missing-value handling, and output precision.
"""

from dataclasses import dataclass
from math import isfinite
from numbers import Real
from typing import Any

from numersy._typing import (
    LiteralNaNPolicy,
    NAN_POLICY,
    QuantileMethod,
)
from numersy.statistics.descriptive._registry import (
    QUANTILE_METHOD_REGISTRY,
)


@dataclass(frozen=True, slots=True)
class ComputationConfig:
    """Configure computational behaviour for NUMERSY analyses.

    Parameters
    ----------
    confidence_level : float, default=0.95
        Confidence level used when calculating confidence intervals.
        Must be strictly between 0 and 1.

    quantile_method : LiteralQuantileMethod, default="linear"
        Method used to calculate quantiles and percentiles.

    nan_policy : LiteralNaNPolicy, default="omit"
        Policy for handling missing and non-finite observations.

    precision : float or None, default=None
        Numerical tolerance used in computational comparisons.
        Must be finite and greater than zero when provided.

    ddof : int, default=1
        Delta degrees of freedom used in variance and standard
        deviation calculations. Must be a non-negative integer.

    alternative : LiteralAlternative, default="two-sided"
        Alternative hypothesis used in statistical hypothesis tests.
        Supported values are ``"two-sided"``, ``"greater"``,
        and ``"less"``.

    method : str or None, default=None
        Algorithm or computational method used when multiple methods
        are available for an operation.

    random_state : int or None, default=None
        Seed used to initialize random number generation for
        reproducible stochastic computations. Must be a non-negative
        integer when provided.
    """

    confidence_level: float = 0.95
    quantile_method: QuantileMethodLiteral = "linear"
    nan_policy: LiteralNaNPolicy = "omit"
    precision: float | None = None
    ddof: int = 1
    alternative: AlternativeLiteral = "two-sided"
    method: str | None = None
    random_state: int | None = None

    def __post_init__(self) -> None:
        """Validate computational configuration parameters."""

        # Confidence level
        if isinstance(self.confidence_level, bool) or not isinstance(
            self.confidence_level, Real
        ):
            raise TypeError("confidence_level must be a real number.")

        if not math.isfinite(self.confidence_level):
            raise ValueError("confidence_level must be finite.")

        if not 0 < self.confidence_level < 1:
            raise ValueError(
                "confidence_level must be strictly between 0 and 1."
            )

        # Quantile method
        if not isinstance(self.quantile_method, str):
            raise TypeError("quantile_method must be a string.")

        if self.quantile_method not in QUANTILE_METHOD_REGISTRY:
            raise ValueError(
                f"quantile_method must be one of "
                f"{sorted(QUANTILE_METHOD_REGISTRY)}."
            )

        # NaN policy
        if not isinstance(self.nan_policy, str):
            raise TypeError("nan_policy must be a string.")

        if self.nan_policy not in NAN_POLICY:
            raise ValueError(
                f"nan_policy must be one of {sorted(NAN_POLICY)}."
            )

        # Numerical precision
        if self.precision is not None:
            if isinstance(self.precision, bool) or not isinstance(
                self.precision, Real
            ):
                raise TypeError("precision must be a real number or None.")

            if not math.isfinite(self.precision):
                raise ValueError("precision must be finite.")

            if self.precision <= 0:
                raise ValueError("precision must be greater than zero.")

        # Degrees of freedom
        if isinstance(self.ddof, bool) or not isinstance(
            self.ddof, Integral
        ):
            raise TypeError("ddof must be an integer.")

        if self.ddof < 0:
            raise ValueError("ddof must be non-negative.")

        # Alternative hypothesis
        if not isinstance(self.alternative, str):
            raise TypeError("alternative must be a string.")

        if self.alternative not in ALTERNATIVE_REGISTRY:
            raise ValueError(
                f"alternative must be one of "
                f"{sorted(ALTERNATIVE_REGISTRY)}."
            )

        # Algorithm selection
        if self.method is not None:
            if not isinstance(self.method, str):
                raise TypeError("method must be a string or None.")

            if not self.method.strip():
                raise ValueError("method must not be empty.")

        # Random state
        if self.random_state is not None:
            if isinstance(self.random_state, bool) or not isinstance(
                self.random_state, Integral
            ):
                raise TypeError(
                    "random_state must be an integer or None."
                )

            if self.random_state < 0:
                raise ValueError(
                    "random_state must be non-negative."
                )


@dataclass(frozen=True, slots=True)
class OutputConfig:
    """
    Configuration for computation result presentation.

    Parameters
    ----------
    decimals : int, default=4
        Number of decimal places used when formatting numerical
        results. Must be a non-negative integer.
        Underlying computational precision is preserved.

    interpretation : bool, default=True
        Whether to include human-readable interpretations
        of applicable results.

    metadata : bool, default=True
        Whether to include computation metadata in the response.

    steps : dict[str, Any] or None, default=None
        Step-by-step computational details, organized as key-value
        pairs. If None, computational steps are not included.
    """

    decimals: int = 4
    interpretation: bool = True
    metadata: bool = True
    steps: bool = False

    def __post_init__(self) -> None:
        # Validate decimal places
        if isinstance(self.decimals, bool) or not isinstance(
            self.decimals, int
        ):
            raise TypeError(
                "decimals must be an integer; "
                f"got {type(self.decimals).__name__}."
            )

        if self.decimals < 0:
            raise ValueError(
                "decimals must be non-negative; "
                f"got {self.decimals}."
            )

        # Validate boolean fields
        boolean_fields = {
            "interpretation": self.interpretation,
            "metadata": self.metadata,
            "steps": self.steps
        }

        for field_name, value in boolean_fields.items():
            if not isinstance(value, bool):
                raise TypeError(
                    f"{field_name} must be a boolean; "
                    f"got {type(value).__name__}."
                )