import http.server,sys
from functools import partial
P=int(sys.argv[1]);D=sys.argv[2];C=len(sys.argv)>3
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def end_headers(s):
        if C:s.send_header('Content-Security-Policy',"default-src 'none';script-src 'self' 'unsafe-inline' 'unsafe-eval' 'wasm-unsafe-eval' blob:;style-src 'self' 'unsafe-inline' https://fonts.googleapis.com;font-src https://fonts.gstatic.com data:;img-src 'self' data: blob:;media-src 'self' data: blob:;connect-src 'self' data: blob:;worker-src 'self' blob:;frame-ancestors *")
        super().end_headers()
http.server.ThreadingHTTPServer(('127.0.0.1',P),partial(H,directory=D)).serve_forever()
