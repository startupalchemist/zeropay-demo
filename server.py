import json
from decimal import Decimal
from http.server import BaseHTTPRequestHandler, HTTPServer
from app import net_pay


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/evaluate":
            self.send_error(404)
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 65536:
                raise ValueError("Invalid request size")
            payload = json.loads(self.rfile.read(size))
            result = net_pay(**payload)
            body = json.dumps({"result": result}, default=lambda x: str(x) if isinstance(x, Decimal) else None).encode()
            status = 200
        except (ValueError, TypeError, KeyError, ArithmeticError) as exc:
            body = json.dumps({"error": str(exc)}).encode()
            status = 400
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8080), Handler).serve_forever()
