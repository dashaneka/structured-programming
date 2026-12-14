import getpass, json, os, secrets, subprocess, threading
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

root=Path(__file__).resolve().parent
slot=threading.Lock()
limits=['/usr/bin/prlimit','--as=2684354560','--cpu=8','--nproc=64','--fsize=4194304','--nofile=128','--core=0','--']
cmd=['/usr/bin/bwrap','--unshare-all','--die-with-parent','--new-session','--clearenv',
     '--ro-bind','/usr','/usr','--symlink','usr/lib64','/lib64','--symlink','usr/lib','/lib',
     '--dev','/dev','--proc','/proc','--size','67108864','--tmpfs','/tmp','--chdir','/tmp',
     '--setenv','HOME','/tmp','--setenv','OPENBLAS_NUM_THREADS','1','--setenv','LC_ALL','C.UTF-8',
     '--ro-bind',str(root/'runner.py'),'/runner.py']+limits+['/usr/bin/python3','-I','-B','/runner.py']

def run(body):
    with open(os.devnull,'wb') as null:
        p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=null,start_new_session=True)
        timer=threading.Timer(10,lambda: p.kill() if p.poll() is None else None)
        timer.start()
        try:
            p.stdin.write(body)
            p.stdin.close()
            raw=p.stdout.read(512000)
            if len(raw)>=512000:
                raise ValueError()
            return json.loads(raw)
        finally:
            timer.cancel()
            if p.poll() is None: p.kill()
            p.wait()
            p.stdout.close()

class Handler(BaseHTTPRequestHandler):
    def reply(self,status,data,kind='application/json'):
        self.send_response(status)
        self.send_header('Content-Type',kind)
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Frame-Options','DENY')
        self.send_header('Content-Security-Policy',"default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'")
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path!='/': return self.reply(404,b'{}')
        self.reply(200,(root/'ArrayLab.html').read_bytes(),'text/html; charset=utf-8')

    def do_POST(self):
        if self.path!='/run' or self.headers.get('Content-Type')!='application/json':
            return self.reply(400,b'{}')
        if not secrets.compare_digest(self.headers.get('X-Lab','').encode(),password.encode()):
            return self.reply(401,b'{}')
        if not slot.acquire(False): return self.reply(429,b'{}')
        try:
            n=int(self.headers.get('Content-Length',0))
            if not 0<n<=65536: return self.reply(413,b'{}')
            self.connection.settimeout(12)
            self.reply(200,json.dumps(run(self.rfile.read(n))).encode())
        except Exception:
            self.reply(500,b'{}')
        finally: slot.release()

if __name__=='__main__':
    server=ThreadingHTTPServer(('127.0.0.1',8743),Handler)
    try:
        assert run(b'{"code":"import numpy as np; print(np.arange(3))"}')['output']=='[0 1 2]\n'
    except Exception:
        raise SystemExit('Isolated NumPy check failed. Check bubblewrap and Python. Server stopped.')
    password=getpass.getpass('Choose a temporary ArrayLab password (12+ printable ASCII characters, no spaces): ')
    if len(password)<12 or not password.isascii() or not password.isprintable() or ' ' in password:
        raise SystemExit('Please restart and choose a longer password without spaces or special Unicode characters.')
    print('Local workspace http://127.0.0.1:8743 • Ctrl+C stops both services',flush=True)
    tunnel=None
    try:
        if '--phone' in os.sys.argv:
            tunnel=subprocess.Popen(['tailscale','serve','--https=8743','http://127.0.0.1:8743'])
        server.serve_forever()
    except KeyboardInterrupt: pass
    finally:
        if tunnel and tunnel.poll() is None:
            tunnel.terminate()
            tunnel.wait()
        server.server_close()
