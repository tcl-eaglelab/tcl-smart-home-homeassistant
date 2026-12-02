# Changelog

## Unreleased

- Extract the cloud HTTP client into `packages/tcl-iot-cloud` and depend on `tcl-iot-cloud==0.1.0` from `manifest.json` for Core readiness

## 1.1.0

- Expand reviewed air-conditioner capability profiles from live TSL (+29 productKeys)
- Restore and update unit tests (`tests/`, `requirements-test.txt`, `pytest.ini`) and add CI pytest workflow
- Track Bronze quality-scale progress in `quality_scale.yaml` and set `manifest.json` `quality_scale: bronze`
- Use native climate temperature attributes; clarify install/removal, known limitations, and development docs in README

## 1.0.1

- Document mainland-China vs overseas application credentials and ship the public CN OAuth client by default
- Stop requiring unused `overseas_client_secret`; overseas refresh uses `clientId` + `refreshToken` + `username` only
- Keep optional `domestic_app_secret` YAML override for mainland China

## 1.0.0

Home Assistant custom integration for TCL accounts in mainland China and overseas regions.

- One domain, `tcl_smart_home`, with country-based account and IoT routing
- QR authorization, model-driven entities, and reviewed capability controls
- Application secrets stay in local Home Assistant configuration
