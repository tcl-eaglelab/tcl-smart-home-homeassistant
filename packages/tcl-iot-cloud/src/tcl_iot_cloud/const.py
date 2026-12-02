"""Cloud client constants (no Home Assistant domain/config keys)."""

# Domestic TCL account and IoT endpoints. Selected when the account country is CN.
DOMESTIC_AUTH_URL = "https://cn.account.tcl.com"
DOMESTIC_IOT_URL = "https://io.zx.tcljd.com"
DOMESTIC_APP_ID = "23301773132314850"
# Public OAuth client credential for the mainland-China QR/token-refresh client.
# Same value as tcl-smart-home-cli; it only starts authorization and cannot access
# user data without the account owner scanning the QR code.
DOMESTIC_APP_SECRET = (
    "504a9b7062c85d7444e2e60a5cf70775769d14c2eda70cef263719d254359b18"
)
DOMESTIC_TENANT_ID = "tcl"
DOMESTIC_STORE_UUID = "OPENCLAW"

OVERSEAS_CLIENT_ID = "52109545"
QR_CODE_SIZE = "400"

TOKEN_REFRESH_WINDOW_MS = 300_000
HTTP_TIMEOUT = 30
MAX_CONCURRENT_REQUESTS = 4

APP_VERSION = "7.4.2"
THOME_VERSION = "7.1.0"
PLATFORM = "ios"
LANGUAGE = "en"
