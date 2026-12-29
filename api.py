"""Simple HTTP API for the Student class (standard library only)."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from student_store import StudentStore, to_dict

store = StudentStore()


class StudentAPI(BaseHTTPRequestHandler):

    def send_json(self, status, body):
        payload = json.dumps(body).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def read_json(self):
        length = int(self.headers.get("Content-Length", 0))
        try:
            return json.loads(self.rfile.read(length))
        except (json.JSONDecodeError, UnicodeDecodeError):
            raise ValueError("request body must be valid JSON") from None

    def student_id(self):
        """Return the ID in /students/<id>, or None if it is not an existing student."""
        parts = self.path.strip("/").split("/")
        if len(parts) == 2 and parts[0] == "students" and parts[1].isdecimal():
            if store.get(int(parts[1])):
                return int(parts[1])
        return None

    def do_GET(self):
        if self.path.rstrip("/") == "/students":
            self.send_json(200, [to_dict(s) for s in store.all()])
            return
        student_id = self.student_id()
        if student_id is None:
            self.send_json(404, {"error": "not found"})
        else:
            self.send_json(200, to_dict(store.get(student_id)))

    def do_POST(self):
        if self.path.rstrip("/") != "/students":
            self.send_json(404, {"error": "not found"})
            return
        try:
            student = store.add(self.read_json())
            self.send_json(201, to_dict(student))
        except ValueError as error:
            self.send_json(400, {"error": str(error)})

    def do_PUT(self):
        student_id = self.student_id()
        if student_id is None:
            self.send_json(404, {"error": "not found"})
            return
        try:
            student = store.replace(student_id, self.read_json())
            self.send_json(200, to_dict(student))
        except ValueError as error:
            self.send_json(400, {"error": str(error)})

    def do_PATCH(self):
        student_id = self.student_id()
        if student_id is None:
            self.send_json(404, {"error": "not found"})
            return
        try:
            data = self.read_json()
            if not isinstance(data, dict) or set(data) != {"gpa"}:
                raise ValueError("send only the gpa field")
            student = store.update_gpa(student_id, data["gpa"])
            self.send_json(200, to_dict(student))
        except ValueError as error:
            self.send_json(400, {"error": str(error)})

    def do_DELETE(self):
        student_id = self.student_id()
        if student_id is None:
            self.send_json(404, {"error": "not found"})
            return
        store.delete(student_id)
        self.send_json(200, {"message": "student deleted"})


def run(host="127.0.0.1", port=8000):
    print(f"Student API running at http://{host}:{port}/students (Ctrl+C to stop)")
    with HTTPServer((host, port), StudentAPI) as server:
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")


if __name__ == "__main__":
    run()
