import json, re, base64, sys
src = open('/home/user/carlebach-sample/index.html', encoding='utf-8').read()
rows = json.load(open(sys.argv[1], encoding='utf-8'))['values']
hdr, data = rows[0], rows[1:]

songs = []
for r in data:
    r = r + [''] * (23 - len(r))
    num, en, he, txt, occ, sty, comp, yt, status = r[:9]
    year, first, story, notes, fsrc = r[12:17]
    if not en.strip():
        continue
    m = re.search(r'watch\?v=([\w-]{11})', yt)
    s = {"en": en.strip(), "he": he.strip(), "txt": txt.strip(),
         "occ": [o.strip() for o in occ.split(',') if o.strip()],
         "sty": sty.strip(), "his": 0 if comp.strip() == 'Not his' else 1}
    if m and status.strip() == 'Verified':
        s["yt"] = m.group(1)
    else:
        continue
        s["ytq"] = "https://www.youtube.com/results?search_query=" + re.sub(r'\s+', '+', 'Shlomo Carlebach ' + en.strip())
    if year.strip():
        s["year"] = year.strip()
        y = re.search(r'(1[89]\d\d|20\d\d)', year)
        if y: s["yr"] = int(y.group(1))
    for k, v in (("first", first), ("story", story), ("notes", "" if notes.strip().startswith(("Check composer","Link is a fan")) else notes), ("src", fsrc)):
        if v.strip(): s[k] = v.strip()
    if "yr" not in s:
        y = re.search(r'\((1[89]\d\d)\)|, (1[89]\d\d)', first + ' ' + notes)
        if y: s["yr"] = int(y.group(1) or y.group(2))
    more = []
    for part in re.split(r'[;\n]', r[17]):
        mm = re.search(r'(?:v=|youtu\.be/)([\w-]{11})', part)
        if mm and "yt" in s:
            lab = part.split('|', 1)[1].strip() if '|' in part else ''
            more.append([mm.group(1), lab])
    if more: s["more"] = more
    albs = [a.strip() for a in r[22].split(',') if a.strip()]
    if albs: s["albs"] = albs
    if len(hdr) > 18: s["pp"] = 1 if r[18].strip().upper() in ("Y","YES") else 0
    songs.append(s)

out = '/home/user/site/'
open(out + 'songs.js', 'w', encoding='utf-8').write(
    '// Song data, exported from the Google Sheet "Carlebach Songs Library".\n'
    'window.SONGS=' + json.dumps(songs, ensure_ascii=False, separators=(',', ':')) + ';\n')

h = src
# photo to its own file
m = re.search(r'src="data:image/jpeg;base64,([^"]+)"', h)
open(out + 'photo.jpg', 'wb').write(base64.b64decode(m.group(1)))
h = h.replace(m.group(0), 'src="photo.jpg" alt="Rabbi Shlomo Carlebach singing with his guitar"')

def rep(a, b, n=1):
    global h
    assert h.count(a) == n, (a[:80], h.count(a))
    h = h.replace(a, b)

rep('<title>Shlomo Chai</title>',
    '<title>Shlomo Chai · The songs of Reb Shlomo Carlebach</title>\n'
    '<meta name="description" content="Search the songs of Rabbi Shlomo Carlebach in Hebrew or English, with official videos. Filter by occasion and style.">')
h = re.sub(r'<div class="sample">.*?</div>\n', '', h, count=1)
rep('<details open><summary>Albums</summary><div id="rel"></div></details>', '<details open id="albBox"><summary>Albums</summary><div id="rel"></div></details>')
h = re.sub(r'const LIC=.*?\n', 'S.forEach(s=>{s.albs=s.albs||[]});\n', h, count=1)
h = re.sub(r'const ALB=.*?;\n', 'const ALB=[...new Set(S.flatMap(s=>s.albs))].sort((a,b)=>a.localeCompare(b));\n', h, count=1)
h = re.sub(r'const CON=\[.*?\];\n', '', h, count=1)
h = re.sub(r' el\.innerHTML=`<div class="sub">Studio albums</div>`.*?\n', ' if(!ALB.length)document.getElementById("albBox").hidden=true;el.innerHTML=ALB.map((v,i)=>opt(v,i)).join("");\n', h, count=1, flags=re.S)
h = re.sub(r'<p class="note">.*?</p>\n', '', h, count=1)

