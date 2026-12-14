# Card sections and GitHub / Zenodo trackers; run by build.py (curated lists live here)
import collections
E = html.escape
def A(u, inner, cls='card'): return f'<a class="{cls}" href="{E(u)}">{inner}</a>'
MEDIA = [
 ('The Conversation','December 7, 2026',"Cutting down a Christmas tree won't hurt the forest","Read the article",'https://theconversation.com/cutting-down-a-christmas-tree-wont-hurt-the-forest-but-too-many-trees-crowding-the-woods-might-295233'),
 ('The Washington Post','December 4, 2026',"We're forest scientists. Here's how cutting Christmas trees affects the environment.","Read the article",'https://www.washingtonpost.com/climate-environment/2026/12/04/were-forest-scientists-heres-how-cutting-christmas-trees-affects-environment/'),
 ('Bangor Daily News','October 19, 2026',"Maine's forest acres are an essential dual economic engine","Read the story",'https://www.bangordailynews.com/2026/10/19/special-sections/maines-forest-acres-are-an-essential-dual-economic-engine-0vzoa9n507wn/'),
 ('Down East','October 2026',"What does the future hold for Maine's forests?","Read the feature",'https://downeast.com/land-wildlife/protecting-maine-forests-climate-change/'),
 ('CRSF News','June 29, 2026','UMaine forest research center leads call to modernize national forest inventory',"Read the release",'https://crsf.umaine.edu/2026/06/29/umaine-forest-research-center-leads-call-to-modernize-national-forest-inventory/'),
 ('Maine EPSCoR','April 1, 2026','How EPSCoR programming enables progress',"Read the profile",'https://umaine.edu/epscor/2026/04/01/aaron-weiskittel-and-how-epscor-programming-enables-progress/'),
]
media = ''.join(A(u, f'<div class="b"><div class="out">{E(o)}</div><div class="meta">{d}</div><h3>{E(t)}</h3></div><div class="go">{g}</div>') for o,d,t,g,u in MEDIA)

def pic(src, alt): return f'<img class="ic" src="assets/img/{src}" alt="{alt}" loading="lazy">'
def lg(src, alt): return f'<div class="ic logo"><img src="assets/logos/{src}" alt="{alt}" loading="lazy"></div>'
TOOLS = [
 ('https://www.maineforestdashboard.com/', pic('canopy.jpg','Maine spruce and fir'), 'Maine Forest Dashboard', "Annual observational record of Maine's forests."),
 ('https://holoros.github.io/perseus-forest-intelligence/', pic('map_type.jpg','Forest type map'), 'PERSEUS Forest Intelligence', 'Multi-model forest carbon, value and risk decision support.'),
 ('https://holoros.github.io/crowded-forests-dashboard/', pic('map_rd.jpg','Forest relative density map'), 'Crowded forests by state', 'Companion to The Conversation article. Preliminary, not yet peer reviewed.'),
 ('https://holoros.github.io/pubtrack/', lg('crsf.png','CRSF'), 'Publication tracker', 'Weekly Google Scholar and OpenAlex snapshots.'),
 ('https://github.com/holoros/fire-carbon-dashboard', pic('lake.jpg','Forested Maine lake'), 'Wildfire carbon losses', 'Code and results for western US forests.'),
 ('https://github.com/holoros/forest-change-dashboard', pic('working.jpg','Managed forest landscape'), 'Forest area change', 'Draft dashboard code built on US Forest Service FIA data.'),
 ('https://www.nefismembers.org/', pic('interior.jpg','Conifer stand'), 'NEFIS', 'Applied forestry information for the northeastern US and eastern Canada.'),
 ('https://crsf.umaine.edu/research-2/igs/', pic('tower.jpg','Tower above the canopy'), 'Intelligent GeoSolutions', 'Geospatial forest attributes from satellite imagery and FIA data.'),
]
tools = ''.join(A(u, f'{img}<div class="b"><h3>{E(t)}</h3><p>{E(d)}</p></div>') for u,img,t,d in TOOLS)

