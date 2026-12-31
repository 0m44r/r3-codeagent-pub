import http.server, html, urllib.parse
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        u = urllib.parse.urlparse(self.path); q = urllib.parse.parse_qs(u.query)
        if u.path == "/greet":
            name = (q.get("name", [""])[0]).strip()
            body = f"<h1>Hello, {html.escape(name) or 'guest'}!</h1>"
        elif u.path == "/health":
            body = "ok"
        else:
            body = "<h1>Greeter</h1><form action=/greet><input name=name aria-label=Name><button>Greet</button></form>"
        b = body.encode(); self.send_response(200); self.send_header("content-type", "text/html; charset=utf-8")
        self.send_header("content-length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def log_message(self, *a): pass
http.server.ThreadingHTTPServer(("127.0.0.1", 3000), H).serve_forever()
