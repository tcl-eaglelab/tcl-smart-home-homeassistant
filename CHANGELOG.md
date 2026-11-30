# Changelog

## 1.0.1

- Document mainland-China vs overseas application credentials and ship the public CN OAuth client by default
- Stop requiring unused `overseas_client_secret`; overseas refresh uses `clientId` + `refreshToken` + `username` only
- Keep optional `domestic_app_secret` YAML override for mainland China

## 1.0.0

Home Assistant custom integration for TCL accounts in mainland China and overseas regions.

- One domain, `tcl_smart_home`, with country-based account and IoT routing
- QR authorization, model-driven entities, and reviewed capability controls
- Application secrets stay in local Home Assistant configuration
