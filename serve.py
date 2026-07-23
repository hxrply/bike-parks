"""Local static file server that disables caching entirely, so the browser
always fetches the latest index.html/app.js/style.css while this app is
under active development. Run with: python serve.py
"""
import http.server

PORT = 8010


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        super().end_headers()


if __name__ == "__main__":
    server = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), NoCacheHandler)
    print(f"Serving Bike Park Finder at http://localhost:{PORT}  (Ctrl+C to stop)")
    server.serve_forever()
