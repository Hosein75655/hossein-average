import http.server
import socketserver

PORT = 8080

class UploadHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        html = """
        <!DOCTYPE html>
        <html>
        <head><meta name="viewport" content="width=device-width, initial-scale=1"></head>
        <body style="font-family:sans-serif;text-align:center;padding:30px;background:#0f172a;color:#f8fafc;">
            <h2>🦉 آپلود آیکون واژه‌یار</h2>
            <form method="POST" enctype="multipart/form-data" style="margin-top:20px;">
                <input type="file" name="pic" accept="image/*" style="font-size:16px;margin-bottom:20px;"><br>
                <button type="submit" style="background:#38bdf8;color:#000;font-weight:bold;padding:12px 24px;border:none;border-radius:8px;font-size:18px;">ارسال عکس</button>
            </form>
        </body>
        </html>
        """
        self.wfile.write(html.encode('utf-8'))

    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(length)
        
        # جدا کردن محتوای باینری فایل ارسالی
        head_marker = b'\r\n\r\n'
        idx1 = body.find(head_marker)
        if idx1 != -1:
            content = body[idx1 + 4:]
            idx2 = content.rfind(b'\r\n--')
            if idx2 != -1:
                content = content[:idx2]
            with open('/data/data/com.termux/files/home/HM.webp', 'wb') as f:
                f.write(content)
                
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(b'<h2 style="color:green;text-align:center;margin-top:40px;">OK! Icon received. Return to Termux.</h2>')

print(f"Server is listening on: http://127.0.0.1:{PORT}")
with socketserver.TCPServer(('127.0.0.1', PORT), UploadHandler) as httpd:
    httpd.handle_request()
print("Received successfully!")
