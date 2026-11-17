"""Test ``swift_browser_ui.replicate`` module."""

import base64
import unittest
import unittest.mock

import tests.common.mockups
import swift_browser_ui.ui.api
import swift_browser_ui.ui.replicate


class ReplicateBucketTestClass(tests.common.mockups.APITestBase):
    """Test the bucket replication handler."""

    def setUp(self):
        """Set up mocks."""
        super().setUp()
        self.mock_request.match_info = {
            "project": "0123456789",
            "bucket": "dest-bucket",
        }
        self.mock_request.query = {
            "from_bucket": "source-bucket",
            "from_project": "1234567890",
            "project_name": "project_1",
            "from_project_name": "project_2",
        }

        self.mock_logger = unittest.mock.MagicMock()
        self.mock_vault_client = unittest.mock.MagicMock()
        self.mock_request.app = {
            "api_client": self.mock_client,
            "Log": self.mock_logger,
            swift_browser_ui.ui.api.VAULT_CLIENT: self.mock_vault_client,
        }

        self.ec2_creds_mock = unittest.mock.AsyncMock(
            return_value={
                "access": "test-access",
                "secret": "test-secret",
            }
        )
        self.patch_creds = unittest.mock.patch(
            "swift_browser_ui.ui.api._get_ec2_credentials", self.ec2_creds_mock
        )

        self.mock_s3_client = unittest.mock.MagicMock()
        self.mock_s3session = unittest.mock.MagicMock()
        self.mock_s3session.client.return_value.__aenter__.return_value = (
            self.mock_s3_client
        )
        self.s3session_mock = unittest.mock.MagicMock(return_value=self.mock_s3session)
        self.patch_s3session = unittest.mock.patch(
            "swift_browser_ui.ui.api.aioboto3.Session", self.s3session_mock
        )

        self.mock_replicator = unittest.mock.MagicMock()
        self.mock_replicator.create_destination_bucket = unittest.mock.AsyncMock()
        self.mock_replicator.replicate_objects = unittest.mock.MagicMock(
            return_value="test-coroutine"
        )
        self.replicator_mock = unittest.mock.MagicMock(return_value=self.mock_replicator)
        self.patch_replicator = unittest.mock.patch(
            "swift_browser_ui.ui.api.ObjectReplicator", self.replicator_mock
        )

        self.cors_mock = unittest.mock.AsyncMock()
        self.patch_cors = unittest.mock.patch(
            "swift_browser_ui.ui.api._update_bucket_cors", self.cors_mock
        )

        self.create_task_mock = unittest.mock.MagicMock()
        self.patch_create_task = unittest.mock.patch(
            "swift_browser_ui.ui.api.asyncio.create_task", self.create_task_mock
        )

        self.patch_s3_setd = unittest.mock.patch(
            "swift_browser_ui.ui.api.setd",
            {
                "s3api_endpoint": "https://test-s3-endpoint",
                "check_certificate": True,
            },
        )

    async def test_replicate_bucket(self):
        """Test bucket replication start."""
        with (
            self.p_get_sess,
            self.patch_creds,
            self.patch_s3session,
            self.patch_replicator,
            self.patch_cors,
            self.patch_create_task,
            self.patch_s3_setd,
        ):
            resp = await swift_browser_ui.ui.api.replicate_bucket(
                self.mock_request,
            )
        self.assertEqual(202, resp.status)
        self.assertEqual("Replication started", resp.text)
        self.ec2_creds_mock.assert_awaited_once()
        self.assertEqual(
            (self.mock_client, "0123456789"),
            self.ec2_creds_mock.await_args.args[1:],
        )
        self.replicator_mock.assert_called_once_with(
            self.mock_s3_client,
            self.mock_vault_client,
            "0123456789",
            "dest-bucket",
            "1234567890",
            "source-bucket",
            "project_1",
            "project_2",
        )
        self.mock_replicator.create_destination_bucket.assert_awaited_once()
        self.cors_mock.assert_awaited_once_with(
            self.mock_logger,
            self.mock_s3session,
            "dest-bucket",
        )
        self.create_task_mock.assert_called_once_with("test-coroutine")

    async def test_replicate_bucket_s3_client(self):
        """Test S3 client creation with ec2 credentials."""
        with (
            self.p_get_sess,
            self.patch_creds,
            self.patch_s3session,
            self.patch_replicator,
            self.patch_cors,
            self.patch_create_task,
            self.patch_s3_setd,
        ):
            await swift_browser_ui.ui.api.replicate_bucket(
                self.mock_request,
            )
        self.s3session_mock.assert_called_once_with(
            aws_access_key_id="test-access",
            aws_secret_access_key="test-secret",
        )
        self.mock_s3session.client.assert_called_once_with(
            "s3",
            region_name="us-east-1",
            endpoint_url="https://test-s3-endpoint",
            verify=True,
        )

    async def test_replicate_bucket_no_project_names(self):
        """Test bucket replication without project names."""
        del self.mock_request.query["project_name"]
        del self.mock_request.query["from_project_name"]
        with (
            self.p_get_sess,
            self.patch_creds,
            self.patch_s3session,
            self.patch_replicator,
            self.patch_cors,
            self.patch_create_task,
            self.patch_s3_setd,
        ):
            await swift_browser_ui.ui.api.replicate_bucket(
                self.mock_request,
            )
        self.assertEqual(
            ("", ""),
            self.replicator_mock.call_args.args[6:],
        )

    async def test_replicate_bucket_missing_query(self):
        """Test bucket replication with missing source bucket."""
        del self.mock_request.query["from_bucket"]
        with (
            self.p_get_sess,
            self.patch_creds,
            self.patch_create_task,
            self.assertRaises(KeyError),
        ):
            await swift_browser_ui.ui.api.replicate_bucket(
                self.mock_request,
            )
        self.ec2_creds_mock.assert_not_awaited()
        self.create_task_mock.assert_not_called()


