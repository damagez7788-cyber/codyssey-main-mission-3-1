"""실제 키, 네트워크, 외부 과금 없이 응답 기록 방식을 검사한다."""

import contextlib
import io
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

import call_ai


class TestClient(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "reply.txt"
        self.argv = ["call_ai.py", "--provider", "gemini", "--model", "sample",
                     "--out", str(self.path)]
        self.key = "offline-test-value"

    def run_client(self, payload=b"{}", status=200, key=None, version=None):
        out = io.StringIO()
        with patch.dict(os.environ, {"AI_API_KEY": self.key if key is None else key}), \
                patch.object(sys, "argv", self.argv), \
                patch.object(sys, "version_info", version or sys.version_info), \
                patch("call_ai.request.build_opener") as opener, \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            send = opener.return_value.open
            if status == 200:
                response = io.BytesIO(payload)
                response.status = status
                send.return_value = response
            else:
                send.side_effect = HTTPError("https://example.invalid", status, "test",
                                             {}, io.BytesIO(payload))
            try:
                result = call_ai.main()
            except SystemExit as exc:
                result = exc.code
            self.assertNotIn(self.key, out.getvalue())
            return result, send

    def test_python_39_stops_before_request(self):
        result, send = self.run_client(version=(3, 9))
        self.assertEqual(result, 2)
        send.assert_not_called()

    def test_missing_key(self):
        result, send = self.run_client(key="")
        self.assertEqual(result, 2)
        send.assert_not_called()

    def test_preserves_json_and_redacts_key(self):
        body = '{"text":"정상","echo":"' + self.key + '","usageMetadata":{"totalTokenCount":33}}'
        result, send = self.run_client(body.encode())
        self.assertEqual(result, 0)
        send.assert_called_once()
        self.assertEqual(self.path.read_text(encoding="utf-8"),
                         "HTTP_STATUS=200\n" + body.replace(self.key, "[REDACTED]"))
        self.assertNotIn(self.key, send.call_args.args[0].full_url)
        if os.name == "posix":
            self.assertEqual(self.path.stat().st_mode & 0o077, 0)

    def test_http_failure(self):
        result, _ = self.run_client(self.key.encode(), 401)
        self.assertEqual(result, 1)
        self.assertEqual(self.path.read_text(encoding="utf-8"), "HTTP_STATUS=401\n[REDACTED]")

    def test_existing_file(self):
        self.path.write_bytes(b"keep")
        result, send = self.run_client()
        self.assertEqual(result, 2)
        send.assert_not_called()
        self.assertEqual(self.path.read_bytes(), b"keep")

    def test_oversized_response_does_not_leave_partial_record(self):
        result, _ = self.run_client(b"x" * 262145)
        self.assertEqual(result, 1)
        self.assertFalse(self.path.exists())
