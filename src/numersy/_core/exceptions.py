class NumersyError(Exception):
    """Base exception for all Numersy errors."""


class ValidationError(NumersyError):
    """Raised when input data or parameters are invalid."""


class NormalizationError(NumersyError):
    """Raised when input data cannot be normalized."""


class ComputationError(NumersyError):
    """Raised when a numerical computation fails."""


class SerializationError(NumersyError):
    """Raised when a result cannot be serialized."""


class ConfigurationError(NumersyError):
    """Raised when configuration settings are invalid."""