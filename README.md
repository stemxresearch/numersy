# NUMERSY Documentation

A documentation site starter for the NUMERSY Python library.

**Positioning:** Scientific computing, simplified.

NUMERSY is being developed as a Python library for structured mathematical and scientific computation. Its intended developer experience goes beyond returning a single answer: operations can expose calculation details, statistical measures, diagnostics, interpretation, and machine-readable results.

This documentation package is deliberately careful about implementation status. The discussions to date establish the product direction and parts of the statistical result-model design, but they do not establish every public import path or callable signature. Pages identify illustrative APIs as examples rather than promises.

## Build locally

```bash
python -m pip install -r requirements-docs.txt
python -m mkdocs serve
```

Open <http://127.0.0.1:8000>.

Build the static site:

```bash
python -m mkdocs build --strict
```

The generated site is written to `site/`.

## Before publishing

1. Replace the GitHub repository placeholder in `mkdocs.yml`.
2. Confirm the public package API and update all illustrative snippets.
3. Add the final package version, supported Python versions, license, and installation instructions once verified against `pyproject.toml` and the release on PyPI.
4. Run every code sample against the released package.
5. Configure the custom domain `docs.numersy.com` in GitHub Pages when ready.

## Documentation principles

- Explain the scientific meaning of each operation, not only its arguments.
- Show inputs, outputs, assumptions, diagnostics, and interpretation.
- Distinguish implemented features from planned capabilities.
- Prefer stable public APIs over internal module paths.
- Keep examples reproducible and test them in CI.
