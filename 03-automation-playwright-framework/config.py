"""Central configuration. Every value can be overridden by environment variable,
so the same suite runs locally, in CI, and against another environment
without code changes. Defaults target the public SauceDemo demo store."""
import os
from urllib.parse import urlparse


class Config:
    BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")
    USERNAME = os.getenv("SAUCE_USERNAME", "standard_user")
    PASSWORD = os.getenv("SAUCE_PASSWORD", "secret_sauce")
    LOCKED_USERNAME = os.getenv("SAUCE_LOCKED_USERNAME", "locked_out_user")
    HEADLESS = os.getenv("HEADLESS", "true").lower() != "false"
    BROWSER = os.getenv("BROWSER", "chromium")  # chromium | firefox | webkit
    # Optional: path to a system Chrome/Chromium binary. When set, Playwright
    # uses it instead of its bundled download (useful on locked-down machines).
    EXECUTABLE_PATH = os.getenv("EXECUTABLE_PATH") or None
    DEFAULT_TIMEOUT_MS = int(os.getenv("DEFAULT_TIMEOUT_MS", "10000"))


def proxy_settings():
    """Return Playwright proxy dict from HTTPS_PROXY env, or None.

    Corporate/CI networks often require a proxy; reading it from the
    environment keeps the suite portable without hard-coding credentials.
    """
    raw = os.getenv("HTTPS_PROXY") or os.getenv("https_proxy")
    if not raw:
        return None
    parsed = urlparse(raw)
    if not parsed.hostname:
        return None
    settings = {"server": f"{parsed.scheme}://{parsed.hostname}:{parsed.port}",
                "bypass": "localhost,127.0.0.1"}
    if parsed.username:
        settings["username"] = parsed.username
    if parsed.password:
        settings["password"] = parsed.password
    return settings
