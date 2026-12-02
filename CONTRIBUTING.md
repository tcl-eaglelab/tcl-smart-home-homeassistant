# Contributing

## Before opening an issue

- Confirm the issue still occurs after restarting Home Assistant.
- Include the selected country/region and Home Assistant version.
- Remove credentials, QR codes, tokens, and personal device identifiers.
- Attach redacted diagnostics when possible.

## Local tests

```bash
python3.14 -m venv .venv-test
.venv-test/bin/python -m pip install -r requirements-test.txt
.venv-test/bin/python -m pytest
```

`requirements-test.txt` installs the editable cloud client from `packages/tcl-iot-cloud`.
Runtime Home Assistant also needs that package on `PYTHONPATH` or installed into the HA venv until it is published to PyPI.

Config-flow and capability/security coverage live under `tests/`. Keep new behavior covered when you change authorization, routing, or `capability_profiles.json`.

Quality-scale progress for this custom repository is in `custom_components/tcl_smart_home/quality_scale.yaml`.

## Pull requests

- Keep changes focused.
- Do not commit Home Assistant `.storage` files or access tokens.
- Update `README.md` / `README_zh-CN.md` and `CHANGELOG.md` for user-visible changes.
- Run `pytest` locally and mention how the change was tested in Home Assistant when relevant.
- Do not include QR images, tokens, device master keys, or unredacted logs.
