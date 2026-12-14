# Card sections and GitHub / Zenodo trackers; run by build.py (curated lists live here)
import collections, datetime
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
TOOLS = [
 ('https://www.maineforestdashboard.com/', pic('canopy.jpg','Maine spruce and fir'), 'Maine Forest Dashboard', "Annual observational record of Maine's forests."),
 ('https://holoros.github.io/perseus-forest-intelligence/', pic('map_type.jpg','Forest type map'), 'PERSEUS Forest Intelligence', 'Multi-model forest carbon, value and risk decision support.'),
 ('https://holoros.github.io/crowded-forests-dashboard/', pic('map_rd.jpg','Forest relative density map'), 'Crowded forests by state', 'Companion to The Conversation article. Preliminary, not yet peer reviewed.'),
 ('https://holoros.github.io/pubtrack/', '@MINI@', 'Publication tracker', 'Weekly Google Scholar and OpenAlex snapshots.'),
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
lang = collections.Counter(r['language'] or 'Other' for r in G).most_common()
top = lang[:5] + ([('Other', sum(n for _,n in lang[5:]))] if len(lang) > 5 else [])
gh = '<div class="hb" role="img" aria-label="Public repositories by main language">' + ''.join(f'<span>{E(l)}</span><div><i class="{"top" if i==0 else ""}" style="width:{100*n/top[0][1]*0.9:.1f}%"></i>{n}</div>' for i,(l,n) in enumerate(top)) + '</div>'
try: ACT = json.load(open('data/activity.json'))
except FileNotFoundError: ACT = None
def n90(r): return ACT['repos'].get(r['full_name'], 0) if ACT else None
def grow(r): return f'<tr><td class="t"><a href="{E(r["html_url"])}">{E(r["full_name"].split("/")[1])}</a></td><td>{E(r["language"] or "")}</td>' + (f'<td>{n90(r)}</td>' if ACT else '') + f'<td>{r["stargazers_count"]}</td><td>{r["pushed_at"][:10]}</td></tr>'
gh += '<div class="tw"><table><thead><tr><th class="t">Most recently updated</th><th>Language</th>' + ('<th>Commits, 90 days</th>' if ACT else '') + '<th>Stars</th><th>Updated</th></tr></thead><tbody>' + ''.join(map(grow, G[:8])) + '</tbody></table></div>'
if ACT:
    W = ACT['weeks']; peak = max(ACT['counts']) or 1
    day = lambda d: datetime.date.fromisoformat(d).strftime('%b %-d')
    act = (f'<h4>Commits per week, last {len(W)} weeks</h4><div class="act" role="img" aria-label="{sum(ACT["counts"])} commits in {len(W)} weeks">' +
           ''.join(f'<i style="height:{max(100*c/peak, 1.5):.1f}%" title="Week of {day(d)}: {c} commits"></i>' for d,c in zip(W, ACT['counts'])) +
           f'</div><div class="actx"><span>{day(W[0])}</span><span>peak {peak} in a week</span><span>{day(W[-1])}</span></div>' +
           f'<p class="meta">{sum(ACT["counts"]):,} commits to the public repositories of <a href="https://github.com/holoros">holoros</a> and <a href="https://github.com/advanced-forestry-systems">advanced-forestry-systems</a>, default branches, automated commits excluded. Updated {day(ACT["date"])}.</p>')
    gh = act + gh
gh += f'<details><summary>All {len(G)} repositories</summary><ul>' + ''.join(f'<li><a href="{E(r["html_url"])}">{E(r["full_name"])}</a>. {E((r["description"] or "").replace(" \u2014 ", ": ").replace("\u2014", ", "))}</li>' for r in G) + '</ul></details>'

Z = json.load(open('data/zenodo.json'))
S = lambda r, k: r['stats'].get(k) or 0
types = collections.Counter(r['type'] or 'other' for r in Z).most_common()
def zlink(r): return f'<a href="https://doi.org/{E(r["doi"])}">{E(clean(r["title"]))}</a>'
zn = '<p>' + ', '.join(f'{n} {t}{"" if n==1 else " records" if t=="software" else "s"}' for t,n in types) + '.</p>'
zn += '<div class="tw"><table><thead><tr><th class="t">Most downloaded</th><th>Type</th><th>Views</th><th>Downloads</th></tr></thead><tbody>' + ''.join(f'<tr><td class="t">{zlink(r)}</td><td>{E(r["type"] or "")}</td><td>{S(r,"unique_views"):,}</td><td>{S(r,"unique_downloads"):,}</td></tr>' for r in sorted(Z, key=lambda r:-S(r,'unique_downloads'))[:8]) + '</tbody></table></div>'
zn += '<p class="meta">Unique views and downloads as reported by Zenodo. Downloads can include automated traffic.</p>'
zn += f'<details><summary>All {len(Z)} records</summary><ul>' + ''.join(f'<li>{zlink(r)} ({(r["date"] or "")[:4]})</li>' for r in sorted(Z, key=lambda r: r['date'] or '', reverse=True)) + '</ul></details>'
tools = tools.replace('@MINI@', '<div class="mini" role="img" aria-label="Articles and books per year">' + ''.join(f'<i style="height:{100*cnt[y]/mx:.0f}%"></i>' for y in yrs) + '</div>')
stats.update(nz=len(Z), ng=len(G))
BLOCKS = dict(MEDIA=media, TOOLS=tools, PROGRAMS=programs, CHART=chart, GH=gh, ZN=zn)

# ---- former students: public scholarly profiles only ----
PEOPLE = [('Arun K. Bose','0000-0001-8581-1651'),('Mark Castle','A5070465886'),('Cen Chen','A5100622586'),('Emmerson Chivhenge','A5018371609'),
 ('Jereme Frank','A5048500579'),('Maren Granstrom','A5029273802'),('Rei Hayashi','A5068181970'),('Rongxia Li','A5036290087'),('Joshua J. Puhlick','A5080567657'),
 ('Baburam Rijal','0000-0003-0499-7816'),('Matthew B. Russell','A5008534219'),('Emily J. Silver','A5021743114'),('Alyssa Soucy','0000-0001-6029-6382'),('Jianheng Zhao','0000-0003-0972-9941')]
def slug(n): return n.split()[-1].lower()
def same(author, name):
    a = author.replace('.', ' ').split(); b = name.split()
    return bool(a) and a[-1].lower() == b[-1].lower() and (a[0].lower() == b[0].lower() or a[0].lower() == b[0][0].lower())
def tags(authors): return ' '.join(slug(n) for n,_ in PEOPLE if any(same(x, n) for x in authors.split('; ')))
def profile(i): return ('https://orcid.org/' if i[0] == '0' else 'https://openalex.org/') + i
def person(n, i):
    c = sum(slug(n) in tags(r['a']).split() for r in pubs_all)
    btn = f'<button type="button" data-who="{slug(n)}" data-name="{E(n)}" aria-label="Show {c} articles and books with {E(n)}">{c} paper{"" if c==1 else "s"}</button>' if c else ''
    return f'<li><a href="{profile(i)}">{E(n)}</a>{btn}</li>'
pubs_all = [r for r in rows if r['k']=='pub']
BLOCKS['PEOPLE'] = ('<div class="card"><div class="b"><h3>Former students</h3><ul class="ppl">' + ''.join(person(*p) for p in PEOPLE) +
  '</ul><p class="meta">Names open an ORCID or OpenAlex profile; counts filter the publication list. More than 60 graduate committees and more than 10 postdoctoral researchers since 2009.</p></div></div>')

# ---- interactive explorer: collaborator map, paper constellation, co-author network, yearly charts ----
ME = 'A5011502228'
CATS = [('Disturbance and forest health', r'budworm|insect|disease|\bfire|wildfire|drought|disturbance|defoliat|brows|windthrow|mortality risk|pest|invasive'),
        ('Inventory and remote sensing', r'inventory|\bFIA\b|lidar|remote|satellite|imagery|sampling|mapp|\bmaps?\b|sentinel|landsat|airborne|UAV|point cloud|imputation'),
        ('Climate, carbon and productivity', r'climat|carbon|site index|productivity|habitat|warming|site quality'),
        ('Tree form, crowns and biomass', r'taper|volume|allometr|biomass|crown|leaf area|bark|wood|stem form|branch|sapwood|height.diameter'),
        ('Growth, yield and mortality', r'growth|yield|mortality|increment|simulator|\bFVS\b|projection|model'),
        ('Silviculture and stand dynamics', r'thinn|silvicult|harvest|regenerat|density|management|plantation|stand|spacing|competition')]
def cat(t):
    for i,(_,p) in enumerate(CATS):
        if re.search(p, t, re.I): return i
    return 6
O = json.load(open('data/openalex.json')); OW = {x['id']: x for x in O['works']}; INST = O['inst']
pubs = [r for r in rows if r['k']=='pub' and r['y']]
authors, aix, iix, insts, works = [], {}, {}, [], []
for r in pubs:
    o = OW.get(r['oa']); A = []; I = set()
    for aid, name, inn in (o['a'] if o else []):
        if aid == ME or not aid: continue
        if aid not in aix: aix[aid] = len(authors); authors.append([name, {}])
        A.append(aix[aid])
        for i in inn:
            g = INST.get(i)
            if not g or g[1] is None: continue
            if i not in iix: iix[i] = len(insts); insts.append([g[0], round(g[2],3), round(g[1],3), g[3] or '', g[4] or ''])
            I.add(iix[i]); d = authors[aix[aid]][1]; d[iix[i]] = d.get(iix[i], 0) + 1
    works.append([r['t'], r['y'], r['d'], r['c'], cat(r['t']), A, sorted(I), 1 if o else 0])
def region(d):
    if not d: return 3
    g = insts[max(d, key=d.get)]
    if g[0] == 'University of Maine': return 0
    return {'United States':1, 'Canada':2}.get(g[3], 3)
yc = rd('profile_year_counts.csv'); yc = yc[yc.run_id==run.run_id].sort_values('year')
EX = dict(cats=[c for c,_ in CATS]+['Other'], w=works, i=insts, a=[[n, region(d)] for n,d in authors],
          cites=[[int(a),int(b)] for a,b in zip(yc.year, yc.citations)], y1=int(run.snapshot_date.__str__()[:4]))
open('assets/js/data.js','w').write('window.EX=' + json.dumps(EX, separators=(',',':')).replace('</','<\\/'))
stats.update(mapped=sum(w[7] for w in works))
BLOCKS['CHART'] = ('<div class="g g2 vz2"><div class="vz"><h3>Papers per year by topic</h3><div id="vStack"></div><div class="lg" id="lgStack"></div></div>'
                   '<div class="vz"><h3>Citations per year</h3><div id="vCites"></div><p class="meta">Google Scholar; the latest year is to date.</p></div></div>')

# ---- launchpad and connection graph ----
LAUNCH = [('Profile','Google Scholar','https://scholar.google.com/citations?user=e7z1aLEAAAAJ'),('Profile','ORCID','https://orcid.org/0000-0003-2534-4478'),
 ('Profile','UMaine directory','https://umaine.edu/directory/school-of-forest-resources-faculty-staff/'),('Center','CRSF','https://crsf.umaine.edu/'),
 ('Dashboard','Maine Forest Dashboard',TOOLS[0][0]),('Dashboard','PERSEUS Intelligence',TOOLS[1][0]),('Dashboard','Crowded forests',TOOLS[2][0]),('Dashboard','Publication tracker',TOOLS[3][0]),
 ('Code and data','GitHub','https://github.com/holoros'),('Code and data','Zenodo','https://zenodo.org/search?q=creators.orcid%3A%220000-0003-2534-4478%22'),
 ('Service','NEFIS',TOOLS[6][0]),('Service','Intelligent GeoSolutions',TOOLS[7][0])]
BLOCKS['LAUNCH'] = '<div class="lp">' + ''.join(f'<a href="{E(u)}"><span>{g}</span>{E(n)}</a>' for g,n,u in LAUNCH) + '</div>'
def key(name):
    p = [x for x in re.sub(r'[^\w ,\-]', '', name).split() if x]
    if ',' in name:
        fam, giv = name.split(',', 1); return (fam.strip().lower(), giv.strip()[:1].lower())
    return (p[-1].lower(), p[0][:1].lower()) if p else ('', '')
per = [set() for _ in authors]; shared = {}
for wi, wk in enumerate(works):
    for a in wk[5]: per[a].add(wi)
npap = lambda a: len(per[a]); tset = lambda a: {works[i][4] for i in per[a] if works[i][4] < 6}
# merge OpenAlex records that split one person, so pair claims are not artifacts
byname = {}
for a, (nm, _) in enumerate(authors): byname.setdefault(key(nm), []).append(a)
people = [(max(v, key=npap), set().union(*(per[a] for a in v))) for v in byname.values()]
people.sort(key=lambda x: (-len(x[1]), authors[x[0]][0]))
nm = lambda a: authors[a][0]; tp = lambda ws: {works[i][4] for i in ws if works[i][4] < 6}
pubnames = [{key(x) for x in r['a'].rstrip('. ').split('; ') if x} for r in pubs]
N = []; EDG = []
def node(c, label, url='', sub=''):
    N.append(dict(c=c, l=label, u=url, s=sub)); return len(N)-1
top = people[:12]
pn = [node(0, nm(a), '', f'{len(ws)} shared papers') for a, ws in top]
tn = [node(1, CATS[i][0], '', f'{sum(w[4]==i for w in works)} papers') for i in range(6)]
zs = sorted(Z, key=lambda r: -((r['stats'] or {}).get('unique_downloads') or 0))
seen, zpick = set(), []
for z in zs:
    t = clean(z['title'])
    if t not in seen: seen.add(t); zpick.append(z)
    if len(zpick) == 6: break
repos = [g for g in sorted(G, key=lambda g: g['pushed_at'] or '', reverse=True) if g['name'] not in ('weiskittel-research','pubtrack')][:6]
dn = []
for z in zpick:
    t = clean(z['title']); short = t if len(t) <= 58 else t[:56].rsplit(' ',1)[0] + ' …'
    i = node(2, short, f'https://doi.org/{z["doi"]}', f'Zenodo {z["type"]}'); dn.append(i)
    c = cat(t)
    if c < 6: EDG.append([i, tn[c], 0, 'keywords in the title'])
    cr = {key(x) for x in z.get('creators', [])}
    for k,(a,ws) in zip(pn, top):
        if key(nm(a)) in cr: EDG.append([k, i, 1, 'listed as a creator of the record'])
rn = {}
for g in repos:
    i = node(2, g['name'], g['html_url'], 'GitHub repository'); rn[g['name']] = i
    c = cat((g['name'].replace('-',' ') + ' ' + (g['description'] or '')))
    if c < 6: EDG.append([i, tn[c], 0, 'keywords in the repository description'])
TOOLTOPICS = {'Maine Forest Dashboard':[1],'PERSEUS Forest Intelligence':[1,2,0],'Crowded forests by state':[5],'Wildfire carbon losses':[0,2],
              'Forest area change':[1],'NEFIS':[5,4],'Intelligent GeoSolutions':[1]}
TOOLREPO = {'Wildfire carbon losses':'fire-carbon-dashboard','Forest area change':'forest-change-dashboard','PERSEUS Forest Intelligence':'perseus-forest-intelligence',
            'Maine Forest Dashboard':'maine-forest-dashboard','Crowded forests by state':'crowded-forests-dashboard'}
for u, _, t, d in TOOLS:
    if t not in TOOLTOPICS: continue
    i = node(3, t, u, 'Tool or dashboard')
    for c in TOOLTOPICS[t]: EDG.append([i, tn[c], 0, 'subject of the tool'])
    if TOOLREPO.get(t) in rn: EDG.append([i, rn[TOOLREPO[t]], 1, 'the tool is built from this repository'])
for k,(a,ws) in zip(pn, top):
    for c in range(6):
        n_ = sum(works[i][4]==c for i in ws)
        if n_ >= 2: EDG.append([k, tn[c], 1, f'{n_} shared papers'])
# findings that a publication list does not show
F = []
big = [p for p in people if len(p[1]) >= 5]
a, ws = max(people, key=lambda p: (len(tp(p[1])), len(p[1])))
F.append(('Widest bridge', nm(a), f'Shared papers in {len(tp(ws))} of 6 topics, {len(ws)} papers in all.', sorted(ws)))
T = [set() for _ in range(6)]
for a, ws in people:
    for c in tp(ws): T[c].add(a)
M = [[len(T[i] & T[j]) if i != j else 0 for j in range(6)] for i in range(6)]
i, j = max(((i,j) for i in range(6) for j in range(i+1,6)), key=lambda x: M[x[0]][x[1]])
F.append(('Closest topics', f'{CATS[i][0]} + {CATS[j][0].lower()}', f'{M[i][j]} co-authors have worked with me on both.', [k for k,w in enumerate(works) if w[4] in (i,j) and set(w[5]) & {a for a,_ in people if a in T[i] and a in T[j]}]))
span = lambda ws: (min(works[i][1] for i in ws), max(works[i][1] for i in ws))
a, ws = max(people, key=lambda p: (span(p[1])[1] - span(p[1])[0], len(p[1])))
F.append(('Longest partnership', nm(a), f'Shared papers from {span(ws)[0]} to {span(ws)[1]}, {len(ws)} in all.', sorted(ws)))
ip = {}
for k, w in enumerate(works):
    for q in w[6]: ip.setdefault(q, []).append(k)
q, ws = max(((q, ws) for q, ws in ip.items() if 'Maine' not in insts[q][0]), key=lambda x: (len(tp(x[1])), len(x[1])))
F.append(('Broadest partner outside Maine', insts[q][0], f'{len(ws)} shared papers across {len(tp(ws))} of 6 topics.', ws))
BLOCKS['FIND'] = '<div class="fd">' + ''.join(f'<button type="button" data-f="{n}"><span>{E(t)}</span><b>{E(h)}</b><em>{E(d)}</em></button>' for n,(t,h,d,_) in enumerate(F)) + '</div>'
ex = dict(nodes=N, edges=EDG, chord=M, finds=[[t + ', ' + h, ws] for t,h,d,ws in F])
with open('assets/js/data.js','a') as f: f.write(';window.CX=' + json.dumps(ex, separators=(',',':')).replace('</','<\\/'))

# ---- logo ribbon, launch-tile logos, picture gallery ----
RIB = [('crsf.png','https://crsf.umaine.edu/','Center for Research on Sustainable Forests'),('cafs.png','https://cafsresearch.org/','Center for Advanced Forestry Systems'),
 ('cfru.png','https://umaine.edu/cfru/','Cooperative Forestry Research Unit'),('nsrc.png','https://nsrcforest.org/','Northeastern States Research Cooperative'),
 ('howland.png','https://crsf.umaine.edu/howland-research-forest/','Howland Research Forest'),('forest.png','https://crsf.umaine.edu/maine-forest/','Maine-FOREST'),
 ('perseus.png','https://perseus.uga.edu/','PERSEUS'),('inspires.png','https://crsf.umaine.edu/inspires/','INSPIRES'),
 ('nefis.png','https://www.nefismembers.org/','NEFIS')]
BLOCKS['RIBBON'] = '<div class="rib">' + ''.join(f'<a href="{u}" title="{n}"><img src="assets/logos/{f}" alt="{n}" loading="lazy"></a>' for f,u,n in RIB) + '</div>'
FIG = json.load(open('data/figures.json'))
slides = ''.join(f'<figure class="slide{" on" if n==0 else ""}"><button type="button" class="zoom" aria-label="Enlarge"><img src="{E(f["src"])}" alt="{E(f["caption"])}"{"" if n<2 else ' loading="lazy"'}></button><figcaption><time datetime="{f["date"]}">{datetime.date.fromisoformat(f["date"]).strftime("%b %Y")}</time><span>{E(f["caption"])}</span>' + (f'<a href="{E(f["url"])}">{E(f["label"])}</a>' if f['url'] else '') + '</figcaption></figure>' for n,f in enumerate(FIG))
thumbs = ''.join(f'<button type="button" aria-label="{E(f["caption"])}"><img src="{E(f["src"])}" alt="" loading="lazy"></button>' for f in FIG)
BLOCKS['SHOW'] = f'<div id="show"><div class="stage">{slides}</div><div class="sc"><button type="button" class="pv" aria-label="Previous figure">&#8249;</button><button type="button" class="pp">Pause</button><button type="button" class="nx" aria-label="Next figure">&#8250;</button><div class="th">{thumbs}</div></div></div>'
# logos on the quick launch tiles where one exists
for n, f in (('CRSF','crsf.png'), ('NEFIS','nefis.png'), ('Maine Forest Dashboard','mfd.png'), ('PERSEUS Intelligence','perseus.png')):
    BLOCKS['LAUNCH'] = BLOCKS['LAUNCH'].replace(f'</span>{n}</a>', f'</span>{n}<img src="assets/logos/{f}" alt=""></a>')
