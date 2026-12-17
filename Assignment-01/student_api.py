
import json
from http.server import BaseHTTPRequestHandler, HTTPServer


STUDENTS = [
    {"id": 101, "name": "Asha", "score": 88},
    {"id": 102, "name": "Bala", "score": 72},
    {"id": 103, "name": "Chitra", "score": 95},
    {"id": 104, "name": "Dev", "score": 64},
    {"id": 105, "name": "Kavin", "score": 91},
    {"id": 106, "name": "Meera", "score": 48},
    {"id": 107, "name": "Nila", "score": 82},
    {"id": 108, "name": "Surya", "score": 76}
]


class StudentAPI(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/api/students":

            status = 200

            payload = {
                "total_students": len(STUDENTS),
                "students": STUDENTS
            }

        else:

            status = 404
            payload = {"error": "Endpoint not found"}

        body = json.dumps(payload).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":

    server = HTTPServer(
        ("127.0.0.1", 8000),
        StudentAPI
    )

    print("Student API is running")
    print("http://127.0.0.1:8000/api/students")

    try:
        server.serve_forever()

    except KeyboardInterrupt:
        print("\nAPI stopped")

    finally:
        server.server_close()
