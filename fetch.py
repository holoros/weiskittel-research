"""Refresh public GitHub and Zenodo records:  python3 fetch.py   (writes data/github.json, data/zenodo.json)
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
                 stats={k: (x.get('stats') or {}).get(k) for k in ('unique_downloads', 'unique_views')}) for x in out]
os.makedirs('data', exist_ok=True)
for name, fn in (('github', github), ('zenodo', zenodo)):
    try:
        d = fn()
        assert d, 'empty result'
        json.dump(d, open(f'data/{name}.json', 'w'), indent=0)
        print(name, len(d))
    except Exception as e:
        print(f'WARNING {name} not refreshed: {e}')
