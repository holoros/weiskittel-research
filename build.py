"""Build the research landing page:  python3 build.py path/to/pubtrack index.html"""
import sys, json, re, html, urllib.parse
import pandas as pd
src, out = sys.argv[1].rstrip('/'), sys.argv[2]
rd = lambda f: pd.read_csv(f"{src}/data/{f}")
runs, prof, w, snap = rd('runs.csv'), rd('profile_snapshots.csv'), rd('works.csv'), rd('work_snapshots.csv')
run = runs[(runs.author_id=='weiskittel')&(runs.scholar_status=='ok')].iloc[-1]
p = prof[prof.run_id==run.run_id].iloc[0]
cit = snap[(snap.run_id==run.run_id)&(snap.source=='scholar')].set_index('work_id').citations.to_dict()
w = w[(w.author_id=='weiskittel')&(w.excluded==0)&w.merged_into.isna()].copy()
C = json.load(open('curate.json'))
repo = re.compile(r'zenodo|figshare|dataverse|ornl daac', re.I)
def kind(r):
    i, v, t = r.work_id, str(r.venue), str(r.type)
    if i in C['drop']: return 'drop'
    if i in C['other']: return 'other'
    if i in C['data'] or repo.search(v): return 'data'
    if t == 'article' and pd.isna(r.venue): return 'other'
    if t in ('article','review','data-paper','book','book-chapter','software'): return 'pub'
    if t == 'preprint': return 'preprint'
    if t in ('report','dissertation'): return 'other'
    if t == 'dataset': return 'data'
    return 'drop'
def clean_venue(v):
    if pd.isna(v): return ''
    v = re.sub(r',\s*(19|20)\d\d\s*$','',str(v))
    v = re.split(r'\s+\d+\s*\(|,\s*\d', v)[0].strip()
    return '' if re.match(r'(Intensity, and|USA: Implications|CERN )', v) else v
def clean(t): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',html.unescape(str(t)))).strip()
w['k'] = w.apply(kind, axis=1)
w['c'] = w.work_id.map(cit).fillna(0).astype(int)
w['key'] = w.title_norm.str.replace(r'\W','',regex=True)
order = {'pub':0,'data':1,'preprint':2,'other':3}
w = w[w.k!='drop'].assign(o=lambda d:d.k.map(order)).sort_values(['o','c','doi'], ascending=[True,False,True], na_position='last').drop_duplicates('key')
rows=[]
for r in w.itertuples():
    d = re.sub(r'^https?://(dx\.)?doi\.org/','', r.doi) if pd.notna(r.doi) else ''
    d = C['doi'].get(d, d)
    rows.append(dict(t=clean(r.title), y=int(r.year) if pd.notna(r.year) else 0, v=clean_venue(r.venue), d=d,
        a=clean(r.authors) if pd.notna(r.authors) else '', c=int(r.c), k=r.k, x=int(d in C['correction']),
        ch=int(r.type=='book-chapter'), oa=str(r.openalex_id) if pd.notna(r.openalex_id) else ''))
rows.sort(key=lambda r:(-r['y'],-r['c']))
n = {k: sum(r['k']==k for r in rows) for k in order}
stats = dict(cites=f"{int(p.total_citations):,}", h=int(p.h_reported), i10=int(p.i10_reported), date=str(run.snapshot_date),
             chapters=sum(r['ch'] for r in rows if r['k']=='pub'), **n)
SP = r"\b(Acacia koa|Picea (?:rubens|mariana|glauca|abies)|Abies [Bb]alsamea|Pinus (?:strobus|taeda|resinosa|radiata|contorta)|Pseudotsuga menziesii|Tsuga (?:heterophylla|canadensis)|Thuja occidentalis|Alnus rubra|Acer (?:rubrum|saccharum)|Fagus grandifolia|Betula (?:alleghaniensis|papyrifera)|Choristoneura fumiferana|Eucalyptus|Pinus|Picea|Abies|Acacia)\b"
def item(r):
    t = re.sub(SP, r'<em>\1</em>', html.escape(r['t']))
    if r['d']: t = f'<a href="https://doi.org/{urllib.parse.quote(r["d"], safe="/:().;-_")}">{t}</a>'
    m = ', '.join(x for x in [html.escape(r['v']), str(r['y'] or '')] if x)
    names = [x for x in r['a'].rstrip('. ').split('; ') if x]
    a = html.escape(', '.join(names))
    if len(names) > 10: a = html.escape(', '.join(names[:6])) + f' and {len(names)-6} others<span hidden>, ' + html.escape(', '.join(names[6:])) + '</span>'
    extra = (f" · cited {r['c']}" if r['c'] else '') + (' · correction published' if r['x'] else '')
    return f'<li data-p="{tags(r["a"])}" data-k="{r["k"]}" data-y="{r["y"]}" data-c="{r["c"]}">{t}<div class="m">{a+". " if a else ""}{m}{extra}</div></li>'
exec(open('sections.py').read())
page = open('template.html').read()
for tag,block in BLOCKS.items(): page = page.replace('<!--%s-->'%tag, block)
for key,val in stats.items(): page = page.replace('{{%s}}'%key, html.escape(str(val)))
page = page.replace('<!--ITEMS-->', '\n'.join(item(r) for r in rows))
open(out,'w').write(page)
json.dump(rows, open('rows.json','w'))
print(stats, len(rows))
