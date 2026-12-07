"""Common resources for swift-upload-runner."""

import logging
import os

LOGGER = logging.getLogger(__name__)
LOGGER.setLevel(os.environ.get("LOG_LEVEL", "INFO"))

VAULT_CLIENT = "vault_client"
