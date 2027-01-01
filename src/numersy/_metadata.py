
"""Package metadata utilities for Numersy."""

from dataclasses import dataclass
from importlib.metadata import PackageNotFoundError, metadata, version

from numersy._version import __version__


ORGANIZATION = "STACKGINEER, INC"
COPYRIGHT_YEAR = 2027


@dataclass(frozen=True, slots=True)
class PackageInfo:
    """Immutable metadata describing the Numersy package."""

    name: str
    import_name: str
    version: str
    description: str
    long_description: str
    organization: str
    year: str
    author: str
    author_email: str
    license: str
    homepage: str
    repository: str
    documentation: str
    issues: str

    @property
    def copyright(self) -> str:
        """Return the package copyright statement."""
        return f"Copyright © {self.year} {self.organization}"


def _load_package_info() -> PackageInfo:
    """Load package information from installed distribution metadata."""

    try:
        package = metadata("numersy")
        package_version = version("numersy")

    except PackageNotFoundError:
        package = None
        package_version = __version__

    def get_field(field: str, default: str = "") -> str:
        """Safely retrieve an optional metadata field."""
        if package is None:
            return default

        return package.get(field) or default

    def get_url(label: str) -> str:
        """Retrieve a project URL by its metadata label."""
        if package is None:
            return ""

        for entry in package.get_all("Project-URL", []):
            name, _, url = entry.partition(",")

            if name.strip().lower() == label.lower():
                return url.strip()

        return ""

    return PackageInfo(
        name=get_field("Name", "Numersy"),
        import_name="numersy",
        version=package_version,
        description=get_field(
            "Summary",
            "Step-by-Step Numerical and Symbolic Computing for STEM",
        ),
        long_description=(
            "A comprehensive Python library for step-by-step numerical "
            "and symbolic computing across STEM disciplines. Numersy "
            "provides reusable computational tools that expose detailed "
            "calculation procedures, intermediate results, mathematical "
            "expressions, and structured, serializable, JSON-ready outputs "
            "for software applications, scientific research, and "
            "web-based computation platforms."
        ),
        organization=ORGANIZATION,
        year=COPYRIGHT_YEAR,
        author=get_field("Author", ORGANIZATION),
        author_email=get_field(
            "Author-email",
            "opensource@numersy.org",
        ),
        license="Apache-2.0",
        homepage=get_url("Homepage"),
        repository=get_url("Repository"),
        documentation=get_url("Documentation"),
        issues=get_url("Issues"),
    )


PACKAGE_INFO = _load_package_info()