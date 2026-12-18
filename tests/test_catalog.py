# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Abu Samet Ibna Haque

import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer

from bangla_commerce_skills.catalog import (
    make_handler, render_detail, render_index,
)
from bangla_commerce_skills.registry import discover_skills, find_skills_root

ROOT = find_skills_root()


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.skills = discover_skills(ROOT)

    def test_index_lists_skills_navy_gold(self):
        page = render_index(self.skills)
        self.assertIn("order-confirmation", page)
        self.assertIn("#0b1f3a", page)  # navy
        self.assertIn("#c9a227", page)  # gold
        self.assertIn("12 skill(s)", page)

    def test_index_empty_search_message(self):
        page = render_index([], query="zzzz")
        self.assertIn("No skills match", page)

    def test_detail_escapes_html(self):
        skill = self.skills[0]
        page = render_detail(skill)
        self.assertIn(skill.name, page)
        self.assertNotIn("<script", page)

    def test_http_server_search_and_detail(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(ROOT))
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            port = server.server_address[1]
            with urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/?q=courier", timeout=5) as r:
                body = r.read().decode()
            self.assertIn("courier-dispute", body)
            with urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/?skill=lead-followup",
                    timeout=5) as r:
                self.assertIn("HOT/WARM/COLD", r.read().decode())
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
