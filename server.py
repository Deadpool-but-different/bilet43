"""Учебный локальный сервер. Только для экзамена, намеренно без валидации формы."""
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import parse_qs
import os
os.chdir(Path(__file__).resolve().parent)
class Handler(SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path != '/submit':
            self.send_error(404); return
        data = parse_qs(self.rfile.read(int(self.headers.get('Content-Length', 0))).decode('utf-8'), keep_blank_values=True)
        # TODO: independently validate name and email and return 400 on error.
        body = 'Заявка принята (учебный режим)'.encode('utf-8')
        self.send_response(200); self.send_header('Content-Type','text/plain; charset=utf-8'); self.end_headers(); self.wfile.write(body)
    def send_error(self, code, message=None, explain=None):
        if code == 404 and Path('404.html').exists():
            self.send_response(404); self.send_header('Content-Type','text/html; charset=utf-8'); self.end_headers(); self.wfile.write(Path('404.html').read_bytes())
        else: super().send_error(code,message,explain)
if __name__ == '__main__':
    print('Учебный сервер: http://127.0.0.1:8000/')
    HTTPServer(('127.0.0.1',8000),Handler).serve_forever()
