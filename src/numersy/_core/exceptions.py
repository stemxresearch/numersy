class NumhyperError(Exception):
    """Base exception for all NUMHYPER errors."""


class ValidationError(NumhyperError):
    """Raised when input data or parameters are invalid."""


class NormalizationError(NumhyperError):
    """Raised when input data cannot be normalized."""


class ComputationError(NumhyperError):
    """Raised when a numerical computation fails."""


class SerializationError(NumhyperError):
    """Raised when a result cannot be serialized."""


class ConfigurationError(NumhyperError):
    """Raised when configuration settings are invalid."""