"""Vietnam Quest 3 — servidor para grupos de teste."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import sqlite3, json, time, re, hashlib, mimetypes, os, contextlib
ROOT=Path(__file__).resolve().parent
DB=os.getenv("VQ_DB",str(ROOT/"forum.sqlite"))
with contextlib.closing(sqlite3.connect(DB)) as db:
 db.execute("""CREATE TABLE IF NOT EXISTS messages(
 id INTEGER PRIMARY KEY, country TEXT, city TEXT, topic TEXT, author TEXT,
 body TEXT, parent INTEGER, created INTEGER, owner TEXT)""")
 db.commit()
def field(d,k,n,required=True):
 v=d.get(k,'')
 if not isinstance(v,str) or len(v)>n or (required and not v.strip()) or '@' in v: raise ValueError
 return v.strip()
class Handler(BaseHTTPRequestHandler):
 def send(self,status,data,mime="application/json"):
  if not isinstance(data,bytes): data=json.dumps(data).encode()
  self.send_response(status)
  self.send_header("Content-Type",mime+"; charset=utf-8")
  self.send_header("Content-Length",str(len(data)))
  self.send_header("Cache-Control","no-store")
  self.send_header("X-Content-Type-Options","nosniff")
  self.send_header("Cross-Origin-Resource-Policy","same-origin")
  self.end_headers()
  self.wfile.write(data)
 def do_GET(self):
  path=urlsplit(self.path).path
  if path=="/api/forum":return self.forum()
  name=path[1:] or 'index.html'
  if not re.fullmatch(r'index\.html|portal-widget\.js|js/[\w-]+\.js|css/[\w-]+\.css',name) or not (ROOT/name).is_file():
   return self.send(404,{})
  self.send(200,(ROOT/name).read_bytes(),mimetypes.guess_type(name)[0] or "text/plain")
 def do_POST(self):
  if self.path!='/api/forum' or self.headers.get('Content-Type')!='application/json':return self.send(400,{})
  self.forum()
 def forum(self):
  try:
   token=self.headers.get('X-Profile','')
   if not re.fullmatch('[0-9a-f]{48}',token):raise ValueError
   owner=hashlib.sha256(token.encode()).hexdigest()
   with contextlib.closing(sqlite3.connect(DB)) as db, db:
    db.row_factory=sqlite3.Row
    if self.command=='POST':
     size=int(self.headers.get('Content-Length','0'))
     if not 0<size<=5000:raise ValueError
     d=json.loads(self.rfile.read(size))
     if type(d)!=dict:raise ValueError
     if 'remove' in d:
      if type(d['remove'])!=int:raise ValueError
      if not db.execute("DELETE FROM messages WHERE id=? AND owner=?",(d['remove'],owner)).rowcount:return self.send(403,{})
      db.execute("DELETE FROM messages WHERE parent=?",(d['remove'],))
     else:
      now=int(time.time()*1000)
      db.execute('BEGIN IMMEDIATE')
      if db.execute('SELECT count(*) FROM messages WHERE owner=? AND created>?',(owner,now-60000)).fetchone()[0]>=12:return self.send(429,{})
      parent=d.get('parent',0)
      if type(parent)!=int:raise ValueError
      if parent:
       row=db.execute('SELECT country,city,topic FROM messages WHERE id=? AND parent=0',(parent,)).fetchone()
       if not row:raise ValueError
       c,city,topic=row
      else:
       c,city,topic=field(d,'country',2),field(d,'city',60,False),field(d,'topic',10)
       if not re.fullmatch('[A-Z]{2}',c) or topic not in ('ask','food','jobs','study','events','help'):raise ValueError
      db.execute('INSERT INTO messages(country,city,topic,author,body,parent,created,owner) VALUES(?,?,?,?,?,?,?,?)',(c,city,topic,field(d,'author',24),field(d,'body',600),parent,now,owner))
     db.commit()
    rows=db.execute("""SELECT id,country,city,topic,author,body,parent,created,owner=? AS mine FROM messages
    WHERE (CASE WHEN parent=0 THEN id ELSE parent END) IN (SELECT id FROM messages WHERE parent=0 ORDER BY id DESC LIMIT 250) ORDER BY id DESC""",(owner,))
    self.send(200,[dict(r) for r in rows])
  except (ValueError,OverflowError): self.send(400,{})
  except sqlite3.Error:self.send(503,{})
if __name__=="__main__":
 host=os.getenv("VQ_HOST","127.0.0.1")
 port=int(os.getenv("PORT","8788"))
 print(f"http://{host}:{port}",flush=True)
 ThreadingHTTPServer((host,port),Handler).serve_forever()
