"""
Shared internal type definitions for Numersy.

This module provides common type aliases used throughout the package.

Centralizing shared typing definitions improves consistency,
promotes type safety, and helps prevent circular dependencies
between computational modules and STEM discipline subpackages.
"""

from collections.abc import Callable
from typing import Literal, TypeAlias

import numpy as np
from numpy.typing import ArrayLike


# ---------------------------------------------------------------------
# FUNDAMENTAL NUMERICAL TYPES
# ---------------------------------------------------------------------

ScalarType: TypeAlias = int | float | np.integer | np.floating

ComplexScalarType: TypeAlias = complex | np.complexfloating

ArrayLikeType: TypeAlias = ArrayLike


# ---------------------------------------------------------------------
# MATHEMATICAL FUNCTION TYPES
# ---------------------------------------------------------------------

RealFunctionType: TypeAlias = Callable[[float], float]

VectorFunctionType: TypeAlias = Callable[
    [float, np.ndarray],
    np.ndarray,
]

VectorToScalarFunctionType: TypeAlias = Callable[
    [np.ndarray],
    float,
]

VectorToVectorFunctionType: TypeAlias = Callable[
    [np.ndarray],
    np.ndarray,
]


# ---------------------------------------------------------------------
# DIFFERENTIAL EQUATION FUNCTION TYPES
# ---------------------------------------------------------------------

ODEFunctionType: TypeAlias = Callable[
    [float, np.ndarray],
    np.ndarray,
]

ExactSolutionFunctionType: TypeAlias = Callable[
    [float],
    ArrayLike,
]

JacobianFunctionType: TypeAlias = Callable[
    [float, np.ndarray],
    np.ndarray,
]

MassMatrixFunctionType: TypeAlias = Callable[
    [float, np.ndarray],
    np.ndarray,
]


# ---------------------------------------------------------------------
# OPTIMIZATION FUNCTION TYPES
# ---------------------------------------------------------------------

ObjectiveFunctionType: TypeAlias = Callable[
    [np.ndarray],
    float,
]

GradientFunctionType: TypeAlias = Callable[
    [np.ndarray],
    np.ndarray,
]

HessianFunctionType: TypeAlias = Callable[
    [np.ndarray],
    np.ndarray,
]


# ---------------------------------------------------------------------
# NUMERICAL METHOD TYPES
# ---------------------------------------------------------------------

StepSizeFunctionType: TypeAlias = Callable[
    [float],
    float,
]


# ---------------------------------------------------------------------
# STRING CONFIGURATION TYPES
# ---------------------------------------------------------------------

StringCase: TypeAlias = Literal[
    "preserve",
    "lower",
    "upper",
    "title",
]

UnicodeForm: TypeAlias = Literal[
    "NFC",
    "NFD",
    "NFKC",
    "NFKD",
]


# ---------------------------------------------------------------------
# ERROR HANDLING TYPES
# ---------------------------------------------------------------------

CoerceErrors: TypeAlias = Literal[
    "raise",
    "return_original",
    "ignore",
]

NaNPolicy: TypeAlias = Literal[
    "omit",
    "propagate",
    "raise",
]


# ---------------------------------------------------------------------
# STATISTICAL CONFIGURATION TYPES
# ---------------------------------------------------------------------

Alternative: TypeAlias = Literal[
    "two-sided",
    "greater",
    "less",
]

QuantileMethod: TypeAlias = Literal[
    "linear",
    "lower",
    "higher",
    "midpoint",
    "nearest",
]


# ---------------------------------------------------------------------
# ENUMERATION TYPES
# ---------------------------------------------------------------------

EnumMode: TypeAlias = Literal[
    "auto",
    "member",
    "value",
    "name",
]