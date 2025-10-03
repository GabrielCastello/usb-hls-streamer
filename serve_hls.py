from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import mimetypes, os
mimetypes.add_type("application/vnd.apple.mpegurl", ".m3u8")
mimetypes.add_type("video/mp2t", ".ts")
os.chdir(os.path.dirname(__file__))
class H(SimpleHTTPRequestHandler):
    def end_headers(self):
        if self.path.endswith(".m3u8"):
            self.send_header("Cache-Control","no-store")
        self.send_header("Access-Control-Allow-Origin","*")
        super().end_headers()
ThreadingHTTPServer(("0.0.0.0", 8000), H).serve_forever()