# --- Contact page + floating button (2026-12-13) ---
NAVC = '<a href="contact.html">Contact</a>'
h = h.replace('<a class="soon">Contact<small>soon</small></a>', NAVC)
h = h.replace('<a href="#contact">Contact us', '<a href="contact.html">Contact us')
cs = h.index('<section id="contactPage">'); ce = h.index('</script>\n', cs) + len('</script>\n')
contact_block = h[cs:ce]
h = h[:cs] + h[ce:]
sec = contact_block[:contact_block.index('</section>') + len('</section>')]
fs = h.index('<footer>'); fe = h.index('</footer>') + len('</footer>')
c = h[:h.index('<section class="hero">')]
c = c.replace('<body class="modern sep">', '<body class="modern sep contact">')
c = c.replace('<a class="on" href="#">Songs</a>', '<a href="./">Songs</a>').replace(NAVC, '<a class="on" href="contact.html">Contact</a>')
c = c.replace('<a class="logo" href="#">', '<a class="logo" href="./">')
c += sec + '\n' + h[fs:fe] + '\n<script>(function(){const f=document.getElementById("cf");f.onsubmit=e=>{if(!f.email.value.trim()&&!f.phone.value.trim()){e.preventDefault();document.getElementById("cfErr").style.display="block"}}})();</script>\n</body>\n</html>\n'
c = re.sub(r'<title>[^<]*', '<title>Contact · Shlomo Chai', c, count=1)
open(out + 'contact.html', 'w', encoding='utf-8').write(c)
# data
h = re.sub(r'const S=\[\n.*?\n\];', 'const S=window.SONGS;', h, count=1, flags=re.S)
rep('<script>', '<script src="songs.js"></script>\n<script>')
rep('const PAGE=8;', 'const PAGE=25;')
rep('{const el=document.getElementById("rel");', 'if(document.getElementById("rel")){const el=document.getElementById("rel");')
# real player
rep('const yurl=s=>"https://www.youtube.com/watch?v="+encodeURIComponent(s.yt);',
    'const yurl=s=>s.yt?"https://www.youtube.com/watch?v="+encodeURIComponent(s.yt):s.ytq;')
rep('const player=s=>`<a class="player" href="${yurl(s)}"><div><i></i>Video plays here on the live site.<br>In this sample, tap to open YouTube.</div></a>`;',
    'const player=s=>s.yt?`<div class="player vid" data-id="${esc(s.yt)}" style="background-image:url(https://i.ytimg.com/vi/${esc(s.yt)}/hqdefault.jpg)"><button type="button" aria-label="Play ${esc(s.en)}"><i></i></button></div>`'
    ':`<a class="player" href="${esc(s.ytq)}" target="_blank" rel="noopener"><div><i></i>No official video linked yet.<br>Search for it on YouTube.</div></a>`;')
rep('Open in YouTube ↗</a>', 'Open in YouTube ↗</a>', 2)
h = h.replace('<a class="yt" href="${yurl(s)}">', '<a class="yt" href="${yurl(s)}" target="_blank" rel="noopener">')
rep('draw();route();',
    'document.addEventListener("click",e=>{const v=e.target.closest(".vid");if(!v||v.querySelector("iframe"))return;'
    'v.innerHTML=`<iframe src="https://www.youtube-nocookie.com/embed/${v.dataset.id}?autoplay=1&rel=0" title="YouTube video" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>`});\n'
    'draw();route();')
