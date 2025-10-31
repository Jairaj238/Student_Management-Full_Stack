import http.server
import socketserver
import json
import urllib.parse


PORT = 8000
DATA_FILE = "data.json"


# Load data
def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return []


# Save data
def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


class MyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/students":
            students = load_data()
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(students).encode())
        else:
            super().do_GET()


    def do_POST(self):
        if self.path == "/add_student":
            content_length = int(self.headers["Content-Length"])
            post_data = self.rfile.read(content_length).decode()
            data = urllib.parse.parse_qs(post_data)


            students = load_data()
            new_student = {
                "id": len(students) + 1,
                "name": data.get("name", [""])[0],
                "age": data.get("age", [""])[0],
                "grade": data.get("grade", [""])[0],
            }
            students.append(new_student)
            save_data(students)


            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "Student Added"}).encode())


with socketserver.TCPServer(("", PORT), MyHandler) as httpd:
    print(f"Server running at http://localhost:{PORT}")
    httpd.serve_forever()