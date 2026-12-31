"""Optional manual RSS discovery. Only inspect public homepage metadata, no article scraping."""
import argparse, json
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit
from update import request,parse_feed,now,safe_url
from sources import registry
class FeedLinks(HTMLParser):
 def __init__(self):super().__init__();self.links=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='link' and 'alternate' in a.get('rel','').lower().split() and a.get('type','').split(';')[0].lower() in ('application/rss+xml','application/atom+xml') and a.get('href'):self.links.append(a['href'])
if __name__=='__main__':
 p=argparse.ArgumentParser(description='Inspect a single publisher after checking its terms.');p.add_argument('source_id');args=p.parse_args();s=next((s for s in registry() if s['id']==args.source_id and not s['active']),None)
 if not s:raise SystemExit('Choose a candidate ID from sources.py / Sources page')
 parser=FeedLinks();parser.feed(request(s['home']).decode('utf-8','replace'))
 for i,l in enumerate(dict.fromkeys(parser.links)):
  url=safe_url(urljoin(s['home'],l))
  if not url or urlsplit(url).hostname!=urlsplit(s['home']).hostname:continue
  item=dict(id=s['id']+'-rss'+str(i),country=s['country'],name=s['name'],type='rss',url=url,home=s['home'])
  try:
   count=len(parse_feed(request(url),item,now()));print('Parsed',count,'items; review terms and country scope before enabling:');print(json.dumps(item,ensure_ascii=False,indent=2))
  except Exception as e:print('Not usable:',type(e).__name__)
 if not parser.links:print('No advertised RSS found; use publisher link or authorized feed instead.')
