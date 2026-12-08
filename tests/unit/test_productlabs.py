import io
import json
import unittest
from unittest.mock import Mock
from urllib.error import HTTPError
from src.productlabs import submit_issue, NoRedirect


class ProductLabsTests(unittest.TestCase):
    def args(self):
        return dict(product_id="11111111-1111-1111-1111-111111111111", api_key="test-only",
                    title="Synthetic feature", description="Explicit text")

    def test_minimal_payload_and_headers(self):
        client = Mock()
        client.open.return_value = io.BytesIO(b'{"id":"item-1"}')
        self.assertEqual(submit_issue(**self.args(), opener=client), "item-1")
        request = client.open.call_args.args[0]
        self.assertEqual(set(json.loads(request.data)), {"title", "description", "severity", "category"})
        self.assertEqual(request.get_header("X-api-key"), "test-only")
        self.assertEqual(request.get_header("X-product-id"), self.args()["product_id"])

    def test_errors_are_sanitized_and_not_retried(self):
        client = Mock()
        client.open.side_effect = HTTPError("https://example.invalid", 401, "private body", {}, None)
        with self.assertRaisesRegex(RuntimeError, "could not be confirmed") as error:
            submit_issue(**self.args(), opener=client)
        self.assertNotIn("private body", str(error.exception))
        self.assertEqual(client.open.call_count, 1)

    def test_redirects_disabled(self):
        self.assertIsNone(NoRedirect().redirect_request(None, None, 302, "", {}, "https://example.invalid"))

    def test_missing_id_is_not_confirmed(self):
        client = Mock()
        client.open.return_value = io.BytesIO(b'{}')
        with self.assertRaises(RuntimeError):
            submit_issue(**self.args(), opener=client)

    def test_live_api_envelope(self):
        client = Mock()
        client.open.return_value = io.BytesIO(b'{"data":{"uuid":"remote-item"}}')
        self.assertEqual(submit_issue(**self.args(), opener=client), "remote-item")
