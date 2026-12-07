"""Local HTTP server. No external API calls or credentials required."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import json, argparse
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[2]
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs): super().__init__(*args,directory=str(ROOT/'frontend'),**kwargs)
    def do_GET(self):
        route=urlsplit(self.path).path
        if route in ('/api/health','/api/recruitment','/api/experience','/api/attrition','/api/employee360','/api/planning'):
            try:
                body=(json.dumps({'status':'ok','version':'0.6'}).encode() if route=='/api/health' else (ROOT/'data/processed'/(route.rsplit('/',1)[-1]+'.json')).read_bytes())
            except OSError:
                self.send_error(503,'Run the data build first'); return
            self.send_response(200); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body); return
        if route.startswith('/api/'):
            self.send_error(404); return
        super().do_GET()
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--port',type=int,default=8000); a=p.parse_args()
    print(f'People Intelligence: http://127.0.0.1:{a.port}',flush=True)
    ThreadingHTTPServer(('127.0.0.1',a.port),Handler).serve_forever()
