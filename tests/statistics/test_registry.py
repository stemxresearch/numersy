from numersy.statistics.descriptive._registry import (
    STATISTICS_CATEGORY_NAMES,
    STATISTICS_MEASURE_NAMES,
    STATISTICS_REGISTRY
)


def test_statistics_category_names_match_registry():
    """Ensure all declared statistical categories exist in the registry."""

    assert set(STATISTICS_CATEGORY_NAMES) == set(STATISTICS_REGISTRY)


def test_statistics_measure_names_match_registry():
    """Ensure all statistical measures are derived from the registry."""

    expected_measures = {
        measure
        for measures in STATISTICS_REGISTRY.values()
        for measure in measures
    }

    assert STATISTICS_MEASURE_NAMES == expected_measures