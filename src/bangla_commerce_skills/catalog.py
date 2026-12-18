# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Abu Samet Ibna Haque

"""Local web catalog UI (stdlib http.server, navy/gold, no dependencies)."""

from __future__ import annotations

import html
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from .models import Skill
from .registry import discover_skills, search_skills

CSS = """
body{font-family:system-ui,sans-serif;margin:0;background:#0b1f3a;color:#f5f0e1}
header{padding:2rem;border-bottom:3px solid #c9a227}
h1{margin:0;color:#c9a227} a{color:#e8c766}
main{max-width:960px;margin:auto;padding:1.5rem}
.card{background:#12294d;border:1px solid #c9a22755;border-radius:12px;
padding:1rem;margin:0 0 1rem}
input{padding:.6rem;border-radius:8px;border:1px solid #c9a227;width:70%}
button{padding:.6rem 1rem;border-radius:8px;background:#c9a227;border:0;
font-weight:700;cursor:pointer}
pre{white-space:pre-wrap;background:#081426;padding:1rem;border-radius:8px}
.tag{color:#c9a227;font-size:.85rem}
"""


def _page(title: str, inner: str) -> str:
    return (f"<!doctype html><html lang='en'><head><meta charset='utf-8'>"
            f"<title>{html.escape(title)}</title><style>{CSS}</style></head>"
            f"<body><header><h1>Bangla Commerce Skills</h1>"
            f"<p>Agent Skills for Bangladesh F-commerce and real estate</p>"
            f"</header><main>{inner}</main></body></html>")


def render_index(skills: list[Skill], query: str = "") -> str:
    """Catalog home page, optionally filtered by a search query."""
    cards = "".join(
        f"<article class='card'><h2><a href='/?skill={html.escape(s.name)}'>"
        f"{html.escape(s.name)}</a></h2><p>{html.escape(s.description)}</p>"
        f"<p class='tag'>version {html.escape(s.version or '-')}</p></article>"
        for s in skills
    ) or "<p>No skills match your search.</p>"
    form = ("<form method='get' action='/'><input name='q' "
            f"value='{html.escape(query)}' aria-label='Search skills, "
            "e.g. courier, kisti, caption'> <button>Search</button></form>"
            f"<p>{len(skills)} skill(s)</p>")
    return _page("Bangla Commerce Skills", form + cards)


def render_detail(skill: Skill) -> str:
    inner = (f"<p><a href='/'>&larr; all skills</a></p>"
             f"<h2>{html.escape(skill.name)}</h2>"
             f"<p>{html.escape(skill.description)}</p>"
             f"<pre>{html.escape(skill.body.strip())}</pre>")
    return _page(skill.name, inner)


def make_handler(root: Path) -> type[BaseHTTPRequestHandler]:
    """Request handler class bound to a skills root (for tests/serve)."""

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:  # noqa: N802 - http.server API
            parsed = urlparse(self.path)
            params = parse_qs(parsed.query)
            query = params.get("q", [""])[0]
            name = params.get("skill", [""])[0]
            skills = discover_skills(root)
            if name:
                match = next((s for s in skills if s.name == name), None)
                body = (render_detail(match) if match
                        else _page("Not found", "<p>Skill not found.</p>"))
                status = 200 if match else 404
            else:
                shown = search_skills(root, query) if query else skills
                body, status = render_index(shown, query), 200
            payload = body.encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

        def log_message(self, *args: object) -> None:
            pass  # keep the terminal quiet

    return Handler


def serve(root: Path, host: str = "127.0.0.1", port: int = 8765) -> None:
    """Serve the catalog until Ctrl+C. Localhost by default."""
    server = ThreadingHTTPServer((host, port), make_handler(root))
    print(f"Catalog: http://{host}:{port}/  (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
