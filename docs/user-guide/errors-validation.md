# Errors and input validation

Reliable scientific software must make invalid inputs understandable.

For every public operation, document:

- Required and optional parameters.
- Accepted Python types and shapes.
- Whether empty inputs are allowed.
- Missing and non-finite value handling.
- Domain and range restrictions.
- Minimum sample sizes.
- Exceptions raised and their meaning.

## Recommended behavior

Raise clear, specific exceptions for invalid inputs rather than returning a plausible-looking result. Error messages should identify the invalid parameter and explain the expected input without exposing internal implementation details.

The actual exception classes and validation policy must be taken from the current source code before this page is treated as a definitive reference.
