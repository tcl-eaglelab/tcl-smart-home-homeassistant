# tcl-iot-cloud

Async Python client for TCL Smart Home account-center and IoT OpenClaw APIs.

Used by the Home Assistant `tcl_smart_home` integration. No Home Assistant
dependency — pass an `aiohttp.ClientSession`.

## Install

```bash
pip install tcl-iot-cloud
```

Editable (from this monorepo):

```bash
pip install -e packages/tcl-iot-cloud
```

## Usage

```python
from tcl_iot_cloud import create_api, get_country_route

route = get_country_route("CN")
api = create_api(session, route, application_secret="...")
devices = await api.async_list_devices()
```

Capability profiles and Home Assistant entity mapping stay in the integration,
not in this library.