PROGRAMS = [
 ('https://crsf.umaine.edu/','crsf','Center for Research on Sustainable Forests','Director.'),
 ('https://cafsresearch.org/','cafs','Center for Advanced Forestry Systems','Director. University and industry research network established in 2007.'),
 ('https://umaine.edu/cfru/','cfru','Cooperative Forestry Research Unit','An industry and university research partnership.'),
 ('https://nsrcforest.org/','nsrc','Northeastern States Research Cooperative','Maine Director. Forest science across state lines.'),
 ('https://crsf.umaine.edu/howland-research-forest/','howland','Howland Research Forest','Forest ecosystem research site established in 1986.'),
 ('https://crsf.umaine.edu/maine-forest/','forest','Maine-FOREST','NSF EPSCoR E-RISE, $7M, led by UMaine. Award 2416915.'),
 ('https://perseus.uga.edu/','perseus','PERSEUS','USDA NIFA, $10M with Purdue (lead) and Georgia; $2.7M to UMaine.'),
 ('https://crsf.umaine.edu/inspires/','inspires','INSPIRES','NSF EPSCoR Track 2, $6M led by UMaine with New Hampshire, Vermont and later Alabama A&M, 2019 to 2024. Award 1920908.'),
]
programs = ''.join(A(u, f'<div class="logo"><img src="assets/logos/{l}.png" alt="{E(t)} logo" loading="lazy"></div><div class="b"><h3>{E(t)}</h3><p>{E(d)}</p></div>') for u,l,t,d in PROGRAMS)

last = max(r['y'] for r in rows); yrs = range(last-14, last+1)
cnt = collections.Counter(r['y'] for r in rows if r['k']=='pub'); mx = max(cnt[y] for y in yrs)
chart = '<div class="chart" role="img" aria-label="Articles and books per year">' + ''.join(f'<div style="height:{100*cnt[y]/mx:.1f}%" title="{y}: {cnt[y]}"><i>{cnt[y]}</i></div>' for y in yrs) + '</div><div class="yrs">' + ''.join(f'<span>{str(y)[2:]}</span>' for y in yrs) + '</div>'

G = [r for r in json.load(open('data/github.json')) if not (r['fork'] or r['private'] or r['archived']) and r['full_name']!='holoros/weiskittel-research']
G.sort(key=lambda r: r['pushed_at'], reverse=True)
COL = ['#296B64','#79BDE8','#AB0634','#6d5aa8','#d08a1e','#1f77b4','#8c564b','#2ca02c']
lang = collections.Counter(r['language'] or 'Other' for r in G).most_common()
gh = '<div class="lang" role="img" aria-label="Repositories by main language">' + ''.join(f'<div style="flex:{n};background:{COL[i%8]}"></div>' for i,(l,n) in enumerate(lang)) + '</div><div class="key">' + ''.join(f'<span><i style="background:{COL[i%8]}"></i>{E(l)} {n}</span>' for i,(l,n) in enumerate(lang)) + '</div>'
def grow(r): return f'<tr><td class="t"><a href="{E(r["html_url"])}">{E(r["full_name"].split("/")[1])}</a></td><td>{E(r["language"] or "")}</td><td>{r["stargazers_count"]}</td><td>{r["pushed_at"][:10]}</td></tr>'
gh += '<div class="tw"><table><thead><tr><th class="t">Most recently updated</th><th>Language</th><th>Stars</th><th>Updated</th></tr></thead><tbody>' + ''.join(map(grow, G[:8])) + '</tbody></table></div>'
gh += f'<details><summary>All {len(G)} repositories</summary><ul>' + ''.join(f'<li><a href="{E(r["html_url"])}">{E(r["full_name"])}</a>. {E(r["description"] or "")}</li>' for r in G) + '</ul></details>'

Z = json.load(open('data/zenodo.json'))
S = lambda r, k: r['stats'].get(k) or 0
types = collections.Counter(r['type'] or 'other' for r in Z).most_common()
def zlink(r): return f'<a href="https://doi.org/{E(r["doi"])}">{E(clean(r["title"]))}</a>'
zn = '<p>' + ', '.join(f'{n} {t}{"" if n==1 else " records" if t=="software" else "s"}' for t,n in types) + '.</p>'
zn += '<div class="tw"><table><thead><tr><th class="t">Most downloaded</th><th>Type</th><th>Views</th><th>Downloads</th></tr></thead><tbody>' + ''.join(f'<tr><td class="t">{zlink(r)}</td><td>{E(r["type"] or "")}</td><td>{S(r,"unique_views"):,}</td><td>{S(r,"unique_downloads"):,}</td></tr>' for r in sorted(Z, key=lambda r:-S(r,'unique_downloads'))[:8]) + '</tbody></table></div>'
zn += '<p class="meta">Unique views and downloads as reported by Zenodo. Downloads can include automated traffic.</p>'
zn += f'<details><summary>All {len(Z)} records</summary><ul>' + ''.join(f'<li>{zlink(r)} ({(r["date"] or "")[:4]})</li>' for r in sorted(Z, key=lambda r: r['date'] or '', reverse=True)) + '</ul></details>'
stats.update(nz=len(Z), ng=len(G))
BLOCKS = dict(MEDIA=media, TOOLS=tools, PROGRAMS=programs, CHART=chart, GH=gh, ZN=zn)
