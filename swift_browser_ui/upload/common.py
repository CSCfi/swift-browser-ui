"""Common resources for swift-upload-runner."""

import logging
import os

import aiohttp.web

LOGGER = logging.getLogger(__name__)
LOGGER.setLevel(os.environ.get("LOG_LEVEL", "INFO"))

VAULT_CLIENT = "vault_client"


def get_session_id(request: aiohttp.web.Request) -> str:
    """Return the session id from request."""
    try:
        return request.cookies["RUNNER_SESSION_ID"]
    except KeyError:
        try:
            return request.query["session"]
        except KeyError:
            raise aiohttp.web.HTTPUnauthorized(reason="Missing runner session ID")
