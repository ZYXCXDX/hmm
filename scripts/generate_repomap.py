#!/usr/bin/env python3
"""generate_repomap.py — Generate _meta/manifest.yaml + docs/RepoMaps.html."""
import html
from pathlib import Path
import sys
try:
    import yaml
except ImportError:
    print("PyYAML required")
    sys.exit(1)

REPO_ROOT = Path(__file__).resolve().parent.parent
SKIP_PREFIXES = (".git/", ".github/", "_meta/templates/", "scripts/", "_meta/orchestration/runtime/",
                 "Coding/Applications/Tools-CLI/CLI-Anything/")  # submodule: third-party files


def parse_frontmatter(path: Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    try:
        return yaml.safe_load(parts[1]) or {}
    except yaml.YAMLError:
        return {}


def scan():
    files = []
    for path in sorted(REPO_ROOT.rglob("*.md")):
        rel = str(path.relative_to(REPO_ROOT)).replace("\\", "/")
        if any(rel.startswith(p) for p in SKIP_PREFIXES):
            continue
        fm = parse_frontmatter(path)
        files.append({
            "path": rel,
            "id": fm.get("id"),
            "title": fm.get("title") or path.stem,
            "type": fm.get("type", "unknown"),
            "domain": fm.get("domain"),
            "layer": fm.get("layer"),
            "tags": fm.get("tags") or [],
            "related": fm.get("related") or [],
        })
    return files


def write_manifest(files):
    manifest = {
        "version": 1,
        "generated_by": "scripts/generate_repomap.py",
        "files": files,
    }
    out = REPO_ROOT / "_meta" / "manifest.yaml"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(
        yaml.safe_dump(manifest, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )
    print(f"✓ wrote {out.relative_to(REPO_ROOT)}  ({len(files)} files)")


def submodule_paths():
    gm = REPO_ROOT / ".gitmodules"
    out = set()
    if gm.exists():
        for line in gm.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("path"):
                out.add(line.split("=", 1)[1].strip())
    return out


# Folders whose contents are runtime/generated and not part of the committed tree.
RUNTIME_DIRS = ("workspace/", "_meta/orchestration/runtime/tasks/",
                "_meta/orchestration/runtime/logs/", "_meta/orchestration/evals/reports/")
SKIP_DIRS = {".git", "__pycache__", "node_modules"}
ALWAYS = ("_meta/manifest.yaml", "docs/RepoMaps.html")  # generated: list even before they exist


def scan_all(md_files):
    """Every visible file in the repo (not only .md) for the visual map."""
    info = {f["path"]: f for f in md_files}
    paths = set(ALWAYS)
    for p in REPO_ROOT.rglob("*"):
        rel = p.relative_to(REPO_ROOT)
        if any(part in SKIP_DIRS for part in rel.parts) or p.is_dir():
            continue
        r = str(rel).replace("\\", "/")
        if p.name == ".gitkeep" or any(r.startswith(d) for d in RUNTIME_DIRS):
            continue
        paths.add(r)
    subs = submodule_paths()
    root = {"n": "MyRepo", "d": 1, "c": []}
    index = {"": root}

    def dirnode(path):
        if path in index:
            return index[path]
        parent, _, name = path.rpartition("/")
        node = {"n": name, "d": 1, "c": []}
        if path in subs:
            node["s"] = 1
        dirnode(parent)["c"].append(node)
        index[path] = node
        return node

    for sp in sorted(subs):
        dirnode(sp)
    for r in sorted(paths):
        parent, _, name = r.rpartition("/")
        node = {"n": name, "x": name.rsplit(".", 1)[-1].lower() if "." in name else ""}
        f = info.get(r)
        if f:
            if f["type"] != "unknown":
                node["ty"] = f["type"]
            if f["title"] and f["title"] != Path(r).stem:
                node["ti"] = str(f["title"])
        dirnode(parent)["c"].append(node)

    def order(n):
        if n.get("d"):
            n["c"].sort(key=lambda c: (not c.get("d"), c["n"].lower()))
            for c in n["c"]:
                order(c)
    order(root)
    return root


def write_html(files):
    import json
    tree = scan_all(files)
    data = json.dumps(tree, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    doc = HTML_TEMPLATE.replace("__DATA__", data).replace("__MD__", str(len(files)))
    out = REPO_ROOT / "docs" / "RepoMaps.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")
    print(f"✓ wrote {out.relative_to(REPO_ROOT)}")


HTML_TEMPLATE = r"""<!doctype html>
<html lang="id"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>RepoMaps</title>
<style>
:root{--bg:#0f1117;--panel:#171a23;--line:#2a2f3d;--text:#e6e8ee;--mut:#8b93a7;--acc:#ff6d5a;--hi:#ffd166;--dot:#262b39;--card:#1d2130}
@media (prefers-color-scheme:light){:root{--bg:#f4f5f8;--panel:#fff;--line:#d9dce6;--text:#1c2030;--mut:#667089;--acc:#e8452f;--hi:#b87800;--dot:#d3d7e3;--card:#fff}}
*{box-sizing:border-box}html,body{height:100%;margin:0}
body{background:var(--bg);color:var(--text);font:14px/1.45 system-ui,-apple-system,Segoe UI,sans-serif;display:flex;flex-direction:column}
header{display:flex;flex-wrap:wrap;gap:.6rem;align-items:center;padding:.6rem 1rem;background:var(--panel);border-bottom:1px solid var(--line)}
h1{font-size:1rem;margin:0 .6rem 0 0}.stat{color:var(--mut);font-size:.8rem}
.tabs{display:flex;background:var(--bg);border:1px solid var(--line);border-radius:8px;overflow:hidden}
.tabs button{border:0;background:none;color:var(--mut);padding:.4rem .9rem;cursor:pointer;font:inherit}
.tabs button[aria-selected=true]{background:var(--acc);color:#fff}
.sp{flex:1}
input[type=search]{background:var(--bg);color:var(--text);border:1px solid var(--line);border-radius:8px;padding:.4rem .7rem;min-width:14rem;font:inherit}
.btn{background:var(--bg);color:var(--text);border:1px solid var(--line);border-radius:8px;padding:.35rem .7rem;cursor:pointer;font:inherit}
.btn:hover{border-color:var(--acc)}
main{flex:1;min-height:0;position:relative}
#treeView{height:100%;overflow:auto;padding:1rem 1.4rem}
#mapView{height:100%;display:none;overflow:hidden;cursor:grab;background-color:var(--bg);background-image:radial-gradient(var(--dot) 1.2px,transparent 1.2px);background-size:22px 22px;touch-action:none}
#mapView.drag{cursor:grabbing}
ul.t{list-style:none;margin:0;padding-left:1.15rem;border-left:1px dashed var(--line)}
#treeRoot{padding-left:0;border:0}
details>summary{cursor:pointer;list-style:none;padding:2px 4px;border-radius:6px;display:flex;align-items:center;gap:.4rem}
details>summary::-webkit-details-marker{display:none}
details>summary:hover,li.f:hover{background:color-mix(in srgb,var(--acc) 12%,transparent)}
li.f{padding:2px 4px 2px 1.4rem;border-radius:6px;display:flex;align-items:center;gap:.4rem}
.ic{width:1.3rem;text-align:center;flex:none}.nm{white-space:nowrap}
.cnt{color:var(--mut);font-size:.72rem;border:1px solid var(--line);border-radius:99px;padding:0 .45rem}
.ti{color:var(--mut);font-size:.8rem;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tag{font-size:.65rem;border-radius:4px;padding:0 .35rem;background:color-mix(in srgb,var(--acc) 18%,transparent);color:var(--acc)}
.gen{font-size:.65rem;border-radius:4px;padding:0 .35rem;background:color-mix(in srgb,var(--hi) 20%,transparent);color:var(--hi)}
mark{background:var(--hi);color:#000;border-radius:3px}
.hid{display:none!important}
svg text{font:12px system-ui,sans-serif;fill:var(--text);pointer-events:none}
.edge{fill:none;stroke-width:2;opacity:.75}
.node rect.c{fill:var(--card);stroke-width:1.6}
.node{cursor:pointer}.node:hover rect.c{filter:brightness(1.25)}
.node .sub{fill:var(--mut);font-size:10px}
.node.match rect.c{stroke:var(--hi)!important;stroke-width:3}
.port{fill:var(--bg);stroke-width:2}
.legend{position:absolute;left:12px;bottom:12px;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:.5rem .7rem;font-size:.75rem;color:var(--mut);display:none}
.ctl{position:absolute;right:12px;top:12px;display:none;gap:.4rem}
.hint{position:absolute;right:12px;bottom:12px;color:var(--mut);font-size:.75rem;display:none}
</style></head><body>
<header>
<h1>🗺️ RepoMaps</h1>
<div class="tabs" role="tablist">
<button role="tab" id="tabTree" aria-selected="true">📁 Struktur Folder</button>
<button role="tab" id="tabMap" aria-selected="false">🧠 Mind Map</button></div>
<span class="stat" id="stat"></span><span class="sp"></span>
<input id="q" type="search" placeholder="Cari file / folder…" aria-label="Cari">
<button class="btn" id="exp">Buka semua</button><button class="btn" id="col">Tutup semua</button>
</header>
<main>
<div id="treeView"><ul class="t" id="treeRoot"></ul></div>
<div id="mapView"><svg id="svg" width="100%" height="100%"><g id="vp"><g id="edges"></g><g id="nodes"></g></g></svg>
<div class="ctl" id="ctl"><button class="btn" id="fit">Fit</button><button class="btn" id="zi">＋</button><button class="btn" id="zo">－</button></div>
<div class="legend" id="legend"></div><div class="hint" id="hint">Seret = geser · scroll = zoom · klik folder = buka/tutup</div></div>
</main>
<script>
const DATA=__DATA__, MD=__MD__;
const $=s=>document.querySelector(s);
const ICON_DIR={'.github':'🐙','_meta':'🧬',scripts:'⚙️',lib:'🧩',docs:'📚',workspace:'🛠️',Text:'📝',Coding:'💻',Image:'🖼️',Audio:'🎧',Video:'🎬',Data:'📊',
Planning:'🧭',PRD:'📋',NFR:'🛡️','Tech-Stack':'🧱',Frontend:'🎨',Backend:'🔌',Database:'🗄️',Infrastructure:'🏗️',Quality:'✅',Security:'🔐',Observability:'📡',
Applications:'📦',Languages:'🔤',Frameworks:'🧰',General:'🔧',orchestration:'🤖',workflows:'🔀',prompts:'💬',roles:'🎭',evals:'🧪',schemas:'📐',templates:'📄',runtime:'⏱️',
'Web-Apps':'🌐','Mobile-Apps':'📱','Desktop-Apps':'🖥️','Game-Dev':'🎮','API-Backend':'🔗','Data-AI':'🧠',Automation:'🤖','Tools-CLI':'⌨️',workflows_:'🔀'};
const ICON_EXT={md:'📝',py:'🐍',yml:'⚙️',yaml:'⚙️',json:'🔣',html:'🌐',txt:'📄',gitignore:'🙈',gitmodules:'🔗'};
function icon(n,open){if(n.d){if(n.s)return'🔗';return ICON_DIR[n.n]||(open?'📂':'📁')}
if(n.n==='README.md')return'📘';if(n.n==='SELECTION-RULES.md')return'🧭';if(n.n==='options-catalog.md')return'🗂️';
if(n.n.startsWith('.'))return ICON_EXT[n.n.slice(1)]||'⚙️';return ICON_EXT[n.x]||'📄'}
const GEN=new Set(['_meta/manifest.yaml','docs/RepoMaps.html']);
function count(n){if(!n.d){n.fc=1;return 1}let t=0;for(const c of n.c)t+=count(c);n.fc=t;return t}
function setPaths(n,p){n.p=p;if(n.d)for(const c of n.c)setPaths(c,p?p+'/'+c.n:c.n)}
count(DATA);setPaths(DATA,'');
$('#stat').textContent=DATA.fc+' file · '+MD+' dokumen .md terindeks';
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
/* ---------- tree view ---------- */
function li(n,depth){
 const nm='<span class="nm">'+esc(n.n)+(n.d?'/':'')+'</span>';
 if(!n.d){const el=document.createElement('li');el.className='f';el.dataset.p=n.p;
  el.innerHTML='<span class="ic">'+icon(n)+'</span>'+nm+(n.ty?'<span class="tag">'+esc(n.ty)+'</span>':'')+(GEN.has(n.p)?'<span class="gen">GENERATED</span>':'')+(n.ti?'<span class="ti">'+esc(n.ti)+'</span>':'');return el}
 const el=document.createElement('li'),d=document.createElement('details');d.open=depth<2;el.dataset.p=n.p;
 const s=document.createElement('summary');
 s.innerHTML='<span class="ic">'+icon(n,d.open)+'</span>'+nm+'<span class="cnt">'+n.fc+'</span>'+(n.s?'<span class="gen">SUBMODULE</span>':'');
 d.appendChild(s);const ul=document.createElement('ul');ul.className='t';for(const c of n.c)ul.appendChild(li(c,depth+1));d.appendChild(ul);
 d.addEventListener('toggle',()=>{const i=s.querySelector('.ic');if(!ICON_DIR[n.n]&&!n.s)i.textContent=d.open?'📂':'📁'});
 el.appendChild(d);return el}
const root=$('#treeRoot');root.appendChild(li(DATA,0));
function setAll(o){document.querySelectorAll('#treeRoot details').forEach(d=>d.open=o);if(!o)root.querySelector('details').open=true}
/* ---------- search ---------- */
let query='';
function doSearch(){query=$('#q').value.trim().toLowerCase();
 root.querySelectorAll('li').forEach(l=>{l.classList.remove('hid');const m=l.querySelector(':scope>.nm,:scope>summary>.nm');if(m)m.innerHTML=esc(m.textContent)});
 if(query){const walk=l=>{const d=l.querySelector(':scope>details');const nm=(l.dataset.p.split('/').pop()||'').toLowerCase();let hit=nm.includes(query);
   if(d){let any=false;d.querySelectorAll(':scope>ul>li').forEach(c=>{if(walk(c))any=true});if(any||hit){d.open=true;l.classList.remove('hid')}else l.classList.add('hid');
     if(hit){const m=l.querySelector(':scope>details>summary>.nm');const t=m.textContent,i=t.toLowerCase().indexOf(query);m.innerHTML=esc(t.slice(0,i))+'<mark>'+esc(t.slice(i,i+query.length))+'</mark>'+esc(t.slice(i+query.length))}
     return any||hit}
   if(!hit){l.classList.add('hid');return false}
   const m=l.querySelector(':scope>.nm');const t=m.textContent,i=t.toLowerCase().indexOf(query);m.innerHTML=esc(t.slice(0,i))+'<mark>'+esc(t.slice(i,i+query.length))+'</mark>'+esc(t.slice(i+query.length));return true};
  walk(root.firstElementChild)}
 if(mapOn){drawMap();fit()}}
$('#q').addEventListener('input',doSearch);
/* ---------- mind map ---------- */
const W=210,H=36,CX=270,RY=46;
const hues=[8,200,140,265,35,175,330,60,95,225,15,300];
const open=new Set(['']);
const svgNS='http://www.w3.org/2000/svg';
let scale=1,tx=40,ty=40,mapOn=false;
function colorOf(n,top){return 'hsl('+hues[top%hues.length]+' 75% 58%)'}
function matches(n){return query&&n.n.toLowerCase().includes(query)}
function hasMatch(n){if(matches(n))return true;return n.d&&n.c.some(hasMatch)}
function drawMap(){
 const nodes=[],edges=[];let row=0;
 const vis=(n,depth,top,parent)=>{const isOpen=n.d&&n.c.length>0&&(open.has(n.p)||(query&&n.c.some(hasMatch)));
  const rec={n,depth,top,parent,open:isOpen};nodes.push(rec);
  if(isOpen){const ys=[];n.c.forEach((c,i)=>{const t=depth===0?i:top;if(query&&!hasMatch(c)&&n.c.some(hasMatch))return;ys.push(vis(c,depth+1,t,rec))});
   rec.y=(ys[0]+ys[ys.length-1])/2}else{rec.y=row++}
  if(parent)edges.push([parent,rec]);return rec.y};
 vis(DATA,0,0,null);
 const g=$('#nodes'),e=$('#edges');g.textContent='';e.textContent='';
 let maxX=0,maxY=0;
 for(const[a,b]of edges){const x1=a.depth*CX+W,y1=a.y*RY+H/2,x2=b.depth*CX,y2=b.y*RY+H/2,dx=(x2-x1)*.55;
  const p=document.createElementNS(svgNS,'path');p.setAttribute('d','M'+x1+' '+y1+'C'+(x1+dx)+' '+y1+' '+(x2-dx)+' '+y2+' '+x2+' '+y2);p.setAttribute('class','edge');p.setAttribute('stroke',colorOf(b.n,b.top));e.appendChild(p)}
 for(const r of nodes){const n=r.n,x=r.depth*CX,y=r.y*RY,col=r.depth?colorOf(n,r.top):'var(--acc)';maxX=Math.max(maxX,x+W);maxY=Math.max(maxY,y+H);
  const gr=document.createElementNS(svgNS,'g');gr.setAttribute('class','node'+(matches(n)?' match':''));gr.setAttribute('transform','translate('+x+' '+y+')');
  const label=(n.n.length>(n.d?20:24)?n.n.slice(0,n.d?19:23)+'…':n.n)+(n.d?'/':'');
  gr.innerHTML='<rect class="c" width="'+W+'" height="'+H+'" rx="10" stroke="'+col+'"/><rect width="5" height="'+H+'" rx="2" fill="'+col+'" x="0"/>'+
   '<text x="16" y="'+(n.d?16:15)+'" style="font-size:14px">'+icon(n,r.open)+'</text><text x="38" y="'+(n.d?16:15)+'" font-weight="600">'+esc(label)+'</text>'+
   '<text class="sub" x="38" y="29">'+(n.d?(n.s?'submodule':n.fc+' file'+(r.open?'':' · klik untuk buka')):(n.ty||n.x||'file'))+'</text>'+
   (r.depth?'<circle class="port" cx="0" cy="'+H/2+'" r="5" stroke="'+col+'"/>':'')+(n.d&&n.c.length?'<circle class="port" cx="'+W+'" cy="'+H/2+'" r="5" stroke="'+col+'"/>'+
   '<text x="'+(W+10)+'" y="'+(H/2+4)+'" style="font-size:11px;fill:'+col+'">'+(r.open?'−':'+'+n.c.length)+'</text>':'');
  const t=document.createElementNS(svgNS,'title');t.textContent=n.p||'root';gr.appendChild(t);
  if(n.d&&n.c.length)gr.addEventListener('click',ev=>{ev.stopPropagation();open.has(n.p)?open.delete(n.p):open.add(n.p);drawMap()});
  g.appendChild(gr)}
 mapSize={w:maxX+80,h:maxY+60};apply()}
let mapSize={w:1,h:1};
function apply(){$('#vp').setAttribute('transform','translate('+tx+' '+ty+') scale('+scale+')')}
function fit(floor){floor=floor||.6;const v=$('#mapView').getBoundingClientRect();scale=Math.max(floor,Math.min(1,v.width/mapSize.w,v.height/mapSize.h));tx=20;ty=Math.max(20,(v.height-mapSize.h*scale)/2);apply()}
function zoom(f,cx,cy){const v=$('#mapView').getBoundingClientRect();cx=cx??v.width/2;cy=cy??v.height/2;const ns=Math.max(.15,Math.min(2.5,scale*f));tx=cx-(cx-tx)*ns/scale;ty=cy-(cy-ty)*ns/scale;scale=ns;apply()}
const mv=$('#mapView');let drag=null;
mv.addEventListener('pointerdown',e=>{drag={x:e.clientX-tx,y:e.clientY-ty};mv.classList.add('drag')});
addEventListener('pointermove',e=>{if(drag){tx=e.clientX-drag.x;ty=e.clientY-drag.y;apply()}});
addEventListener('pointerup',()=>{drag=null;mv.classList.remove('drag')});
mv.addEventListener('wheel',e=>{e.preventDefault();const r=mv.getBoundingClientRect();zoom(e.deltaY<0?1.12:.89,e.clientX-r.left,e.clientY-r.top)},{passive:false});
$('#fit').onclick=fit;$('#zi').onclick=()=>zoom(1.25);$('#zo').onclick=()=>zoom(.8);
const leg=$('#legend');DATA.c.filter(c=>c.d).forEach((c,i)=>{const s=document.createElement('span');s.style.cssText='display:inline-block;margin-right:.7rem';s.innerHTML='<b style="color:'+colorOf(c,i)+'">●</b> '+esc(c.n);leg.appendChild(s)});
/* ---------- tabs ---------- */
function show(map){mapOn=map;$('#treeView').style.display=map?'none':'block';mv.style.display=map?'block':'none';
 for(const id of['ctl','legend','hint'])$('#'+id).style.display=map?(id==='ctl'?'flex':'block'):'none';
 $('#tabTree').setAttribute('aria-selected',!map);$('#tabMap').setAttribute('aria-selected',map);
 if(map){drawMap();fit()}}
$('#tabTree').onclick=()=>show(false);$('#tabMap').onclick=()=>show(true);
$('#exp').onclick=()=>{if(mapOn){(function w(n){if(n.d){open.add(n.p);n.c.forEach(w)}})(DATA);drawMap();fit(.35)}else setAll(true)};
$('#col').onclick=()=>{if(mapOn){open.clear();open.add('');drawMap();fit()}else setAll(false)};
</script></body></html>
"""


if __name__ == "__main__":
    files = scan()
    write_manifest(files)
    write_html(files)
