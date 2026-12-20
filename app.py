import os, json
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

class H(SimpleHTTPRequestHandler):
    def do_GET(self):
        u=urlparse(self.path)
        if u.path=='/health':
            body=json.dumps({'ok':True,'service':'masareefi'}).encode()
            self.send_response(200)
            self.send_header('Content-Type','application/json; charset=utf-8')
            self.send_header('Content-Length',str(len(body)))
            self.end_headers(); self.wfile.write(body); return
        if u.path in ('/','/index.html'):
            self.path='/index.html'
        super().do_GET()
    def log_message(self,*a):
        pass

if __name__=='__main__':
    port=int(os.environ.get('PORT','10000'))
    ThreadingHTTPServer(('0.0.0.0',port),H).serve_forever()
