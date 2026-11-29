"""Startup diagnostics and failure handling, separate from a real broker check."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from masar import kafka_local as kafka


class KafkaStartupTests(unittest.TestCase):
    def test_failed_distribution_has_bounded_local_diagnostic(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            with patch.object(kafka, '_listening', return_value=False), \
                    patch.object(kafka, 'prepare_kafka', side_effect=TimeoutError('transfer deadline')):
                with self.assertRaisesRegex(RuntimeError, 'Kafka failed at distribution'):
                    kafka.start_kafka(root)
            state = json.loads((root / 'outputs/_kafka_runtime/startup_diagnostic.json').read_text())
            self.assertEqual(state['failed_phase'], 'distribution')
            self.assertEqual(state['status'], 'FAILED')

    def test_failed_download_is_bounded_and_removes_partial_file(self):
        with tempfile.TemporaryDirectory() as folder:
            cache = Path(folder)
            with patch.dict(kafka.os.environ, {}, clear=True), \
                    patch.object(kafka.subprocess, 'run', return_value=subprocess.CompletedProcess([], 28, '', 'timed out')) as run:
                with self.assertRaisesRegex(RuntimeError, 'download failed'):
                    kafka.prepare_kafka(cache)
            self.assertEqual(run.call_args.kwargs['timeout'], 220)
            self.assertIn('--max-time', run.call_args.args[0])
            self.assertEqual(list(cache.iterdir()), [])
