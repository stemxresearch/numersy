
from dataclasses import dataclass

from numersy._config import DEFAULT_OUTPUT
from numersy.statistics.descriptive._defaults import (
    DEFAULT_DATA_QUALITY,
    DEFAULT_OUTLIERS,
    DEFAULT_STATISTICS,
    DEFAULT_VISUALIZATION
)


@dataclass(frozen=True, slots=True)
class DescriptiveConfig:
    statistics: tuple[str, ...] = DEFAULT_STATISTICS
    data_quality: tuple[str, ...] = DEFAULT_DATA_QUALITY
    outliers: tuple[str, ...] = DEFAULT_OUTLIERS
    visualization: tuple[str, ...] = DEFAULT_VISUALIZATION
    output: str = DEFAULT_OUTPUT