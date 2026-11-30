import html
import subprocess
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parent


class SiteHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        if urlsplit(self.path).path not in {"/", "/index.html"}:
            return super().do_GET()

        app_path = ROOT / "app.py"
        index_path = ROOT / "index.html"
        if app_path.is_file():
            result = subprocess.run(
                ["python3", str(app_path)],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            if result.returncode == 0:
                body = result.stdout
                status = 200
            else:
                body = (
                    "<!doctype html><html lang=\"es\"><meta charset=\"utf-8\">"
                    "<title>Error al generar la página</title><pre>"
                    f"{html.escape(result.stderr or result.stdout)}</pre></html>"
                )
                status = 500
            encoded = body.encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(encoded)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(encoded)
            return

        if index_path.is_file():
            self.path = "/index.html"
            return super().do_GET()

        self.send_error(404, "No se encontró index.html")


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 3000), SiteHandler)
    print("Servidor disponible en http://localhost:3000")
    server.serve_forever()
