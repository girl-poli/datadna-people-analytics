# People Intelligence Platform — V0.6.40

DataDNA December 2026 challenge — Wealdmere Group People Analytics. Synthetic data, fictional employer. The platform connects executive findings with recruitment, employee experience, retention, individual development and workforce planning.

## Run locally (Windows)

From the project root, run `python -m backend.api.server` and open http://127.0.0.1:8000. Alternatively open `frontend/index.html` directly. `delivery/index.html` is a self-contained offline snapshot. No external API, authentication or credentials are required. The local server is not a production deployment.

## Workspaces

- Executive Overview: key findings, policy summary, direct links and 2027 priorities.
- Talent Acquisition: sourcing, hiring process, outcomes, investment and business partnership.
- Employee Experience: workforce, fair pay, development, survey and absence, leadership and collective retention scenarios.
- Talent Retention: turnover, reasons, reset effectiveness and financial estimates.
- Employee 360°: synthetic employee histories and local-only development notes; no individual survey linkage or attrition risk scoring.
- Workforce Planning: shared staffing, budget and investment scenarios for 2027.

## Rebuild and test

Install `requirements.txt` to rebuild datasets with `python -m pip install -r requirements.txt`. Original CSVs belong in `data/raw/`. Run `python backend/services/build_data.py`, `python backend/services/build_experience.py`, `python backend/services/build_attrition.py`, `python backend/services/build_employee360.py` and `python backend/services/build_planning.py` as appropriate. The standalone HTML is a release snapshot, not rebuilt automatically by those commands. Run `python -m unittest discover -s tests -v` and `node tests/test_release_v0640.js` for Python checks and JavaScript rendering/model smoke tests (Node.js required for the latter).

## Method and limitations

See `docs/METHODOLOGY_V0640.md` for the audit corrections, definitions and financial assumptions. Original challenge instructions and dictionary are in `CHALLENGE_BRIEF.md` and `docs/DATA_DICTIONARY.md`. All forecasts are conditional scenarios, not measured financial results. The platform uses synthetic data only; no real employee or employer is represented. The survey is anonymous, and small groups are suppressed in displayed survey results. Do not infer personal sentiment or causality from collective data. The demonstration does not implement production security, authentication or access controls.

## Source and repository

Synthetic data, DataDNA December 2026 challenge. Dataset licence CC BY 4.0 according to the original dataset documentation. Keep credentials, local virtual environments and Git internals out of release archives. Review repository data exclusions when rebuilding or publishing.
