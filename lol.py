from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse
from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent

EXCERCISE_DATABASE = {
    "strength": {
        "gym": [
            {"name": "Barbell Squats", "sets": 4, "reps": "8-10"},
            {"name": "Bench press", "sets": 4, "reps": "8-10"},
            {"name": "Deadlifts", "sets": 3, "reps": "5"},
            {"name": "Overhead Press", "sets": 3, "reps": "8-10"},
        ],
        "home": [
            {"name": "Push-ups", "sets": 4, "reps": "15-20"},
            {"name": "Bodyweight Squats", "sets": 4, "reps": "15-20"},
            {"name": "Pike Push-ups", "sets": 3, "reps": "10"},
            {"name": "Lunges", "sets": 3, "reps": "12 per leg"},
        ],
    },
    "cardio": {
        "gym": [
            {"name": "Treadmill Sprints", "sets": 5, "reps": "2 min"},
            {"name": "Rowing Machine intervals", "sets": 5, "reps": "500m"},
            {"name": "Stairmaster", "sets": 1, "reps": "30 mins"},
        ],
        "home": [
            {"name": "Jumping Jacks", "sets": 3, "reps": "45 sec"},
            {"name": "Burpees", "sets": 4, "reps": "12"},
            {"name": "High knees", "sets": 3, "reps": "1 min"},
        ],
    },
}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == "/api/data":
            self._send_json(200, {"database": EXCERCISE_DATABASE})
            return

        if parsed.path in ["/", "/index.html"]:
            self._serve_file("lol.html")
            return

        if parsed.path == "/lol.css":
            self._serve_file("lol.css", "text/css; charset=utf-8")
            return

        if parsed.path == "/lol.js":
            self._serve_file("lol.js", "application/javascript; charset=utf-8")
            return

        self._send_text(404, "Not Found")

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path != "/api/workout":
            self._send_text(404, "Not Found")
            return

        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length).decode("utf-8")

        try:
            payload = json.loads(body)
        except json.JSONDecodeError:
            payload = {}

        workout_type = (payload.get("type") or "").strip().lower()
        location = (payload.get("location") or "").strip().lower()

        if workout_type not in EXCERCISE_DATABASE or location not in EXCERCISE_DATABASE[workout_type]:
            self._send_json(200, {"error": "Invalid workout type or location"})
            return

        items = EXCERCISE_DATABASE[workout_type][location]
        self._send_json(200, {"items": items})

    def _serve_file(self, filename, content_type="text/html; charset=utf-8"):
        path = BASE_DIR / filename
        if not path.exists():
            self._send_text(404, "File not found")
            return

        content = path.read_text(encoding="utf-8")
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content.encode("utf-8"))))
        self.end_headers()
        self.wfile.write(content.encode("utf-8"))

    def _send_json(self, status_code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_text(self, status_code, message):
        body = message.encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = 8000
    server = HTTPServer(("127.0.0.1", port), Handler)
    print(f"Server running at http://127.0.0.1:{port}")
    server.serve_forever()

