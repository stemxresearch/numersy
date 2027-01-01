# Installation

The intended installation experience is through Python's package installer:

```bash
python -m pip install numersy
```

Use a virtual environment for project isolation:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Then install NUMERSY:

```powershell
python -m pip install --upgrade pip
python -m pip install numersy
```

## Development installation

When working from a local source checkout, install the project in editable mode from its root:

```bash
python -m pip install -e .
```

Install development and test dependencies according to the project's `pyproject.toml`.

## Verify the installation

Once the package has a confirmed public version and import interface, add a smoke test here. For example, the following import name reflects the chosen package name, but should be verified against the source tree:

```python
import numersy
```

Do not publish an installation command until the package is actually available from the selected package index.
