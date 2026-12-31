# Dev Tools

Useful free/open-source tools for developers.

## In this folder (real files)
- [Git Quick Commands](./Git-Quick-Commands.md) - basic Git workflow.
- [precommit_secrets_check.py](./precommit_secrets_check.py) - local pre-commit secrets scanner (defensive).
- [markdown_toc.py](./markdown_toc.py) - generate/insert Markdown TOC for docs.
- [port_check.py](./port_check.py) - quick TCP port check for local/dev service debugging.
- [env_template_check.py](./env_template_check.py) - compare `.env.example` vs `.env` keys (no secret values printed); useful in CI.

## Tools
- VS Code - https://code.visualstudio.com/
- Git - https://git-scm.com/
- GitHub CLI (`gh`, official/open source) - https://cli.github.com/
- Docker - https://www.docker.com/
- Podman (open-source container engine) - https://podman.io/
- Postman (free tier) - https://www.postman.com/
- Insomnia - https://insomnia.rest/
- jq (JSON CLI) - https://jqlang.github.io/jq/
- ripgrep - https://github.com/BurntSushi/ripgrep
- VSCodium (open-source VS Code builds) - https://vscodium.com/

## 2026 note (checked)
- For Python projects, **uv** (Astral) is a fast open-source package/project manager: https://github.com/astral-sh/uv
- For API testing in Git, **Bruno** stores collections as plain files (open source): https://www.usebruno.com/

## Python packaging (official/free)
- Python Packaging User Guide - https://packaging.python.org/
- Writing `pyproject.toml` (official guide) - https://packaging.python.org/en/latest/guides/writing-pyproject-toml/
- `pyproject.toml` specification - https://packaging.python.org/en/latest/specifications/pyproject-toml/
- pip docs (official) - https://pip.pypa.io/en/stable/

## Workflow tip
Before trusting a tool in investigations or CI, test it on sample data and note the version. Reproducible tooling = reproducible results.
For day-to-day SOC/dev work, keep a small "known-good" CLI set (`gh`, `jq`, `rg`) and verify outputs on sample data before using them in an incident timeline.
