import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class LandingHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", ""):
            self.path = "/index.html"
        elif self.path == "/healthz":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"ok")
            return
        return super().do_GET()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    server = ThreadingHTTPServer(("0.0.0.0", port), LandingHandler)
    print(f"Serving landing page on 0.0.0.0:{port}")
    server.serve_forever()
