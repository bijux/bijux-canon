"""Serve only a qualified Canon artifact at its production path on loopback."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys


class CanonArtifact(SimpleHTTPRequestHandler):
    def do_GET(self) -> None:
        if not self.path.startswith("/bijux-canon/"):
            self.send_error(404)
            return
        self.path = self.path.removeprefix("/bijux-canon")
        super().do_GET()


if __name__ == "__main__":
    root = Path(sys.argv[1]).resolve(strict=True)
    ThreadingHTTPServer(
        ("127.0.0.1", 8765), partial(CanonArtifact, directory=str(root))
    ).serve_forever()
