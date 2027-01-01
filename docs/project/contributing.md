# Contributing

Contribution instructions should be aligned with the repository's actual policies before public release.

## Development setup

```bash
python -m venv .venv
```

Activate the environment, then install the project and development dependencies:

```bash
python -m pip install -e .
python -m pip install pytest pytest-cov
```

The project discussions included `pytest` and `pytest-cov` as development tools. Confirm the authoritative dependency versions and test configuration in `pyproject.toml`.

## Tests

Run:

```bash
pytest
```

If coverage options are configured, verify that `pytest-cov` is installed. A pytest configuration that passes `--cov` options will fail when the coverage plugin is missing.

## Contribution expectations

- Add tests for new behavior.
- Document public functions and result fields.
- Keep mathematical definitions and implementation behavior consistent.
- Include edge cases and invalid-input tests.
- Update the changelog for user-visible changes.
