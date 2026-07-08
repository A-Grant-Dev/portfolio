# Project Constraints

## Tech Stack & Conventions
- Core Stack: Python (Latest Stable Version), Django (Latest Long-Term Support/Stable)
- Coding Style: Clean PEP 8 formatting, strict type-hinting, thin views, fat models, modular app structures.
- Design Principles: DRY, KISS, highly dynamic, scalable, future-proof.

## Development Workflows
- Environment: Python Virtual Environment (`venv` or `poetry`)
- Build/Run Command: `python manage.py runserver` or `python main.py`
- Test Execution: `python manage.py test` or `pytest`

## AI Guardrails & Documentation
- Rely strictly on the low-overhead 256-token syntax map for dependency structural paths.
- Alterations or configuration injections must instantly propagate to README.md.
- Ensure unneeded dependencies, virtual folders, local db instances, or environment flags are appended to .gitignore.
