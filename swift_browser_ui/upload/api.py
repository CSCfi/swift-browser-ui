"""API handlers for swift-upload-runner."""

import base64
import logging
import os
import time

import aiohttp.web

from swift_browser_ui.common.vault_client import VaultClient
from swift_browser_ui.upload.common import VAULT_CLIENT

LOGGER = logging.getLogger(__name__)
LOGGER.setLevel(os.environ.get("LOG_LEVEL", "INFO"))


async def handle_object_header_options(
    _: aiohttp.web.Request,
) -> aiohttp.web.Response:
    """Handle options for uploading an encrypted object."""
    resp = aiohttp.web.Response(
        headers={
            "Access-Control-Allow-Methods": "GET, PUT, OPTIONS",
            "Access-Control-Max-Age": "84600",
            "Access-Control-Allow-Headers": "Content-Type",
        }
    )
    return resp


async def handle_whitelist_options(
    _: aiohttp.web.Request,
) -> aiohttp.web.Response:
    """Handle options for editing project whitelist."""
    resp = aiohttp.web.Response(
        headers={
            "Access-Control-Allow-Methods": "GET, PUT, DELETE, OPTIONS",
            "Access-Control-Max-Age": "84600",
            "Access-Control-Allow-Headers": "Content-Type",
        }
    )
    return resp


async def handle_health_check(request: aiohttp.web.Request) -> aiohttp.web.Response:
    """Answer a service health check for the upload runner and vault client."""
    start_time = time.time()
    vault_client: VaultClient = request.app[VAULT_CLIENT]
    try:
        vault_status = await vault_client.get_sys_health()
    except Exception:
        vault_status = "Error"
    end_time = time.time()

    return aiohttp.web.json_response(
        {
            "upload-runner": {"status": "Ok"},
            "vault-instance": {"status": vault_status},
            "start-time": start_time,
            "end-time": end_time,
        }
    )


async def handle_project_key(request: aiohttp.web.Request) -> aiohttp.web.Response:
    """Answer project specific encryption keys."""
    vault_client: VaultClient = request.app[VAULT_CLIENT]
    project = request.match_info["project"]
    # Skip creating public keys for x-project access
    owner_exists = "for" in request.query
    if owner_exists:
        project = request.query["for"]
    public_key = await vault_client.get_public_key(project, skip_create=owner_exists)

    return aiohttp.web.Response(
        text=public_key,
    )


async def handle_put_object_header(request: aiohttp.web.Request) -> aiohttp.web.Response:
    """PUT the header of an object."""
    vault_client: VaultClient = request.app[VAULT_CLIENT]
    project = request.match_info["project"]
    container = request.match_info["container"]
    obj = request.match_info["object_name"]

    header = await request.read()
    b64_header = base64.standard_b64encode(header).decode("ascii")

    owner = ""
    if "owner" in request.query:
        owner = request.query["owner"]

    await vault_client.put_header(project, container, obj, b64_header, owner)

    return aiohttp.web.HTTPNoContent()


async def handle_get_object_header(request: aiohttp.web.Request) -> aiohttp.web.Response:
    """GET the header for an object."""
    vault_client: VaultClient = request.app[VAULT_CLIENT]
    project = request.match_info["project"]
    container = request.match_info["container"]
    obj = request.match_info["object_name"]
    owner = ""
    if "owner" in request.query:
        owner = request.query["owner"]
    key_name = ""
    if "key_name" in request.query:
        key_name = request.query["key_name"]

    header = await vault_client.get_header(project, container, obj, owner, key_name)

    return aiohttp.web.Response(
        text=header,
    )


async def handle_project_whitelist(request: aiohttp.web.Request) -> aiohttp.web.Response:
    """Whitelist a project's public key."""
    vault_client: VaultClient = request.app[VAULT_CLIENT]
    project = request.match_info["project"]
    flavor = request.query.get("flavor", "crypt4gh")
    key_name = ""
    if "key_name" in request.query:
        key_name = request.query["key_name"]

    public_key = await request.read()

    await vault_client.put_whitelist_key(project, flavor, public_key, key_name)

    return aiohttp.web.HTTPNoContent()


async def handle_delete_project_whitelist(
    request: aiohttp.web.Request,
) -> aiohttp.web.Response:
    """Delete the project's whitelisted key."""
    vault_client: VaultClient = request.app[VAULT_CLIENT]
    project = request.match_info["project"]
    key_name = ""
    if "key_name" in request.query:
        key_name = request.query["key_name"]

    await vault_client.remove_whitelist_key(project, key_name)

    return aiohttp.web.HTTPNoContent()


async def handle_batch_add_sharing_whitelist(
    request: aiohttp.web.Request,
) -> aiohttp.web.Response:
    """Add projects in sharing whitelist in batch."""
    vault_client: VaultClient = request.app[VAULT_CLIENT]
    project = request.match_info["project"]
    container = request.match_info["container"]

    receivers = await request.json()

    for receiver in receivers:
        await vault_client.put_project_whitelist(
            project,
            receiver["name"],
            container,
            receiver["id"],
        )

    return aiohttp.web.HTTPNoContent()


async def handle_batch_remove_sharing_whitelist(
    request: aiohttp.web.Request,
) -> aiohttp.web.Response:
    """Remove projects from sharing whitelist in batch."""
    vault_client: VaultClient = request.app[VAULT_CLIENT]
    project = request.match_info["project"]
    container = request.match_info["container"]

    receivers = await request.json()

    for receiver in receivers:
        await vault_client.remove_project_whitelist(
            project,
            receiver,
            container,
        )

    return aiohttp.web.HTTPNoContent()


async def handle_check_sharing_whitelist(
    request: aiohttp.web.Request,
) -> aiohttp.web.Response:
    """Check if a project is in the sharing whitelist."""
    vault_client: VaultClient = request.app[VAULT_CLIENT]
    project = request.match_info["project"]
    container = request.match_info["container"]
    receiver = request.match_info["receiver"]

    resp = await vault_client.get_project_whitelist(project, receiver, container)

    if resp is not None:
        return aiohttp.web.json_response(resp)
    return aiohttp.web.HTTPNoContent()
