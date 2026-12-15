"""X-EKKO-Commit (AWH 2026-12-15): the commit the running worker was loaded from.

deploy-to-pa.sh's health check waits for this header to name the commit it just
pulled, because PythonAnywhere's old worker keeps answering 200 for minutes
after a reload is requested. Pinned here: the header is on a logged-out page
(the check has no session), it is the real HEAD, and the reader copes with a
packed ref and with no .git at all.

    python -m unittest tests.test_running_commit -v
"""

import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import ekko_trips_app as app_mod  # noqa: E402


class TestRunningCommit(unittest.TestCase):
    def test_login_page_carries_head(self):
        try:
            head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
        except (OSError, subprocess.CalledProcessError):
            self.skipTest('no git checkout')
        # Read at import, so compare against what the reader sees now rather than
        # trusting that nothing was committed since the module loaded.
        self.assertEqual(app_mod._read_running_commit(), head)
        resp = app_mod.app.test_client().get('/login')
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.headers.get('X-EKKO-Commit'), app_mod._RUNNING_COMMIT)
        self.assertRegex(resp.headers.get('X-EKKO-Commit', ''), r'^[0-9a-f]{40}$')

    def _reader_in(self, tree):
        fake = os.path.join(tree, 'ekko_trips_app.py')
        with mock.patch.object(app_mod, '__file__', fake):
            return app_mod._read_running_commit()

    def test_packed_ref(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, '.git'))
            with open(os.path.join(d, '.git', 'HEAD'), 'w') as f:
                f.write('ref: refs/heads/master\n')
            with open(os.path.join(d, '.git', 'packed-refs'), 'w') as f:
                f.write('# pack-refs with: peeled fully-peeled sorted\n'
                        + 'a' * 40 + ' refs/heads/other\n'
                        + 'b' * 40 + ' refs/heads/master\n')
            self.assertEqual(self._reader_in(d), 'b' * 40)

    def test_no_git_sends_no_header(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(self._reader_in(d), '')
        with mock.patch.object(app_mod, '_RUNNING_COMMIT', ''):
            resp = app_mod.app.test_client().get('/login')
        self.assertNotIn('X-EKKO-Commit', resp.headers)


if __name__ == '__main__':
    unittest.main()
