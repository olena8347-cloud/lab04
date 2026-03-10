import http.server
import socketserver
import urllib.parse
import urllib.request
import json
import sys
import os

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8080

os.chdir("public")

class MyHandler(http.server.SimpleHTTPRequestHandler):

    def do_GET(self):

        if self.path.startswith("/api"):

            query = urllib.parse.urlparse(self.path).query
            params = urllib.parse.parse_qs(query)
            city = params.get("city", ["Kyiv"])[0]

            api_url = f"https://wttr.in/{city}?format=j1"

            try:
                with urllib.request.urlopen(api_url) as response:
                    data = json.loads(response.read())

                result = {
                    "city": city,
                    "temperature": data["current_condition"][0]["temp_C"],
                    "description": data["current_condition"][0]["weatherDesc"][0]["value"]
                }

                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps(result).encode())

            except Exception:
                self.send_response(500)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps({"error":"API request failed"}).encode())

            return

        return http.server.SimpleHTTPRequestHandler.do_GET(self)

with socketserver.TCPServer(("", PORT), MyHandler) as httpd:
    print(f"Server running on port {PORT}")
    httpd.serve_forever()