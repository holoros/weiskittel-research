"""Build the rotating gallery list: curated repo figures (refreshed weekly), recent Zenodo image files,
and anything dropped in gallery/. Writes data/figures.json and assets/auto/. Keeps the old copy of an item if a source fails."""
import datetime, hashlib, io, json, os, re, urllib.parse, urllib.request
from PIL import Image
ORCID = '0000-0003-2534-4478'
Image.MAX_IMAGE_PIXELS = 120_000_000
def raw(url):
    h = {'User-Agent': 'weiskittel-research-page'}
    if url.startswith('https://api.github.com') and os.environ.get('GH_TOKEN'): h['Authorization'] = 'Bearer ' + os.environ['GH_TOKEN']
    return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=90).read(40_000_000)
def get(url): return json.loads(raw(url))
def save(data, key):
    im = Image.open(io.BytesIO(data)); im.load()
    if min(im.size) < 300: raise ValueError('image too small')
    im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im)
    bg = bg.convert('RGB'); bg.thumbnail((1800, 1400))
    path = f'assets/auto/{hashlib.md5(key.encode()).hexdigest()[:12]}.jpg'
    bg.save(path, quality=88)
    return path
C = json.load(open('gallery.json'))
try: OLD = {x['key']: x for x in json.load(open('data/figures.json'))}
except Exception: OLD = {}
out = []
def add(key, make):
    if any(b in key for b in C['block']): return
    try: out.append(dict(make(), key=key))
    except Exception as e:
        print(f'WARNING figure {key}: {e}')
        if key in OLD: out.append(OLD[key])
for it in C['items']:
    if 'local' in it:
        add(it['local'], lambda: dict(src=it['local'], date=it['date'], caption=it['caption'], url=it['url'], label=it['label']))
    else:
        key = f"{it['repo']}/{it['path']}"
        def make():
            q = urllib.parse.quote(it['path'])
            date = get(f"https://api.github.com/repos/{it['repo']}/commits?path={q}&per_page=1")[0]['commit']['committer']['date'][:10]
            src = save(raw(f"https://raw.githubusercontent.com/{it['repo']}/HEAD/{q}"), key)
            return dict(src=src, date=date, caption=it['caption'], url=f"https://github.com/{it['repo']}/blob/HEAD/{q}", label='Source')
        add(key, make)
try:
    hits = get(f'https://zenodo.org/api/records?q=creators.orcid:%22{ORCID}%22&size=25&page=1&sort=mostrecent')['hits']['hits']
    seen, n = set(), 0
    for r in hits:
        title = re.sub(r'<[^>]+>', '', r['metadata']['title']).strip()
        title = re.sub(r'^(Data and code|Code and data|Data): ', '', title)
        imgs = [f for f in r.get('files', []) if f['key'].lower().endswith(('.png', '.jpg', '.jpeg')) and f.get('size', 0) < 25_000_000
                and not re.search(r'logo|icon|draft|thumb|qr', f['key'], re.I)]
        if not imgs or title in seen or n >= C['zenodo_max']: continue
        imgs.sort(key=lambda f: (not re.search(r'abstract|fig_?0?1|map', f['key'], re.I), f['key']))
        f = imgs[0]; key = f"zenodo/{r['id']}/{f['key']}"; before = len(out)
        link = f.get('links', {}).get('self') or f"https://zenodo.org/api/records/{r['id']}/files/{urllib.parse.quote(f['key'])}/content"
        add(key, lambda: dict(src=save(raw(link), key), date=r['metadata'].get('publication_date', '')[:10], caption=title + '.',
                              url=f"https://doi.org/{r['doi']}", label='Data record'))
        if len(out) > before: seen.add(title); n += 1
except Exception as e:
    print(f'WARNING zenodo figures: {e}')
    out += [v for k, v in OLD.items() if k.startswith('zenodo/')]
for f in sorted(os.listdir('gallery')):
    if not f.lower().endswith(('.png', '.jpg', '.jpeg')): continue
    m = re.match(r'(\d{4}-\d\d-\d\d)[_ ]?(.*)', os.path.splitext(f)[0])
    date, cap = (m.group(1), m.group(2)) if m else (datetime.date.today().isoformat(), os.path.splitext(f)[0])
    add(f'gallery/{f}', lambda: dict(src=save(open(f'gallery/{f}', 'rb').read(), 'gallery/' + f), date=date,
                                    caption=cap.replace('_', ' ').replace('-', ' ').strip() + '.', url='', label=''))
out.sort(key=lambda x: x['date'], reverse=True)
if out:
    json.dump(out, open('data/figures.json', 'w'), indent=1)
    used = {x['src'] for x in out}
    for f in os.listdir('assets/auto'):
        if f'assets/auto/{f}' not in used: os.remove(f'assets/auto/{f}')
print('figures', len(out))
