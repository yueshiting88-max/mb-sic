import datetime as dt, json, os, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
import update as u
from sources import registry
T=dt.datetime(2026,12,31,8,tzinfo=dt.timezone.utc)
RSS=b'''<rss version="2.0"><channel><item><title>Public water service - Example</title><link>https://example.org/water</link><source>Example</source><pubDate>Thu, 31 Dec 2026 07:00:00 GMT</pubDate><description>not stored</description></item></channel></rss>'''
ATOM=b'''<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>Public notice</title><link rel="alternate" href="https://example.org/notice"/><updated>2026-12-31T07:00:00Z</updated></entry></feed>'''
S=registry()[0]
class Tests(unittest.TestCase):
 def test_registry(self):
  r=registry();self.assertEqual(len(r),50);self.assertEqual(len({x['id'] for x in r}),50);self.assertEqual(sum(x['active'] for x in r),26)
 def test_rss(self):
  r=u.parse_feed(RSS,S,T)[0];self.assertEqual(r['title'],'Public water service');self.assertEqual(r['published'],'2026-12-31T07:00:00Z');self.assertNotIn('description',r)
 def test_atom_official(self):
  r=u.parse_feed(ATOM,dict(S,type='official_rss'),T)[0];self.assertTrue(r['official_advisory'])
 def test_unsafe(self):
  self.assertEqual(u.parse_feed(RSS.replace(b'https://example.org/water',b'javascript:alert(1)'),S,T),[])
  with self.assertRaises(ValueError):u.parse_feed(b'<!DOCTYPE a><rss/>',S,T)
 def test_bad_date(self):
  self.assertIsNone(u.parse_date('not date'))
 def test_dedup(self):
  a=u.parse_feed(RSS,S,T);b=u.parse_feed(RSS,dict(S,id='other'),T);a[0]['title_zh']='供水服务';r=u.merge(a,b);self.assertEqual(len(r),1);self.assertEqual(r[0]['title_zh'],'供水服务');self.assertEqual(len(r[0]['sources']),2)
 def test_failed_feed(self):
  with patch('update.request',side_effect=TimeoutError):
   self.assertEqual(u.collect(S,T)[1]['status'],'error')
 def test_ai_fallback(self):
  rows=u.parse_feed(RSS,S,T);state={};cfg={'ai_daily_calls':1,'ai_batch_size':10}
  with patch.dict(os.environ,{'GEMINI_API_KEY':'x','GEMINI_MODEL':'test'}),patch('update.ai_batch',side_effect=RuntimeError):
   self.assertIn('保留原文',u.translate(rows,state,cfg,T));self.assertIn('预算',u.translate(rows,state,cfg,T));self.assertEqual(rows[0]['translation_status'],'未翻译')
 def test_ai_success(self):
  rows=u.parse_feed(RSS,S,T);cfg={'ai_daily_calls':1,'ai_batch_size':10}
  with patch.dict(os.environ,{'GEMINI_API_KEY':'x','GEMINI_MODEL':'test'}),patch('update.ai_batch',return_value={rows[0]['id']:'供水服务'}):u.translate(rows,{},cfg,T)
  self.assertEqual(rows[0]['title_zh'],'供水服务')
 def test_run_archive_failure_preserve_and_retention(self):
  with tempfile.TemporaryDirectory() as d,patch.dict(os.environ,{'GEMINI_API_KEY':'','NTFY_TOPIC':''}):
   root=Path(d);u.write(root/'config.json',{'retention_days':365,'recent_days':30,'ai_daily_calls':8,'ai_batch_size':10})
   def fake(s,t):return u.parse_feed(RSS,s,t),{'status':'ok','count':1,'checked':u.iso(t)}
   u.run(root,fake,lambda:T);p=root/'site/data/latest.json';a=u.read_json(p,{});self.assertEqual(a['archive_count'],2);self.assertEqual(a['healthy'],26)
   def fail(s,t):return [],{'status':'error','checked':u.iso(t),'error':'TimeoutError'}
   u.run(root,fail,lambda:T+dt.timedelta(hours=1));b=u.read_json(p,{});self.assertEqual(b['archive_count'],2);self.assertEqual(b['healthy'],0);self.assertEqual(b['sources'][0]['health']['failures'],1)
   u.run(root,fail,lambda:T+dt.timedelta(days=366));self.assertEqual(u.read_json(p,{})['archive_count'],0)
if __name__=='__main__':unittest.main()
