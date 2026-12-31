"""Public news source registry. Candidate publishers are not claimed to be verified feeds."""
from urllib.parse import urlencode

COUNTRIES = {'ML':'马里','BF':'布基纳法索'}
LOCAL = {
 'ML': [('Studio Tamani','https://www.studiotamani.org/'),('Maliweb','https://www.maliweb.net/'),('AMAP','https://amap.ml/'),("L’Essor",'https://lessor.ml/'),('Maliactu','https://maliactu.net/'),('Journal du Mali','https://www.journaldumali.com/'),('ORTM','https://ortm.net/'),('Malivox','https://malivox.net/'),('Malijet','https://malijet.com/'),('aBamako','https://news.abamako.com/')],
 'BF': [('Studio Yafa','https://www.studioyafa.bf/'),('Burkina24','https://burkina24.com/'),('LeFaso','https://lefaso.net/'),('AIB','https://www.aib.media/'),('Sidwaya','https://www.sidwaya.info/'),('Le Pays','https://lepays.bf/'),('Mousso News','https://www.moussonews.com/'),('Faso7','https://faso7.com/')]
}
OFFICIAL = {'ML':[('中国驻马里使馆','https://ml.china-embassy.gov.cn/'),('美国驻马里使馆','https://ml.usembassy.gov/'),('英国旅行建议','https://www.gov.uk/foreign-travel-advice/mali')], 'BF':[('中国驻布基纳法索使馆','https://bf.china-embassy.gov.cn/'),('美国驻布基纳法索使馆','https://bf.usembassy.gov/'),('英国旅行建议','https://www.gov.uk/foreign-travel-advice/burkina-faso')]}
TOPICS=[('综合','', 'fr','FR'),('经济','économie OR commerce OR prix','fr','FR'),('政府政策','gouvernement OR politique OR loi','fr','FR'),('社会','société OR éducation OR grève','fr','FR'),('公共服务','électricité OR eau OR télécommunications','fr','FR'),('交通','transport OR aviation OR circulation','fr','FR'),('健康','santé OR hôpital OR épidémie','fr','FR'),('气象与灾害','météo OR inondation OR sécheresse','fr','FR'),('矿业','mines OR agriculture OR énergie','fr','FR'),('外交','diplomatie OR coopération','fr','FR'),('涉华','Chine OR chinois OR coopération chinoise','fr','FR'),('英文综合','','en','GB'),('中文综合','','zh-CN','CN')]

def google(q,lang='fr',region='FR'):
    return 'https://news.google.com/rss/search?'+urlencode({'q':q,'hl':lang,'gl':region,'ceid':region+':'+lang})

def registry():
    rows=[]
    for c in COUNTRIES:
        for i,(label,query,lang,region) in enumerate(TOPICS):
            name=COUNTRIES[c] if lang=='zh-CN' else ('Mali' if c=='ML' else '"Burkina Faso"')
            # No incident-specific or tactical queries. General public news only.
            rows.append(dict(id=f'{c}-g{i}',country=c,name=f'Google News / {label}',type='index',url=google(name+(' ('+query+')' if query else ''),lang,region),home='https://news.google.com/',active=True))
        for i,(label,home) in enumerate(LOCAL[c]):
            rows.append(dict(id=f'{c}-l{i}',country=c,name=label,type='candidate',url=home,home=home,active=False))
        for i,(label,home) in enumerate(OFFICIAL[c]):
            rows.append(dict(id=f'{c}-o{i}',country=c,name=label,type='official_link',url=home,home=home,active=False))
    return rows
