"""Check every outbound link on the page. Writes data/linkcheck.json; never fails the build."""
import concurrent.futures as cf, datetime, html, json, re, urllib.request, urllib.error
page = open('index.html').read()
urls = sorted({html.unescape(u) for u in re.findall(r'(?:href|src)="(https?://[^"]+)"', page)})
def check(u):
    if u.startswith('https://doi.org/'):   # ask the DOI resolver, not the publisher (publishers block bots)
        u2 = 'https://doi.org/api/handles/' + u[len('https://doi.org/'):]
    else: u2 = u
    h = {'User-Agent': 'Mozilla/5.0 (compatible; weiskittel-research-linkcheck)', 'Accept': 'text/html,*/*'}
    try: return u, urllib.request.urlopen(urllib.request.Request(u2, headers=h), timeout=40).status
    except urllib.error.HTTPError as e: return u, e.code
    except Exception as e: return u, type(e).__name__
with cf.ThreadPoolExecutor(8) as ex: res = list(ex.map(check, urls))
broken = [[u, s] for u, s in res if s in (404, 410) ]
unsure = [[u, s] for u, s in res if s != 200 and s not in (404, 410)]
json.dump(dict(date=datetime.date.today().isoformat(), checked=len(res), broken=broken, blocked_or_unverified=unsure), open('data/linkcheck.json', 'w'), indent=1)
print('links', len(res), 'broken', len(broken), 'unverified', len(unsure))
for b in broken: print('BROKEN', *b)
