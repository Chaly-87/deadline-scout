#!/usr/bin/env python3
"""Tiny demo web UI (stdlib only) — Sprite URL serves this."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import html, os
from agent import brief
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        body = f"""<!doctype html><meta charset=utf-8><title>Deadline Scout</title>
<style>body{{font-family:system-ui;background:#0b1020;color:#e8ecf8;max-width:720px;margin:40px auto;padding:0 20px}}pre{{background:#151b33;padding:20px;border-radius:12px;white-space:pre-wrap}}</style>
<h1>🎄 Deadline Scout</h1><p>Personal agent on a Fly.io Sprite, using a Sprites connector (GitHub) — the key never enters the Sprite. Demo with sample/public data.</p>
<pre>{html.escape(brief())}</pre><p>Built for Hack-mas 2026 by LumiaProAI.</p>"""
        self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8"); self.end_headers()
        self.wfile.write(body.encode())
    def log_message(self,*a): pass
if __name__ == "__main__":
    HTTPServer(("0.0.0.0", int(os.environ.get("PORT","8080"))), H).serve_forever()
