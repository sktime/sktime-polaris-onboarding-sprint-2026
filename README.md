# sktime onboarding sprint 2026 at Polaris School of Technology

This repository has the setup guide and notebooks for the sktime onboarding dev sprint at Polaris School of Technology, Bangalore. During the sprint you make your first open source contributions to [sktime](https://www.sktime.net/), [pytorch-forecasting](https://pytorch-forecasting.readthedocs.io/) or [pgmpy](https://pgmpy.org/), with help from the core developers.

This README takes you from an empty laptop to a setup where you can open a pull request. Do **Step 1** before the sprint starts. Do **Step 2** only for the project you want to contribute to.

[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/sktime/sktime-polaris-onboarding-sprint-2026/main?urlpath=lab/tree/notebooks) [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sktime/sktime-polaris-onboarding-sprint-2026/) [![sktime docs](https://img.shields.io/badge/docs-sktime-blue)](https://www.sktime.net/en/stable/) [![pytorch-forecasting docs](https://img.shields.io/badge/docs-pytorch--forecasting-blue)](https://pytorch-forecasting.readthedocs.io/) [![pgmpy docs](https://img.shields.io/badge/docs-pgmpy-blue)](https://pgmpy.org/) [![GitHub](https://img.shields.io/badge/github-sprint-black?logo=github)](https://github.com/sktime/sktime-polaris-onboarding-sprint-2026/) [![Discord](https://img.shields.io/badge/discord-sktime-5865F2?logo=discord&logoColor=white)](https://discord.com/invite/54ACzaFsn7) [![Discord pgmpy](https://img.shields.io/badge/discord-pgmpy-5865F2?logo=discord&logoColor=white)](https://discord.gg/DRkdKaumBs) [![LinkedIn](https://img.shields.io/badge/linkedin-sktime-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/company/scikit-time/)

## Contents

- [What is in this repository](#what-is-in-this-repository)
- [What you will need](#what-you-will-need)
- [Step 1: Basic Python setup](#step-1-basic-python-setup)
- [Step 2: Set up for contributing](#step-2-set-up-for-contributing)
  - [sktime](#sktime)
  - [pytorch-forecasting](#pytorch-forecasting)
  - [pgmpy](#pgmpy)
- [Final requirements check](#final-requirements-check)
- [Troubleshooting](#troubleshooting)
- [Getting help](#getting-help)

## What is in this repository

- `README.md`: this setup guide.
- `check_setup.py`: a script that checks your Python environment and tells you what is missing.
- `notebooks/`: Jupyter notebooks for the intro sessions. Start with `00_sktime_general_intro.ipynb`, an introduction to forecasting with `sktime`. The notebook list may change over time.

The notebook dependencies are in `pyproject.toml`: `sktime` and `pytorch-forecasting`, with PyTorch, plus Jupyter. `requirements.txt` has the same list for people who prefer a pip requirements file. On Linux and Windows, both files install the CPU-only build of PyTorch, which is much smaller than the default CUDA build. You don't need a GPU for the sprint.

## What you will need

- A laptop running Windows, macOS or Linux, with about 5 GB of free disk space (PyTorch alone is large, and you need it for pytorch-forecasting).
- A [GitHub account](https://github.com/signup).
- [git](https://git-scm.com/downloads).
- Python 3.11, 3.12, 3.13 or 3.14. **We recommend Python 3.12**: all three projects support it, and optional dependencies such as PyTorch support it best. Newer Python versions often get wheels for optional dependencies late.
- A code editor. [VS Code](https://code.visualstudio.com/) with the [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python) works well, but any editor is fine.
- A terminal: Terminal on macOS, your usual shell on Linux, PowerShell on Windows.

On Windows you can also use the [Windows Subsystem for Linux (WSL)](https://learn.microsoft.com/en-us/windows/wsl/install) and follow the Linux instructions.

## Step 1: Basic Python setup

### 1.1 Install and configure git

Install git from [git-scm.com](https://git-scm.com/downloads), then tell git who you are. Use the email address of your GitHub account:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

To push to GitHub you need to authenticate. The simplest way is the [GitHub CLI](https://cli.github.com/): run `gh auth login` and follow the prompts. You can also [set up an SSH key](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent).

### 1.2 Install uv

[uv](https://docs.astral.sh/uv/) is a fast Python package and environment manager, and the quickest way to get started. It can also install Python for you, so you don't need a separate Python install.

macOS and Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Windows (PowerShell):

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Open a new terminal afterwards, and check that it works with `uv --version`. For other options, see the [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/).

If you already use `pip` and `venv`, `conda` or Poetry, you can keep using them. The steps below have instructions for each.

### 1.3 Clone this repository and create the environment

```bash
git clone https://github.com/sktime/sktime-polaris-onboarding-sprint-2026.git
cd sktime-polaris-onboarding-sprint-2026
```

Then create the environment with **one** of the following options.

**With uv (recommended).** From the repository root:

```bash
uv sync --python 3.12
uv run jupyter lab
```

`uv sync` creates a virtual environment in `.venv` and installs the dependencies into it. `uv run` runs a command inside that environment.

**With venv and pip.** From the repository root:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m jupyter lab
```

On Windows, use `py -3.12 -m venv .venv` to create the environment, and activate it with:

```powershell
.venv\Scripts\activate
```

**With conda.** We recommend the free [Miniforge](https://github.com/conda-forge/miniforge) distribution. Commercial distributions such as Anaconda may not be free for commercial use.

```bash
conda create -n sktime-sprint python=3.12
conda activate sktime-sprint
python -m pip install -r requirements.txt
python -m jupyter lab
```

**With Poetry.** Use Poetry 2.0 or newer.

```bash
poetry env use 3.12
poetry install
poetry run jupyter lab
```

Poetry does not read the CPU-only PyTorch setting in `pyproject.toml`, so on Linux and Windows it installs the large CUDA build. To avoid that, run `poetry run pip install torch --index-url https://download.pytorch.org/whl/cpu` before `poetry install`, or use one of the other options.

Jupyter Lab opens in your browser. Open `notebooks/00_sktime_general_intro.ipynb`, and select the kernel for the environment where you installed the dependencies. If that environment is not listed as a kernel, register it yourself:

```bash
python -m ipykernel install --user --name sktime-sprint --display-name "sktime sprint"
```

In VS Code, open the repository folder, open the notebook, and pick the `.venv` environment (or your conda environment) with *Select Kernel* in the top right.

### 1.4 Check your setup

Run the setup check from the repository root, in the environment you just created:

```bash
uv run python check_setup.py     # with uv
python check_setup.py            # with venv, conda or Poetry, environment activated
```

Every line under *Python*, *Git* and *Notebook requirements* should say `[ OK ]`. Lines with `[WARN]` are for Step 2, so you can ignore them for now. The script ends with:

```
All required checks passed. You are ready for the notebooks!
```

Then open the intro notebook and run the cells under **Block 0 · Setup check**. They print your Python, sktime and pandas versions. If both checks pass, you are ready for the intro sessions.

## Step 2: Set up for contributing

To contribute code, you need your own copy (*fork*) of the project on GitHub, a local clone of that fork, and a virtual environment with an *editable* install of the project. In an editable install, Python imports the code from your clone, so your changes take effect without reinstalling.

The steps are the same for all three projects:

1. **Fork** the repository on GitHub, with the *Fork* button at the top right of the project page.
2. **Clone your fork** and add the original repository as the `upstream` remote, so that you can pull in new changes later.
3. **Create a new virtual environment inside the clone.** Use one environment per project, separate from the environment of this repository.
4. **Install the project in editable mode** with its developer dependencies.
5. **Install the pre-commit hooks**, which format and lint your code on every commit.
6. **Check the install** and run a few tests.
7. **Create a branch** for your change. Never work on the main branch of your fork.

You only need to set up the project you want to work on. The sections below list the commands for each project.

The commands use uv. With plain `venv` and `pip`, replace `uv venv .venv --python 3.12` with `python3.12 -m venv .venv`, and `uv pip install` with `python -m pip install`. With conda, create and activate a conda environment instead, then use `python -m pip install`. On Windows, activate the environment with `.venv\Scripts\activate` instead of `source .venv/bin/activate`.

### sktime

Docs: [developer installation](https://www.sktime.net/en/stable/installation.html#full-developer-setup-for-contributors-and-extension-developers) · [contribution guide](https://www.sktime.net/en/stable/get_involved/contributing.html) · [git workflow](https://www.sktime.net/en/stable/developer_guide/git_workflow.html) · [adding an estimator](https://www.sktime.net/en/stable/developer_guide/add_estimators.html) · [good first issues](https://github.com/sktime/sktime/issues?q=is%3Aissue%20state%3Aopen%20label%3A%22good%20first%20issue%22)

Fork [sktime/sktime](https://github.com/sktime/sktime), then:

```bash
git clone https://github.com/<your-username>/sktime.git
cd sktime
git remote add upstream https://github.com/sktime/sktime.git

uv venv .venv --python 3.12
source .venv/bin/activate
uv pip install -e ".[dev]"
pre-commit install
```

- The `dev` extra brings `pytest`, its plugins and `pre-commit`.
- Many sktime estimators wrap other packages (*soft dependencies*), such as `statsmodels` or `torch`. They are not installed by default. Install only what your work needs, for example `uv pip install statsmodels`, or the extra for a task such as `uv pip install -e ".[dev,forecasting]"`. Avoid `all_extras`: it is large, slow to install, and often fails to resolve on newer Python versions.
- Use `uv pip install`, not `uv sync` or `uv add`. Those create a `uv.lock` file and may change `pyproject.toml`, and sktime does not track either change. If a `uv.lock` appears, don't commit it.

Check that Python imports sktime from your clone:

```bash
python -c "import sktime; print(sktime.__version__, sktime.__file__)"
```

The path must be inside your clone. If it points to `site-packages`, another sktime install is shadowing yours: uninstall it, and repeat the editable install.

Run a test file and the estimator checks for one estimator:

```bash
python -m pytest sktime/forecasting/tests/test_naive.py --only_changed_modules False --matrixdesign False -n0 -q
python -c "from sktime.utils.estimator_checks import check_estimator; from sktime.forecasting.naive import NaiveForecaster; check_estimator(NaiveForecaster, raise_exceptions=True); print('all checks passed')"
```

By default sktime's test setup only runs tests for modules that changed, and only a sample of test combinations. The two `False` flags turn that off, so the tests really run. If the summary says that everything was skipped or nothing was selected, nothing was tested.

`check_estimator` is the command you will use most often: it runs the full sktime test suite for one estimator, for example after you add `get_test_params` or fix a docstring.

Pull requests go against the `main` branch of `sktime/sktime`.

**Agent skills.** The sktime repository ships skills for AI coding agents (Claude Code, Codex, Cursor, Gemini CLI and others) in [`.claude/skills/`](https://github.com/sktime/sktime/tree/main/.claude/skills) and [`.agents/skills/`](https://github.com/sktime/sktime/tree/main/.agents/skills). If you use an agent, start it from the root of your clone and it picks them up. For example, `sktime-dev-setup` sets up and checks this environment, and `sktime-pr-check` reviews your branch before you open a PR. You are responsible for every line you submit, so review what the agent writes.

### pytorch-forecasting

Docs: [installation and contributing](https://pytorch-forecasting.readthedocs.io/en/latest/installation.html) · [contribution guide](https://www.sktime.net/en/stable/get_involved/contributing.html) (shared with sktime) · [tutorials](https://pytorch-forecasting.readthedocs.io/en/latest/tutorials.html) · [good first issues](https://github.com/sktime/pytorch-forecasting/issues?q=is%3Aissue%20state%3Aopen%20label%3A%22good%20first%20issue%22)

pytorch-forecasting is built on [PyTorch](https://pytorch.org/) and [Lightning](https://lightning.ai/docs/pytorch/stable/). Fork [sktime/pytorch-forecasting](https://github.com/sktime/pytorch-forecasting), then:

```bash
git clone https://github.com/<your-username>/pytorch-forecasting.git
cd pytorch-forecasting
git remote add upstream https://github.com/sktime/pytorch-forecasting.git

uv venv .venv --python 3.12
source .venv/bin/activate
```

**On Linux and Windows, install the CPU version of PyTorch first.** The default PyTorch wheels there include CUDA and are several GB. You don't need a GPU for the sprint:

```bash
uv pip install torch --index-url https://download.pytorch.org/whl/cpu
```

On macOS, skip this step: the default wheels are small and support Apple Silicon. If you do want GPU support, pick the command for your machine on the [PyTorch install page](https://pytorch.org/get-started/locally/).

Then make the editable install and install the pre-commit hooks:

```bash
uv pip install -e ".[dev]"
pre-commit install
```

If you need the optional dependencies (for example `optuna` for tuning), use `uv pip install -e ".[all_extras,dev]"` instead.

Check the install and run a test file:

```bash
python -c "import torch, pytorch_forecasting; print(torch.__version__, pytorch_forecasting.__file__)"
python -m pytest tests/test_metrics.py -q
```

The `pytorch_forecasting` path must be inside your clone.

Pull requests go against the `main` branch of `sktime/pytorch-forecasting`. Start the PR title with a tag such as `[ENH]`, `[BUG]`, `[MNT]` or `[DOC]`, and link the related issue.

### pgmpy

Docs: [contribution guide](https://github.com/pgmpy/pgmpy/blob/dev/CONTRIBUTING.md) · [documentation](https://pgmpy.org/) · [examples](https://pgmpy.org/examples.html) · [good first issues](https://github.com/pgmpy/pgmpy/issues?q=is%3Aissue%20state%3Aopen%20label%3A%22Good%20First%20Issue%22)

pgmpy is a library for probabilistic graphical models and causal inference. Fork [pgmpy/pgmpy](https://github.com/pgmpy/pgmpy), then:

```bash
git clone https://github.com/<your-username>/pgmpy.git
cd pgmpy
git remote add upstream https://github.com/pgmpy/pgmpy.git

uv venv .venv --python 3.12
source .venv/bin/activate
uv pip install -e ".[tests]"
pre-commit install
```

- The `tests` extra brings `pytest` and `pre-commit`.
- Some features need optional dependencies, such as PyTorch or `matplotlib`. Install them with `uv pip install -e ".[tests,optional]"` if your work needs them. For a CPU-only PyTorch on Linux or Windows, install it first, as in the [pytorch-forecasting](#pytorch-forecasting) section.

Check the install and run a test folder:

```bash
python -c "import pgmpy; print(pgmpy.__version__, pgmpy.__file__)"
python -m pytest pgmpy/tests/test_models -q
```

**pgmpy works on the `dev` branch, not `main`.** Create your branch from `dev`, and open your pull request against `dev`:

```bash
git checkout dev
git pull upstream dev
git checkout -b <your-branch-name>
```

Comment on an issue before you start, so a maintainer can assign it to you. pgmpy also has an [AI usage policy](https://github.com/pgmpy/pgmpy/blob/dev/CONTRIBUTING.md#ai-usage-policy): if you use AI tools, say so in the PR template, and make sure you can explain every line of your change.

## Final requirements check

Before you start working on an issue, check that:

- [ ] `check_setup.py` passes in the environment of this repository (Step 1.4).
- [ ] The intro notebook opens in Jupyter Lab or VS Code, and Block 0 runs.
- [ ] You have a fork of the project you want to work on, cloned, with an `upstream` remote (`git remote -v` lists both `origin` and `upstream`).
- [ ] In the project environment, `check_setup.py` lists the project package as `editable install from <your clone>`. Run it with `python /path/to/sktime-polaris-onboarding-sprint-2026/check_setup.py` from the activated project environment.
- [ ] `pre-commit install` ran without errors.
- [ ] The test command from your project's section runs, and the tests pass.

If any of these fail, look at [Troubleshooting](#troubleshooting) below, or ask a mentor.

## Troubleshooting

- **`ModuleNotFoundError` in a notebook:** Jupyter is probably using a different Python environment than the one you installed the dependencies into. Select the right kernel, or register your environment as a kernel (see Step 1.3), and restart the kernel.
- **`ModuleNotFoundError` for a soft dependency** (for example *"This functionality requires package 'statsmodels'"*): the estimator wraps a package that is not installed. Install the package the error names into the active environment.
- **A changed file has no effect:** the project is probably not installed in editable mode, or another install of it shadows yours. Check the path with `python -c "import sktime; print(sktime.__file__)"` (or `pytorch_forecasting`, `pgmpy`). If it is not inside your clone, uninstall the package and repeat the editable install.
- **`zsh: no matches found: .[dev]`:** put the argument in quotes: `".[dev]"`.
- **Windows: activating the environment fails with "running scripts is disabled":** run `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` in PowerShell once, then try again.
- **`python3.12` (or `py -3.12`) not found:** install Python 3.12 with `uv python install 3.12`, or from [python.org](https://www.python.org/downloads/).
- **PyTorch downloads several GB:** you are getting the CUDA build. Install the CPU build first, as in the [pytorch-forecasting](#pytorch-forecasting) section.
- **`pre-commit` changed my files and the commit failed:** this is expected. The hooks fixed the formatting. Stage the changed files with `git add` and commit again.
- **The first `pre-commit` run is slow:** it downloads the hook environments once. Later runs are fast.
- **Slow network:** set up the environments before the sprint if you can. PyTorch and the developer dependencies are large downloads.

For more, see the troubleshooting notes in the [sktime installation guide](https://www.sktime.net/en/stable/installation.html).

## Getting help

- During the sprint, ask the mentors in the room. That is what they are there for.
- [sktime Discord](https://discord.com/invite/54ACzaFsn7) for sktime and pytorch-forecasting.
- [pgmpy Discord](https://discord.gg/DRkdKaumBs) for pgmpy.
- Comment on the GitHub issue you are working on if you have a question about it.

## About the projects

[sktime](https://www.sktime.net/) provides scikit-learn compatible tools for time series learning tasks such as forecasting, classification, regression, clustering, detection, and pipeline composition. [pytorch-forecasting](https://pytorch-forecasting.readthedocs.io/) provides deep learning models for time series forecasting, built on PyTorch and Lightning. [pgmpy](https://pgmpy.org/) is a library for causal and probabilistic reasoning with graphical models. All three are open source, community-driven, and supported by [GC.OS](https://gc-os-ai.github.io/).

Community links for sktime are on the [get involved page](https://www.sktime.net/en/stable/get_involved.html).

## Other sktime workshops and tutorials

Similar workshop and tutorial repositories, most recent first:

- [WeAreDevelopers Conference India 2026 - sktime workshop](https://github.com/sktime/wad-india-2026)
- [PyCon Ireland 2026 - sktime workshop](https://github.com/sktime/sktime-workshop-pycon-ireland-2026)
- [WeAreDevelopers World Congress Europe 2026 - sktime workshop](https://github.com/sktime/sktime-workshop-wearedevelopers-europe-2026)
- [Python Brasil 2025 - sktime workshop materials](https://github.com/sktime/python_brasil_2025)
- [PyCon Colombia 2025 - sktime workshop](https://github.com/sktime/sktime-workshop-pycon-colombia-2025)
- [HAICON Prologue Day 2025 - sktime tutorial materials](https://github.com/sktime/tutorial_haicon_prologue_day)
- [PyData Global 2024 - sktime tutorial](https://github.com/sktime/sktime-tutorial-pydata-global-2024)
- [ODSC Europe 2024 - sktime tutorial](https://github.com/sktime/sktime-tutorial-ODSC-Europe-2024)
- [PyCon PL 2024 - sktime workshop](https://github.com/sktime/sktime-workshop-pyconPL2024)
- [EuroSciPy 2024 - hierarchical and global forecasting, foundation models, extensions, and marketplace](https://github.com/sktime/sktime-tutorial-euroscipy2024)
- [SciPy 2024 - sktime workshop](https://github.com/sktime/sktime-workshop-scipy-2024)
- [PyData Global 2023 - general sktime introduction and new features](https://github.com/sktime/sktime-tutorial-pydata-global-2023)
- [PyData Amsterdam 2023 - probabilistic prediction, forecasting, and evaluation](https://github.com/sktime/sktime-tutorial-pydata-Amsterdam-2023)
- [PyData Prague 2023 - forecasting, advanced pipelines, and benchmarking](https://github.com/sktime/sktime-workshop-pydata-prague-2023)
- [EuroPython 2023 - general sktime introduction](https://github.com/sktime/sktime-tutorial-europython-2023)
- [ODSC Europe 2023 - forecasting, pipelines, and ML engineering](https://github.com/sktime/sktime-tutorial-ODSC-Europe-2023)
- [PyData London 2023 - time series classification, regression, distances, and kernels](https://github.com/sktime/sktime-tutorial-pydata-london-2023)
- [PyData Global 2022 - feature extraction, pipelines, and tuning](https://github.com/sktime/sktime-tutorial-pydata-global-2022)
- [PyData London 2022 - sktime workshop](https://github.com/sktime/sktime-workshop-pydata-london-2022)

## Contributing

Contributions to the sprint materials are welcome. If you find a problem, please open a GitHub issue or pull request in this repository. For contributions to the projects themselves, follow the guides linked in [Step 2](#step-2-set-up-for-contributing).
