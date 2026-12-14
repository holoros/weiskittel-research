"""Refresh public GitHub and Zenodo records:  python3 fetch.py   (writes data/github.json, zenodo.json, openalex.json)
Keeps the previous file if a source fails or returns nothing."""
import json, os, urllib.request
ORCID = '0000-0003-2534-4478'
def get(url, auth=False):
    h = {'User-Agent': 'weiskittel-research-page', 'Accept': 'application/json'}
    if auth and os.environ.get('GH_TOKEN'): h['Authorization'] = 'Bearer ' + os.environ['GH_TOKEN']
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=60))
def github():
    out = []
    for path in ('users/holoros', 'orgs/advanced-forestry-systems'):
        for page in range(1, 10):
            r = get(f'https://api.github.com/{path}/repos?per_page=100&page={page}&type=public', auth=True)
            out += r
            if len(r) < 100: break
    keys = 'full_name name description html_url stargazers_count forks_count language pushed_at homepage has_pages fork archived private'.split()
    return [{k: x.get(k) for k in keys} for x in out if not x['private']]
def zenodo():
    out = []
    for page in range(1, 40):
        r = get(f'https://zenodo.org/api/records?q=creators.orcid:%22{ORCID}%22&size=25&page={page}&sort=mostrecent')
        hits = r['hits']['hits']; out += hits
        if not hits or len(out) >= r['hits']['total']: break
    return [dict(doi=x.get('doi'), title=x['metadata']['title'], date=x['metadata'].get('publication_date'),
                 type=(x['metadata'].get('resource_type') or {}).get('type'),
                 creators=[c['name'] for c in x['metadata'].get('creators', [])],
                 stats={k: (x.get('stats') or {}).get(k) for k in ('unique_downloads', 'unique_views')}) for x in out]
def openalex():
    api, W = 'https://api.openalex.org/', []
    for page in range(1, 10):
        r = get(f'{api}works?filter=author.id:A5011502228&per-page=100&page={page}&select=id,publication_year,primary_topic,authorships')
        W += r['results']
        if not r['results'] or len(W) >= r['meta']['count']: break
    short = lambda u: (u or '').split('/')[-1]
    works, ids = [], set()
    for w in W:
        a = [[short(x['author'].get('id')), x['author'].get('display_name'), [short(i.get('id')) for i in x['institutions']]] for x in w['authorships']]
        for x in a: ids.update(x[2])
        works.append(dict(id=short(w['id']), a=a))
    ids, inst = sorted(ids - {''}), {}
    for k in range(0, len(ids), 50):
        for x in get(f"{api}institutions?filter=openalex:{'|'.join(ids[k:k+50])}&per-page=50&select=id,display_name,geo")['results']:
            g = x.get('geo') or {}
            inst[short(x['id'])] = [x['display_name'], g.get('latitude'), g.get('longitude'), g.get('country'), g.get('city')]
    return dict(works=works, inst=inst) if works and inst else None
os.makedirs('data', exist_ok=True)
for name, fn in (('github', github), ('zenodo', zenodo), ('openalex', openalex)):
    try:
        d = fn()
        assert d, 'empty result'
        json.dump(d, open(f'data/{name}.json', 'w'), indent=0)
        print(name, len(d))
    except Exception as e:
        print(f'WARNING {name} not refreshed: {e}')
