"""Information and usage instructions for Numersy."""

from numersy._metadata import PACKAGE_INFO


def show_info() -> None:
    """Display an overview of Numersy and how to use its public API."""

    info = f"""
{PACKAGE_INFO.name}: {PACKAGE_INFO.description}
{"=" * (len(PACKAGE_INFO.name) + len(PACKAGE_INFO.description) + 2)}

{PACKAGE_INFO.long_description}

PACKAGE INFORMATION
-------------------

Name:
    {PACKAGE_INFO.name}

Version:
    {PACKAGE_INFO.version}

Organization:
    {PACKAGE_INFO.organization}

Author:
    {PACKAGE_INFO.author}

License:
    {PACKAGE_INFO.license}


STEM DISCIPLINES
----------------

1. numersy.mathematics
   Mathematical computations, including algebra, calculus,
   linear algebra, numerical methods, and optimization.

2. numersy.statistics
   Statistical analysis, probability, regression, and
   hypothesis testing.


IMPORTING THE LIBRARY
---------------------

    import numersy as nsy

    from numersy import mathematics, statistics


COMPUTATION EXAMPLES
--------------------

    import numersy as nsy

    result = nsy.mathematics.linalg.decompose(
        matrix=A,
        method="svd",
        output="detailed",
    )

    print(result.to_json())


STATISTICAL COMPUTATION EXAMPLE
-------------------------------

    result = nsy.statistics.correlation.pearson(
        x=[12, 15, 18, 20, 25],
        y=[24, 30, 35, 42, 48],
        output="detailed",
    )

    print(result.to_json())


STRUCTURED COMPUTATIONAL OUTPUTS
--------------------------------

Numersy exposes detailed computational results, including
calculation procedures, intermediate values, mathematical
expressions, and structured results.

Results can be serialized into JSON for integration with:

    - Web applications
    - REST APIs
    - Scientific software
    - Research platforms
    - Data-driven applications


PROJECT LINKS
-------------

Website:
    {PACKAGE_INFO.homepage}

Documentation:
    {PACKAGE_INFO.documentation}

Repository:
    {PACKAGE_INFO.repository}

Issues:
    {PACKAGE_INFO.issues}


For more information:

    help(nsy)
    help(nsy.mathematics)
    help(nsy.statistics)


{PACKAGE_INFO.copyright}
"""

    print(info)