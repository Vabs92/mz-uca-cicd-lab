from http.server import BaseHTTPRequestHandler, HTTPServer


def welcome_message():
    return "Welcome to MZ-UCA Cloud Academy!"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = "OK" if self.path == "/health" else welcome_message()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(body.encode())


if __ name __ == "__ main __":
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
