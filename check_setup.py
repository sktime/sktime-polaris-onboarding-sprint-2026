"""Check that your Python setup is ready for the sprint.

Run it with the Python environment you want to check, from any folder:

    python check_setup.py

It checks the notebook requirements of this repository, and shows which
contributor tools and project packages (sktime, pytorch-forecasting, pgmpy)
are installed, and whether they are editable installs from a local clone.
"""

import importlib
import importlib.metadata
import json
import shutil
import subprocess
import sys
from pathlib import Path

OK, WARN, FAIL = "[ OK ]", "[WARN]", "[FAIL]"

# packages needed to run the notebooks in this repository
NOTEBOOK_PACKAGES = {
    "sktime": "sktime",
    "sklearn": "scikit-learn",
    "statsmodels": "statsmodels",
    "pandas": "pandas",
    "numpy": "numpy",
    "matplotlib": "matplotlib",
    "seaborn": "seaborn",
    "torch": "torch",
    "pytorch_forecasting": "pytorch-forecasting",
    "jupyterlab": "jupyterlab",
    "ipykernel": "ipykernel",
}

# packages you only need for the project you want to contribute to
PROJECT_PACKAGES = {
    "sktime": "sktime",
    "pytorch_forecasting": "pytorch-forecasting",
    "pgmpy": "pgmpy",
    "pytest": "pytest",
}

failures = []


def report(status, name, detail=""):
    print(f"  {status} {name:<22} {detail}")
    if status == FAIL:
        failures.append(name)


def editable_location(dist_name):
    """Return the source folder if the package is an editable install, else None."""
    try:
        dist = importlib.metadata.distribution(dist_name)
        direct_url = dist.read_text("direct_url.json")
    except importlib.metadata.PackageNotFoundError:
        return None
    if not direct_url:
        return None
    info = json.loads(direct_url)
    if info.get("dir_info", {}).get("editable"):
        return info.get("url", "").removeprefix("file://")
    return None


def check_package(module, dist_name, required):
    try:
        mod = importlib.import_module(module)
    except Exception as e:  # noqa: BLE001
        if required:
            report(FAIL, dist_name, f"not importable ({type(e).__name__}: {e})")
        else:
            report(WARN, dist_name, "not installed (only needed if you work on it)")
        return
    version = getattr(mod, "__version__", None)
    if version is None:
        try:
            version = importlib.metadata.version(dist_name)
        except importlib.metadata.PackageNotFoundError:
            version = "?"
    source = editable_location(dist_name)
    detail = f"{version}, editable install from {source}" if source else version
    report(OK, dist_name, detail)


def check_command(name, args, required, hint):
    if shutil.which(args[0]) is None:
        report(FAIL if required else WARN, name, f"not found. {hint}")
        return None
    try:
        out = subprocess.run(args, capture_output=True, text=True, timeout=30)
    except Exception as e:  # noqa: BLE001
        report(FAIL if required else WARN, name, f"could not run ({e})")
        return None
    return out.stdout.strip()


print("\nPython")
v = sys.version_info
version = f"{v.major}.{v.minor}.{v.micro}"
if (3, 11) <= (v.major, v.minor) <= (3, 14):
    report(OK, "python", f"{version} at {sys.executable}")
else:
    report(FAIL, "python", f"{version}: use Python 3.11 to 3.14 (3.12 recommended)")
in_venv = sys.prefix != sys.base_prefix or (Path(sys.prefix) / "conda-meta").exists()
if in_venv:
    report(OK, "virtual environment", sys.prefix)
else:
    report(WARN, "virtual environment", "not in a virtual environment (see README)")

print("\nGit")
git_version = check_command(
    "git", ["git", "--version"], True, "Install it from https://git-scm.com/downloads"
)
if git_version:
    report(OK, "git", git_version)
    for key in ["user.name", "user.email"]:
        value = check_command(key, ["git", "config", "--get", key], False, "")
        if value:
            report(OK, key, value)
        else:
            report(WARN, key, f'not set: git config --global {key} "..."')

print("\nNotebook requirements (this repository)")
for module, dist_name in NOTEBOOK_PACKAGES.items():
    check_package(module, dist_name, required=True)

print("\nContributor tools")
pre_commit = check_command(
    "pre-commit",
    ["pre-commit", "--version"],
    False,
    "Installed with the dev extras of the project you contribute to",
)
if pre_commit:
    report(OK, "pre-commit", pre_commit)

print("\nProject packages (you need only the one you contribute to)")
for module, dist_name in PROJECT_PACKAGES.items():
    check_package(module, dist_name, required=False)

print("\nSmoke test")
try:
    from sktime.datasets import load_airline
    from sktime.forecasting.naive import NaiveForecaster

    y_pred = NaiveForecaster(strategy="last", sp=12).fit(load_airline(), fh=[1, 2, 3])
    y_pred = y_pred.predict()
    report(OK, "sktime forecast", f"predicted {len(y_pred)} steps")
except Exception as e:  # noqa: BLE001
    report(FAIL, "sktime forecast", f"{type(e).__name__}: {e}")

print()
if failures:
    print(f"Not ready yet: fix {', '.join(failures)} (see the README), then run again.")
    sys.exit(1)
print("All required checks passed. You are ready for the notebooks!")
