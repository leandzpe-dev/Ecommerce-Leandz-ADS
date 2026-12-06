import os, tempfile, unittest, io, json
from pathlib import Path
from unittest.mock import patch
TEMP=tempfile.TemporaryDirectory()
os.environ.update(DATABASE_PATH=str(Path(TEMP.name)/'test.sqlite3'),ADMIN_EMAIL='admin@example.com',ADMIN_PASSWORD='test-password-long-123',OPENAI_API_KEY='test-not-real',GLOBAL_DAILY_LIMIT='7',COOKIE_SECURE='0')
import app

def call(path, data=None, token='', header=True):
    raw=json.dumps(data or {}).encode(); out={}
    env={'PATH_INFO':path,'REQUEST_METHOD':'GET' if data is None else 'POST','CONTENT_TYPE':'application/json','CONTENT_LENGTH':str(len(raw)),'wsgi.input':io.BytesIO(raw),'REMOTE_ADDR':'test','HTTP_COOKIE':token}
    if header: env['HTTP_X_LEANDZ']='1'
    def start(s,h):out.update(status=int(s.split()[0]),headers=dict(h))
    b=b''.join(app.app(env,start)); out['body']=json.loads(b) if out['headers']['Content-Type'].startswith('application/json') else b
    return out

def session(path,email,password):
    r=call(path,{'email':email,'password':password}); assert r['status']==200,r
    return r['headers']['Set-Cookie'].split(';')[0]

class Flow(unittest.TestCase):
    def test_complete_flow(self):
        self.assertEqual(call('/')['status'],200)
        self.assertEqual(call('/app.js')['status'],200)
        self.assertEqual(call('/style.css')['status'],200)
        self.assertTrue(call('/health')['body']['ok'])
        self.assertIsNone(call('/api/status')['body']['user'])
        self.assertEqual(call('/api/register',{},header=False)['status'],403)
        admin=session('/api/login','admin@example.com','test-password-long-123')
        member=session('/api/register','member@example.com','member-password-123')
        other=session('/api/register','other@example.com','other-password-123')
        uid=call('/api/status',token=member)['body']['user']['id']
        self.assertEqual(call('/api/generate',{'module':'copy','prompt':'postres'},member)['status'],403)
        self.assertEqual(call('/api/admin',token=member)['status'],404)
        self.assertEqual(call('/api/admin',{'id':uid,'credits':7,'active':True},admin)['status'],200)
        mocked={'output':[{'content':[{'type':'output_text','text':'Resultado simulado','annotations':[{'type':'url_citation','url':'https://example.com'}]}]}]}
        with patch('app.openai',return_value=mocked) as api:
            r=call('/api/generate',{'module':'investigar','prompt':'postres'},member)
            self.assertEqual(r['status'],200); self.assertIn('https://example.com',r['body']['answer']); self.assertEqual(api.call_args.args[1]['tools'],[{'type':'web_search'}])
        self.assertEqual(call('/api/status',token=member)['body']['user']['credits'],6)
        hist=call('/api/history',token=member)['body']['items']; self.assertEqual(len(hist),1)
        self.assertEqual(call('/api/history',token=other)['body']['items'],[])
        call('/api/history/delete',{'id':hist[0]['id']},other)
        self.assertEqual(len(call('/api/history',token=member)['body']['items']),1)
        with patch('app.openai',return_value={'data':[{'b64_json':'aGVsbG8='}]}):
            self.assertEqual(call('/api/image',{'module':'flyer','prompt':'postres'},member)['status'],200)
        with patch('app.openai',return_value=mocked):
            self.assertEqual(call('/api/generate',{'module':'copy','prompt':'postres'},member)['status'],200)
            self.assertEqual(call('/api/generate',{'module':'copy','prompt':'postres'},member)['status'],429)
            self.assertEqual(call('/api/generate',{'module':'copy','prompt':'postres'},admin)['status'],429)
        call('/api/logout',{},member);self.assertIsNone(call('/api/status',token=member)['body']['user'])
if __name__=='__main__':unittest.main(verbosity=2)
