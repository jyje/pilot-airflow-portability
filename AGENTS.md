# Agent instructions

Never use em dashes. Use hyphens or colons.

Read the [pilot-workflow skill](.claude/skills/pilot-workflow/SKILL.md) and
[PLAN.md](PLAN.md) before changing the pilot.

- Use Python 3.13 and run uv commands from `src/`. Run the
  [Python checks](.claude/skills/python-lint/SKILL.md) for Python changes.
- Keep engine definitions in `src/engines/<engine>/` and engine API clients in
  `src/pilot_kit/`. Keep experiment entry points in `src/scripts/` and
  comparative notebooks in `src/notebooks/`.
- `src/dags/portability.py` is a copy for the cluster's Airflow git-sync. Edit
  `src/engines/airflow/portability.py` and copy it over.
- Keep deployment files for local Compose, kind, and multi-node Kubernetes in
  `deploy/`. Use the same workload images across engines and environments.
- Keep engine-specific guides and results in `docs/<engine>/`.
- Write code and documentation in English by default. Update Korean README and
  guide twins alongside the English source. Use the
  [centered README skill](.claude/skills/centered-readme/SKILL.md).
- Keep credentials out of code, logs, notebook outputs, and commits.
- Follow the [commit skill](.claude/skills/git-commit-helper/SKILL.md) when
  creating commits with the user's approval.
