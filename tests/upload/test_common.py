"""Unit tests for swift_browser_ui.upload.common module."""

import unittest

import aiohttp

import swift_browser_ui.upload.common

import tests.common.mockups


class CommonTestClass(unittest.IsolatedAsyncioTestCase):
    """Test class for testing swift_browser_ui.upload.common functions."""

    def setUp(self):
        super().setUp()

    async def test_get_session_id(self):
        """Test get_session_id function."""
        req = tests.common.mockups.Mock_Request()

        # Test fetching when session id is not present
        with self.assertRaises(aiohttp.web.HTTPUnauthorized):
            swift_browser_ui.upload.common.get_session_id(req)

        # Test fetching when session id is in query string
        req.set_query(
            {
                "session": "test_session_query",
            }
        )
        self.assertEqual(
            "test_session_query", swift_browser_ui.upload.common.get_session_id(req)
        )

        # Test fetching when session id is in cookies
        req.set_cookies({"RUNNER_SESSION_ID": "test_session_cookie"})
        self.assertEqual(
            "test_session_cookie", swift_browser_ui.upload.common.get_session_id(req)
        )
