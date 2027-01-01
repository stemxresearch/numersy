from numersy._core.configuration import ComputationConfig
from numersy._core.results import ComputationResult


def execute_operation(
    *,
    operation,
    method,
    compute,
    input_data,
    config=None,
):
    """Execute a numerical operation and package its result."""

    if config is None:
        config = ComputationConfig()

    computed = compute()

    return ComputationResult(
        operation=operation,
        status="success",
        method=method,
        input=input_data,
        results=computed,
        metadata={
            "output": config.output,
        },
    )