# placeholders on song page
rep('<p class="later">Hand-picked covers by other singers go here later.</p>', '<p class="later">Coming soon.</p>')
rep('<p class="later">The liturgical text (${esc(s.txt)}) goes here, Hebrew with translation.</p>', '<p class="later">Coming soon. Source: ${esc(s.txt)}.</p>')
rep('<a class="btn ghost" href="#songs">Suggest a fix</a>', '')
# player css
rep('</style>', '.player.vid{position:relative;background:#000 center/cover no-repeat;padding:0;overflow:hidden;cursor:pointer}\n'
    '.player.vid button{all:unset;position:absolute;inset:0;display:grid;place-items:center;cursor:pointer;background:linear-gradient(transparent,rgba(0,0,0,.25))}\n'
    '.player.vid button i{display:grid;place-items:center;width:62px;height:44px;border-radius:12px;background:#d4382f;box-shadow:0 2px 10px rgba(0,0,0,.35)}\n'
    '.player.vid button i::after{content:"";border-left:16px solid #fff;border-block:10px solid transparent;margin-left:4px}\n'
    '.player iframe{position:absolute;inset:0;width:100%;height:100%;border:0}\n</style>')
# drop the look-toggle JS (switches removed)
h = re.sub(r'document\.querySelectorAll\("\[data-look\]"\).*?\n', '', h, count=1)
h = re.sub(r'document\.querySelectorAll\("\[data-rows\]"\).*?\n', '', h, count=1)

# live sheet loader
SHEET_CSV = "https://docs.google.com/spreadsheets/d/1KPHr7P9d_sNimkh2f0f626SUUS2OMCXD2GguUkK6xUc/gviz/tq?tqx=out:csv&sheet=Songs"
rep('const S=window.SONGS;', 'const S=window.__S;')
i = h.index('<script>\n{\nconst W=')
j = h.index('}\n</script>', i)
body = h[i+len('<script>\n'):j+1]
LOADER = r"""
const CSV="%s";
function parseCSV(t){const R=[];let row=[],f="",q=false;for(let i=0;i<t.length;i++){const c=t[i];if(q){if(c=='"'){if(t[i+1]=='"'){f+='"';i++}else q=false}else f+=c}else if(c=='"')q=true;else if(c==','){row.push(f);f=""}else if(c=='\n'){row.push(f);R.push(row);row=[];f=""}else if(c!='\r')f+=c}if(f||row.length){row.push(f);R.push(row)}return R}
function mapRows(R){const out=[];for(const r of R.slice(1)){const g=k=>(r[k]||"").trim();if(!g(1))continue;
 const s={en:g(1),he:g(2),txt:g(3),occ:g(4).split(",").map(x=>x.trim()).filter(Boolean),sty:g(5),his:g(6)=="Not his"?0:1};
 const m=g(7).match(/watch\?v=([\w-]{11})/);if(m&&g(8)=="Verified")s.yt=m[1];else continue;
 if(g(12)){s.year=g(12);const y=g(12).match(/(1[89]\d\d|20\d\d)/);if(y)s.yr=+y[1]}
 if(g(13))s.first=g(13);if(g(14))s.story=g(14);const n=g(15);if(n&&!/^(Check composer|Link is a fan)/.test(n))s.notes=n;if(g(16))s.src=g(16);
 if(!s.yr){const y=(g(13)+" "+n).match(/\((1[89]\d\d)\)|, (1[89]\d\d)/);if(y)s.yr=+(y[1]||y[2])}
 const mo=[];for(const p of g(17).split(/[;\n]/)){const mm=p.match(/(?:v=|youtu\.be\/)([\w-]{11})/);if(mm&&s.yt)mo.push([mm[1],p.includes("|")?p.split("|").slice(1).join("|").trim():""])}if(mo.length)s.more=mo;if(g(22))s.albs=g(22).split(",").map(x=>x.trim()).filter(Boolean);if(R[0].length>18)s.pp=/^(y|yes)$/i.test(g(18))?1:0;
 out.push(s)}return out}
let booted=false;function go(d){if(booted)return;booted=true;window.__S=d;boot()}
fetch(CSV,{cache:"no-store"}).then(r=>r.ok?r.text():Promise.reject(r.status)).then(t=>{const d=mapRows(parseCSV(t));go(d.length>=10?d:window.SONGS)}).catch(()=>go(window.SONGS));
setTimeout(()=>go(window.SONGS),5000);
""" % SHEET_CSV
h = h[:i] + '<script>\nfunction boot(){\n' + body + '\n}\n' + LOADER + h[j+1:]

open(out + 'index.html', 'w', encoding='utf-8').write(h)
print(len(songs), 'songs;', sum(1 for s in songs if 'yt' in s), 'with official video')
