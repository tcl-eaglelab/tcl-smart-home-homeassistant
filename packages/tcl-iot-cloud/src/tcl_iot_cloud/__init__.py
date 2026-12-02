"""TCL IoT cloud client for account and OpenClaw device APIs."""

from .api import TCLApi, create_api
from .api_common import (
    TCLApiError,
    TCLAuthError,
    TCLConnectionError,
    safe_qr_url,
)
from .routing import CountryRoute, country_options, get_country_route

__all__ = [
    "CountryRoute",
    "TCLApi",
    "TCLApiError",
    "TCLAuthError",
    "TCLConnectionError",
    "country_options",
    "create_api",
    "get_country_route",
    "safe_qr_url",
]

__version__ = "0.1.0"
