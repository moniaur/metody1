## Purpose

Short, actionable guidance for an AI coding agent to be productive in this repository.

## Quick start (Windows / PowerShell)

1. Activate the project virtual environment located at `python/metody_obl/` (this repository includes a local venv):

```powershell
# from the repository root
& .\python\metody_obl\Scripts\Activate.ps1
```

2. Run example scripts (these are small educational labs under `lab/` and `python/metody_obl/src/`):

```powershell
python .\lab\lab10.py
python .\python\metody_obl\src\lab1.py
```

Note: the venv contains `python.exe` and `pip.exe` (see `python/metody_obl/Scripts/`). The repo appears to use Python 3.13 (compiled files under `Lib/site-packages/*cpython-313.pyc`).

## High-level architecture / intent

- This repository contains a small collection of numerical/educational lab scripts rather than a packaged application. The two main areas are:
  - `lab/` — top-level lab scripts (e.g. `lab10.py`) used for experiments and demos.
  - `python/metody_obl/src/` — additional lab examples and notebooks (e.g. `lab1.py`, `lab1.ipynb`).
- There is a self-contained virtual environment under `python/metody_obl/`, which includes its own `Lib/site-packages/`.

Why this matters for an agent:
- Changes should respect the lightweight script style (these are not libraries with formal packaging). Prefer minimal, non-invasive edits unless adding a new module.
- Use the included venv for running and testing changes to match the developer environment.

## Project-specific patterns and conventions

- Small, single-file scripts: many examples use top-level script code (no `if __name__ == "__main__"` guard). When adding features, either follow the script style or refactor into a small function and add a guarded runner.
- Numerical / scientific stack: code relies on NumPy/SciPy/Matplotlib idioms. Examples:
  - `lab/lab10.py` defines `dipole_rho(N: int, sigma: float, amp: float = 1.0)` using `np.mgrid` and Gaussian blobs.
  - `python/metody_obl/src/lab1.py` performs finite-difference sampling on `np.sin` across many `h` values.
- Minor code smells to watch for:
  - `lab/lab10.py` declares `dict = {}` at top-level which shadows the built-in `dict`. Avoid reusing builtin names.

## Key files and directories to inspect when changing code

- `lab/lab10.py` — example function `dipole_rho` (useful for image/field generation examples).
- `python/metody_obl/src/lab1.py` and `lab1.ipynb` — pedagogical examples showing how values are computed and printed.
- `python/metody_obl/Scripts/` — activation scripts (Windows Powershell: `Activate.ps1`). Use these to reproduce the developer environment.
- `python/metody_obl/Lib/site-packages/` — included packages; useful when diagnosing import issues without internet access.

## Build / test / debug workflows (what actually works here)

- There is no CI or test harness in the repository. Quick manual checks:
  1. Activate the venv (see Quick start).
  2. Run the script you changed (e.g., `python .\lab\lab10.py`).
  3. If you add a new module, run Python with that module or add a short script under `lab/` that exercises it.

Tips for debugging:
- Use the venv's `python.exe` so imports resolve to the same site-packages included in `python/metody_obl/Lib`.
- For interactive exploration, open `python/metody_obl/Scripts\python.exe` or run notebooks in `python/metody_obl/src/`.

## Integration points & external dependencies

- External dependencies are expected to be NumPy, SciPy and Matplotlib (seen in source imports). There is an included `requirements.txt` under the venv root but it is currently empty — rely on the venv's `Lib/site-packages/` to see available packages.

## What to change and how to verify

- Small improvements are safe (rename variables that shadow builtins, add `if __name__ == "__main__"` guards, add unit-test scaffolding). When modifying behavior, run the exact script(s) that use the changed code.
- If you add dependencies, update a top-level `requirements.txt` or the venv only after confirming with the repo owner — this repo keeps a self-contained venv which may be intentional.

## Examples to reference in edits

- To compute a test field, call `dipole_rho(128, 5.0)` from `lab/lab10.py` and visualize with Matplotlib.
- To reproduce the finite-difference example, run `python\python.exe python\metody_obl\src\lab1.py` after venv activation.

## Missing / not found

- There are no `.github/copilot-instructions.md`, `AGENT.md`, `AGENTS.md`, or other AI-agent guidance files in the repository; this file is intended to be the single concise source.

## Quick feedback request

If any part of the project workflow is inaccurate (Python version, where you run scripts, missing deps, or preferred test commands), tell me and I will update this file accordingly.