class MockPaginator:
    """Mock an aioboto3 paginator yielding pre-defined pages."""

    def __init__(self, pages, fail=False):
        """Set up the pages to yield."""
        self.pages = pages
        self.fail = fail
        self.paginate_kwargs = None

    def paginate(self, **kwargs):
        """Return an async iterator over the pages."""
        self.paginate_kwargs = kwargs
        return self._iterate()

    async def _iterate(self):
        """Yield the pages, optionally failing afterwards."""
        for page in self.pages:
            yield page
        if self.fail:
            raise RuntimeError("test-pagination-failure")


class ReplicateObjectsTestClass(unittest.IsolatedAsyncioTestCase):
    """Test bucket object replication."""

    def setUp(self):
        """Set up mocks."""
        self.mock_s3client = unittest.mock.MagicMock()
        self.mock_s3client.copy_object = unittest.mock.AsyncMock()
        self.mock_s3client.create_multipart_upload = unittest.mock.AsyncMock(
            return_value={"UploadId": "test-upload-id"}
        )
        self.mock_s3client.upload_part_copy = unittest.mock.AsyncMock(
            side_effect=[
                {"CopyPartResult": {"ETag": f"test-etag-{i}"}} for i in range(1, 4)
            ]
        )
        self.mock_s3client.complete_multipart_upload = unittest.mock.AsyncMock()
        self.mock_s3client.abort_multipart_upload = unittest.mock.AsyncMock()

        self.mock_paginator = MockPaginator(
            [
                {
                    "Contents": [
                        {"Key": "test-object-1", "Size": 10},
                        {"Key": "test-object-2", "Size": 20},
                    ]
                },
                {},
            ]
        )
        self.mock_s3client.get_paginator.return_value = self.mock_paginator

        self.test_pubkey = b"test-public-key"
        self.mock_vault = unittest.mock.MagicMock()
        self.mock_vault.get_public_key = unittest.mock.AsyncMock(
            return_value=base64.urlsafe_b64encode(self.test_pubkey).decode()
        )
        self.mock_vault.put_whitelist_key = unittest.mock.AsyncMock()
        self.mock_vault.remove_whitelist_key = unittest.mock.AsyncMock()
        self.mock_vault.get_header = unittest.mock.AsyncMock(return_value="test-header")
        self.mock_vault.put_header = unittest.mock.AsyncMock()

        self.replicator = swift_browser_ui.ui.replicate.ObjectReplicator(
            self.mock_s3client,
            self.mock_vault,
            "0123456789",
            "dest-bucket",
            "1234567890",
            "source-bucket",
        )

        self.replicator_encrypted = swift_browser_ui.ui.replicate.ObjectReplicator(
            self.mock_s3client,
            self.mock_vault,
            "0123456789",
            "dest-bucket",
            "1234567890",
            "source-bucket",
            "project_1",
            "project_2",
        )

    async def test_replicate_objects(self):
        """Test replicating small objects across pages."""
        await self.replicator.replicate_objects()
        self.mock_s3client.get_paginator.assert_called_once_with("list_objects_v2")
        self.assertEqual(
            {"Bucket": "source-bucket"},
            self.mock_paginator.paginate_kwargs,
        )
        self.mock_s3client.copy_object.assert_has_awaits(
            [
                unittest.mock.call(
                    CopySource={"Bucket": "source-bucket", "Key": "test-object-1"},
                    Bucket="dest-bucket",
                    Key="test-object-1",
                ),
                unittest.mock.call(
                    CopySource={"Bucket": "source-bucket", "Key": "test-object-2"},
                    Bucket="dest-bucket",
                    Key="test-object-2",
                ),
            ]
        )
        self.assertEqual(2, self.mock_s3client.copy_object.await_count)
        self.mock_s3client.create_multipart_upload.assert_not_awaited()
        # Without a project name no keys or headers are touched
        self.mock_vault.get_public_key.assert_not_awaited()
        self.mock_vault.put_whitelist_key.assert_not_awaited()
        self.mock_vault.get_header.assert_not_awaited()
        self.mock_vault.remove_whitelist_key.assert_not_awaited()

    async def test_replicate_objects_empty_bucket(self):
        """Test replicating a bucket with no objects."""
        self.mock_paginator.pages = [{}]
        await self.replicator.replicate_objects()
        self.mock_s3client.copy_object.assert_not_awaited()
        self.mock_s3client.create_multipart_upload.assert_not_awaited()

    async def test_replicate_objects_single_copy(self):
        """Test that an object exactly at the single copy limit is not split."""
        self.mock_paginator.pages = [
            {
                "Contents": [
                    {
                        "Key": "test-object",
                        "Size": swift_browser_ui.ui.replicate.SINGLE_COPY_SIZE,
                    }
                ]
            }
        ]
        await self.replicator.replicate_objects()
        self.mock_s3client.copy_object.assert_awaited_once()
        self.mock_s3client.create_multipart_upload.assert_not_awaited()

    async def test_replicate_objects_multipart(self):
        """Test replicating an object with a multipart copy."""
        part_size = swift_browser_ui.ui.replicate.DEFAULT_PART_SIZE
        size = 2 * part_size + 100
        self.mock_paginator.pages = [
            {"Contents": [{"Key": "test-multipart-object", "Size": size}]}
        ]
        await self.replicator.replicate_objects()
        self.mock_s3client.copy_object.assert_not_awaited()
        self.mock_s3client.create_multipart_upload.assert_awaited_once_with(
            Bucket="dest-bucket", Key="test-multipart-object"
        )
        self.assertEqual(
            [
                f"bytes=0-{part_size - 1}",
                f"bytes={part_size}-{2 * part_size - 1}",
                f"bytes={2 * part_size}-{size - 1}",
            ],
            [
                c.kwargs["CopySourceRange"]
                for c in self.mock_s3client.upload_part_copy.await_args_list
            ],
        )
        self.mock_s3client.complete_multipart_upload.assert_awaited_once_with(
            Bucket="dest-bucket",
            Key="test-multipart-object",
            UploadId="test-upload-id",
            MultipartUpload={
                "Parts": [
                    {"ETag": "test-etag-1", "PartNumber": 1},
                    {"ETag": "test-etag-2", "PartNumber": 2},
                    {"ETag": "test-etag-3", "PartNumber": 3},
                ]
            },
        )
        self.mock_s3client.abort_multipart_upload.assert_not_awaited()

    async def test_replicate_objects_multipart_fail(self):
        """Test aborting a failed multipart copy."""
        self.mock_s3client.upload_part_copy.side_effect = RuntimeError
        self.mock_paginator.pages = [
            {
                "Contents": [
                    {
                        "Key": "test-multipart-object",
                        "Size": swift_browser_ui.ui.replicate.SINGLE_COPY_SIZE + 1,
                    },
                    {"Key": "test-object", "Size": 10},
                ]
            }
        ]
        with self.assertLogs(swift_browser_ui.ui.replicate.LOGGER, level="ERROR"):
            await self.replicator.replicate_objects()
        self.mock_s3client.abort_multipart_upload.assert_awaited_once_with(
            Bucket="dest-bucket",
            Key="test-multipart-object",
            UploadId="test-upload-id",
        )
        self.mock_s3client.complete_multipart_upload.assert_not_awaited()
        # Replication continues with the next object
        self.mock_s3client.copy_object.assert_awaited_once()

    async def test_replicate_objects_copy_fail(self):
        """Test that a failed copy is logged and replication continues."""
        self.mock_s3client.copy_object.side_effect = [RuntimeError, None]
        with self.assertLogs(swift_browser_ui.ui.replicate.LOGGER, level="ERROR") as logs:
            await self.replicator.replicate_objects()
        self.assertIn("Failed to copy test-object-1", logs.output[0])
        self.assertEqual(2, self.mock_s3client.copy_object.await_count)

    async def test_replicate_objects_encrypted(self):
        """Test replicating encrypted objects and their headers."""
        self.mock_paginator.pages = [
            {
                "Contents": [
                    {"Key": "test-object.c4gh", "Size": 10},
                    {"Key": "test-object-plain", "Size": 10},
                ]
            }
        ]
        key_name = self.replicator_encrypted._key_name
        await self.replicator_encrypted.replicate_objects()
        self.mock_vault.get_public_key.assert_awaited_once_with("project_1")
        self.mock_vault.put_whitelist_key.assert_awaited_once_with(
            "project_1",
            "crypt4gh",
            self.test_pubkey,
            key_name=key_name,
        )
        self.mock_vault.get_header.assert_awaited_once_with(
            "project_1",
            "source-bucket",
            "test-object.c4gh",
            owner="project_2",
            key_name=key_name,
        )
        self.mock_vault.put_header.assert_awaited_once_with(
            "project_1",
            "dest-bucket",
            "test-object.c4gh",
            "test-header",
        )
        self.mock_vault.remove_whitelist_key.assert_awaited_once_with(
            "project_1", key_name=key_name
        )

    async def test_replicate_objects_listing_fail(self):
        """Test that the whitelisted key is removed when listing fails."""
        self.mock_paginator.fail = True
        with self.assertRaises(RuntimeError):
            await self.replicator_encrypted.replicate_objects()
        self.mock_vault.put_whitelist_key.assert_awaited_once()
        self.mock_vault.remove_whitelist_key.assert_awaited_once_with(
            "project_1",
            key_name=self.replicator_encrypted._key_name,
        )
