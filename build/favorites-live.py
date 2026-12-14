import re,base64,sys
IN,OUT=sys.argv[1],sys.argv[2]
src=open(IN).read()
songs=open('/home/user/carlebach/songs.js').read()
#photo=base64.b64encode(open('/home/user/carlebach/photo.jpg','rb').read()).decode()
def rep(a,b,cnt=1):
    global src
    assert src.count(a)>=1,a[:60]
    src=src.replace(a,b,cnt)
CSS=r'''
/* ===== Favorites ===== */
.vt .y{display:none}@media(max-width:600px){.vt .x{display:none}.vt .y{display:inline}.views{flex-wrap:nowrap}.vsep{margin-inline:1px}#nPick{display:none}}
.song .arrow{display:none}
.tipw{position:relative;display:inline-flex}
.ib{all:unset;cursor:pointer;position:absolute;top:-5px;right:-4px;width:15px;height:15px;border-radius:50%;background:var(--bg);border:1px solid var(--line);color:#a08655;font:italic 700 10px/1 Georgia,serif;display:grid;place-items:center;opacity:.85}.ib:hover{opacity:1;color:var(--gold)}.ib::after{content:"";position:absolute;inset:-12px}
.ib:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
.tip{display:none;position:absolute;top:calc(100% + 10px);left:-60px;z-index:15;width:270px;background:var(--deep);color:#f3e6cf;border-radius:10px;padding:10px 12px;font-size:13.5px;line-height:1.4;box-shadow:0 6px 18px rgba(0,0,0,.3)}
.tip b{display:block;color:#f0c96a;margin-bottom:2px}
.tip::before{content:"";position:absolute;top:-6px;left:120px;width:12px;height:12px;background:var(--deep);transform:rotate(45deg)}
@media(hover:hover){.tipw:hover .tip{display:block}}.tip.open{display:block}
.vt.pk svg{fill:#c8932e;stroke:#9a6212;stroke-width:1.2}.vt.pk{background:linear-gradient(100deg,#f8e7b8,#f1d58c);border-color:#dcb867;color:#4a2e08}.vt.pk .n{color:#7a5a20}.vt.pk[aria-pressed=true]{background:linear-gradient(100deg,#241810,#5e3d17);border-color:#241810}.vsep{width:1px;height:22px;background:var(--line);margin-inline:4px}
.fnote{font-size:12.5px;color:var(--dim);margin:-2px 0 8px}
.fnote[hidden]{display:none}

.lhead{padding-inline-end:50px!important}@media(max-width:600px){.lhead{padding-inline-end:40px!important}}
.song{position:relative}
.song>button:not(.heart){padding-inline-end:50px!important}.lbtn{display:inline-flex;align-items:center;gap:6px;margin:10px 8px 0 0;padding:6px 14px;border-radius:999px;font:700 13.5px Assistant,sans-serif;background:#fff;color:var(--ink);border:1px solid var(--line);cursor:pointer;vertical-align:middle}.lbtn svg{width:14px;height:14px;fill:none;stroke:#5e3d17;stroke-width:2}.lbtn.on{background:#f3e8d2;border-color:#c9a86a}.lbtn.on svg{fill:#8a5d26}.vt.lr svg{fill:#8a5d26;stroke:#5e3d17;stroke-width:1.5}.hbig.bm.on svg{fill:#8a5d26}
.song>button.heart{all:unset;box-sizing:border-box;position:absolute;right:8px;top:4px;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;cursor:pointer;color:#b09366;z-index:2}
.heart svg{width:19px;height:19px;fill:none;stroke:currentColor;stroke-width:2;transition:transform .15s}
.heart:hover{color:var(--gold);background:#f6efe1}
.heart.on{color:#b3741a}.heart.on svg{fill:#d39a2c;stroke:#9a6212}
.heart.pop svg{transform:scale(1.3)}
.heart:focus-visible{outline:2px solid var(--gold)}
.views{display:flex;gap:6px;align-items:center;flex-wrap:wrap;margin:0 0 8px}
.vt{all:unset;box-sizing:border-box;cursor:pointer;display:inline-flex;align-items:center;gap:6px;padding:6px 14px;min-height:36px;border-radius:999px;font:700 14px Assistant,sans-serif;color:var(--ink);background:#fff;border:1px solid var(--line)}
.vt svg{width:15px;height:15px;fill:#d39a2c;stroke:#9a6212;stroke-width:2}
.vt .n{font-weight:600;color:var(--dim);font-size:13px}
.vt[aria-pressed=true]{background:var(--deep);color:#fbf3e2;border-color:var(--deep)}.vt[aria-pressed=true] .n{color:#e9cf8e}
.vt:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
.share{margin-inline-start:auto;display:inline-flex;align-items:center;gap:6px;cursor:pointer;border:0;border-radius:999px;padding:6px 14px;min-height:36px;font:700 14px Assistant,sans-serif;background:var(--gold);color:#fff}
.share svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:2.2}
.share[hidden]{display:none}.share:disabled{background:#e8dcc4;color:#9b8a6a;cursor:not-allowed}
.fbar{display:flex;align-items:center;gap:10px;flex-wrap:wrap;background:#fff8e6;border:1px solid #e3cf9f;border-radius:12px;padding:10px 14px;margin:0 0 8px;font-size:14px;color:var(--dim)}
.fbar b{font:700 17px "Frank Ruhl Libre",serif;color:var(--ink)}
.fbar .sp{margin-inline-start:auto;display:flex;gap:6px;flex-wrap:wrap}
.fbar button{cursor:pointer;border-radius:999px;padding:6px 14px;min-height:36px;font:700 13.5px Assistant,sans-serif;border:1px solid var(--line);background:#fff;color:var(--ink)}
.fbar button.pri{background:var(--gold);border-color:var(--gold);color:#fff}
.fbar[hidden]{display:none}
.fempty{padding:28px 16px;text-align:center;color:var(--dim);background:#fff;border:1px dashed var(--line);border-radius:12px;list-style:none}
.fempty svg{width:28px;height:28px;fill:none;stroke:#b3741a;stroke-width:2;display:block;margin:0 auto 6px}
.sheet{position:fixed;inset:0;z-index:30;background:rgba(20,12,6,.45);display:none;align-items:center;justify-content:center;padding:16px}
.sheet.open{display:flex}
.sbox{background:#fff;border-radius:16px;max-width:420px;width:100%;padding:18px 18px 16px;box-shadow:0 12px 40px rgba(0,0,0,.3)}
.sbox h3{margin:0 0 2px;font:700 21px "Frank Ruhl Libre",serif}
.sbox p{margin:0 0 12px;color:var(--dim);font-size:14px}
.sbox label{display:block;font-size:13px;font-weight:700;color:var(--dim);margin-bottom:4px}
.sbox input{width:100%;font:inherit;font-size:16px;border:1px solid var(--line);border-radius:10px;padding:9px 12px}
.slink{margin:10px 0 12px;font-size:13px;background:#f6f2ea;border-radius:8px;padding:8px 10px;color:var(--dim);overflow-wrap:anywhere}
.sbtns{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.sbtns a,.sbtns button{display:flex;align-items:center;justify-content:center;gap:6px;min-height:44px;border-radius:10px;font:700 15px Assistant,sans-serif;text-decoration:none;cursor:pointer;border:1px solid var(--line);background:#fff;color:var(--ink)}
.sbtns .pri{background:var(--gold);border-color:var(--gold);color:#fff}
.sclose{margin-top:8px;width:100%;background:none;border:0;color:var(--dim);font:600 14px Assistant,sans-serif;min-height:40px;cursor:pointer}
.toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%) translateY(20px);opacity:0;z-index:40;background:var(--deep);color:#fbf3e2;padding:10px 18px;border-radius:999px;font-weight:600;font-size:14px;transition:.2s;pointer-events:none}
.toast.on{opacity:1;transform:translateX(-50%)}
.sph .hbig{display:inline-flex;align-items:center;gap:6px;margin-top:10px;cursor:pointer;border:1px solid var(--line);background:#fff;border-radius:999px;padding:6px 14px;font:700 14px Assistant,sans-serif;color:var(--ink)}
.sph .hbig svg{width:16px;height:16px;fill:none;stroke:#9a6212;stroke-width:2}.sph .hbig.on svg{fill:#d39a2c}
.sbar2 button{all:unset;cursor:pointer;margin-inline-start:10px;padding:1px 10px;border:1px solid #f0c96a;border-radius:999px;color:#f0c96a;font-size:12px}
@media(min-width:601px){.song>button.heart{top:3px}}
@media(max-width:600px){.tip{left:-30px;width:250px}.tip::before{left:80px}.song>button:not(.heart){padding-inline-end:40px!important}.lbtn{font-size:13px;padding:5px 12px}.song>button.heart{right:4px;top:0;width:32px;height:30px}.heart svg{width:17px;height:17px}
.views{gap:4px;margin-bottom:6px}.vt,.share{min-height:32px;padding:4px 8px;font-size:12.5px;gap:4px}.vt svg{width:13px;height:13px}#nAll{display:none}.vt .n{font-size:11.5px}.fbar{padding:8px 10px;gap:6px}.fbar b{font-size:15px}.fbar .sp{margin-inline-start:0;width:100%}.fbar .sp button{flex:1}}
'''
rep('</style>',CSS+'</style>')
# SAMPLE bar

# views row above list
rep('<div class="lhead"','''<div class="views"><button type="button" class="vt" id="vAll" aria-pressed="true">All<span class="x"> songs</span> <span class="n" id="nAll"></span></button><span class="tipw"><button type="button" class="vt" id="vFav" aria-pressed="false"><svg viewBox="0 0 24 24"><path d="M12 21s-7.5-4.6-9.6-9.3C.9 8.2 3 4.5 6.6 4.5c2.2 0 3.7 1.3 5.4 3.3 1.7-2 3.2-3.3 5.4-3.3 3.6 0 5.7 3.7 4.2 7.2C19.5 16.4 12 21 12 21z"/></svg><span class="x">My favorites</span><span class="y">Favorites</span> <span class="n" id="nFav">0</span></button><button type="button" class="ib" id="fInfo" aria-label="About My favorites" aria-expanded="false">i</button><span class="tip" id="fTip" role="tooltip"><b>Saved in this browser only</b>Your favorites stay on this device and this browser. Clearing your browser data (cache, cookies) erases them. To keep them, tap <i>Share list</i> and save the link.</span></span><span class="tipw"><button type="button" class="vt lr" id="vLrn" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h12v18l-6-4.5L6 21z"/></svg>To learn <span class="n" id="nLrn">0</span></button><button type="button" class="ib" aria-label="About To learn" aria-expanded="false">i</button><span class="tip" role="tooltip"><b>Saved in this browser only</b>Songs you want to learn stay on this device and this browser. Clearing your browser data (cache, cookies) erases them. To keep them, tap <i>Share list</i> and save the link.</span></span><span class="vsep" aria-hidden="true"></span><button type="button" class="vt pk" id="vPick" aria-pressed="false"><svg viewBox="0 0 24 24"><path d="M12 2.5l2.9 6.2 6.6.7-5 4.5 1.4 6.6L12 17.2l-5.9 3.3 1.4-6.6-5-4.5 6.6-.7z"/></svg>Our picks <span class="n" id="nPick"></span></button><button type="button" class="share" id="shareBtn" hidden><svg viewBox="0 0 24 24"><path d="M4 12v7a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-7M16 6l-4-4-4 4M12 2v13"/></svg>Share list</button></div>
<div class="fnote" id="fnote" hidden>Saved in this browser only. Clearing browser data erases it. Use <b>Share list</b> to keep a copy.</div>
<div class="fnote" id="pnote" hidden>Songs we love most. Tap ♡ on any of them to add it to your own favorites.</div>
<div class="fbar" id="fbar" hidden></div>
<div class="lhead"''')
rep('<footer','''<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-labelledby="shT"><div class="sbox"><h3 id="shT">Share my favorites</h3><p id="shSub"></p>
<label for="shName">Your name (shown on the list)</label><input id="shName" placeholder="e.g. Hershel" maxlength="30" autocomplete="off">
<div class="slink" id="shLink"></div>
<div class="sbtns"><button type="button" class="pri" id="shCopy">Copy link</button><a id="shWa" href="#" target="_blank" rel="noopener">WhatsApp</a></div>
<button type="button" class="sclose" id="shClose">Close</button></div></div>
<div class="toast" id="toast" role="status"></div>
<footer''')
HEART='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7.5-4.6-9.6-9.3C.9 8.2 3 4.5 6.6 4.5c2.2 0 3.7 1.3 5.4 3.3 1.7-2 3.2-3.3 5.4-3.3 3.6 0 5.7 3.7 4.2 7.2C19.5 16.4 12 21 12 21z"/></svg>'
# state + favorites store (after st definition)
rep('const esc=s=>','''const HEART='%s';
const BM='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h12v18l-6-4.5L6 21z"/></svg>';
const FK="shlomochai.fav";let FAV=[];try{FAV=JSON.parse(localStorage.getItem(FK)||"null")}catch(e){}
if(!Array.isArray(FAV))FAV=[];FAV=FAV.map(String);
const saveF=()=>{try{localStorage.setItem(FK,JSON.stringify(FAV))}catch(e){}};
const sid=i=>String(S[i]&&S[i].id||"");const isF=i=>FAV.includes(sid(i));
const LK="shlomochai.learn";let LRN=[];try{LRN=JSON.parse(localStorage.getItem(LK)||"null")}catch(e){}
if(!Array.isArray(LRN))LRN=[];LRN=LRN.map(String);
const saveL=()=>{try{localStorage.setItem(LK,JSON.stringify(LRN))}catch(e){}};
const isL=i=>LRN.includes(sid(i));
const LIST=v=>v==="learn"?LRN:FAV;
st.view="all";st.shared=null;
const PICKS=S.filter(s=>s.pk).map(s=>s.i);/* sheet column T "Our pick" = Y */
const esc=s=>'''%HEART)
# match: view filter
rep("const match=s=>{const w=qw();","const match=s=>{if(st.view==='fav'&&!isF(s.i))return false;if(st.view==='shared'&&!st.shared.ids.includes(s.i))return false;if(st.view==='learn'&&!isL(s.i))return false;if(st.view==='pick'&&!PICKS.includes(s.i))return false;const w=qw();")
# heart in row
rep('''return `<li class="song${open?" open":""}" data-i="${s.i}"><button''','''return `<li class="song${open?" open":""}" data-i="${s.i}"><button type="button" class="heart${isF(s.i)?" on":""}" data-h="${s.i}" aria-pressed="${isF(s.i)}" aria-label="${isF(s.i)?"Remove from":"Add to"} my favorites: ${esc(s.en)}">${HEART}</button><button''')
# draw: views ui + empty states
rep("list.innerHTML=vis.length?vis.map(row).join(\"\"):`<li class=\"empty\">No songs match. Try fewer filters or another spelling.</li>`;",
"""ui();list.innerHTML=vis.length?vis.map(row).join(""):(st.view==='learn'&&!LRN.length?`<li class="fempty">${BM}<b>Nothing to learn yet.</b><br>Open any song and tap <b>Add to To learn</b>.</li>`:st.view==='fav'&&!FAV.length?`<li class="fempty">${HEART}<b>No favorites yet.</b><br>Tap the heart on any song to save it here.</li>`:`<li class="empty">No songs match. Try fewer filters or another spelling.</li>`);""")
rep('<a class="full" href="#song-${s.i}">Full song page →</a></div></div></li>`}','<a class="full" href="#song-${s.i}">Full song page →</a><button type="button" class="lbtn${isL(s.i)?" on":""}" data-l="${s.i}" aria-pressed="${isL(s.i)}">${BM}${isL(s.i)?"On To learn":"Add to To learn"}</button></div></div></li>`}')
# song page heart
rep('''<div class="he" lang="he">${esc(s.he)}</div></div>
 <div class="spg">''','''<div class="he" lang="he">${esc(s.he)}</div><button type="button" class="hbig${isF(s.i)?" on":""}" data-h="${s.i}" aria-pressed="${isF(s.i)}">${HEART}${isF(s.i)?"In my favorites":"Add to favorites"}</button> <button type="button" class="hbig bm${isL(s.i)?" on":""}" data-l="${s.i}" aria-pressed="${isL(s.i)}">${BM}${isL(s.i)?"On my To learn list":"Add to To learn"}</button></div>
 <div class="spg">''')
JS=r'''
const $=id=>document.getElementById(id),fbar=$("fbar");
function ui(){$("nAll").textContent=S.length;$("nFav").textContent=FAV.length;$("vAll").setAttribute("aria-pressed",st.view==="all");$("vFav").setAttribute("aria-pressed",st.view==="fav");$("vPick").setAttribute("aria-pressed",st.view==="pick");$("nPick").textContent=PICKS.length;$("fnote").hidden=!["fav","learn"].includes(st.view);$("pnote").hidden=st.view!=="pick";$("nLrn").textContent=LRN.length;$("vLrn").setAttribute("aria-pressed",st.view==="learn");$("shareBtn").hidden=!["fav","learn"].includes(st.view);$("shareBtn").disabled=!LIST(st.view).length;$("shareBtn").title=FAV.length?"":"Save a song first";
 if(st.view==="shared"){const sh=st.shared,n=sh.ids.filter(i=>S[i]).length,isIn=sh.kind==="learn"?isL:isF,mine=sh.ids.filter(isIn).length;
  fbar.hidden=false;fbar.innerHTML=`<div><b>${sh.by?esc(sh.by)+"'s "+(sh.kind==="learn"?"songs to learn":"favorites"):"A shared list"}</b> · ${n} songs</div><div class="sp"><button type="button" class="pri" id="saveAll"${mine===n?" disabled":""}>${mine===n?"All saved ✓":(sh.kind==="learn"?"Save to my To learn":"Save to my favorites")}</button><button type="button" id="exitSh">See all songs</button></div>`}
 else fbar.hidden=true}
const toast=t=>{const e=$("toast");e.textContent=t;e.classList.add("on");clearTimeout(toast.t);toast.t=setTimeout(()=>e.classList.remove("on"),1800)};
const setView=v=>{st.view=v;st.shown=PAGE;st.open=null;draw()};
$("vAll").onclick=()=>setView("all");$("vFav").onclick=()=>setView("fav");$("vPick").onclick=()=>setView("pick");$("vLrn").onclick=()=>setView("learn");
const closeTips=()=>document.querySelectorAll(".ib").forEach(b=>{b.nextElementSibling.classList.remove("open");b.setAttribute("aria-expanded",false)});
document.querySelectorAll(".ib").forEach(b=>b.onclick=e=>{e.stopPropagation();const t=b.nextElementSibling,o=!t.classList.contains("open");closeTips();t.classList.toggle("open",o);b.setAttribute("aria-expanded",o)});document.addEventListener("click",closeTips);
document.addEventListener("click",e=>{const h=e.target.closest("[data-h]");if(!h)return;e.stopPropagation();const i=+h.dataset.h;
 if(!sid(i))return;if(isF(i))FAV=FAV.filter(x=>x!==sid(i));else FAV.push(sid(i));saveF();toast(isF(i)?"Saved to My favorites":"Removed from My favorites");
 if(document.body.classList.contains("songview"))songPage(i);else{draw();const n=list.querySelector(`[data-h="${i}"]`);if(n&&isF(i)){n.classList.add("pop");setTimeout(()=>n.classList.remove("pop"),180)}}},true);
document.addEventListener("click",e=>{const h=e.target.closest("[data-l]");if(!h)return;e.stopPropagation();const i=+h.dataset.l;
 if(!sid(i))return;if(isL(i))LRN=LRN.filter(x=>x!==sid(i));else LRN.push(sid(i));saveL();toast(isL(i)?"Added to To learn":"Removed from To learn");
 if(document.body.classList.contains("songview"))songPage(i);else draw()},true);
fbar.addEventListener("click",e=>{if(e.target.id==="saveAll"){const L=st.shared.kind==="learn";const add=st.shared.ids.filter(i=>S[i]&&!(L?isL:isF)(i));(L?LRN:FAV).push(...add.map(sid));L?saveL():saveF();toast(add.length+" songs added to "+(L?"To learn":"My favorites"));draw()}
 if(e.target.id==="exitSh"){st.shared=null;setView("all")}});
/* share link: ?fav=<sheet #s joined by dots>&by=<name>. SAMPLE uses list positions as ids. */
const link=()=>{const by=$("shName").value.trim();return "https://shlomochai.com/?"+(st.view==="learn"?"learn=":"fav=")+LIST(st.view).join(".")+(by?"&by="+encodeURIComponent(by):"")};
const upd=()=>{const l=link(),by=$("shName").value.trim();$("shLink").textContent=l;$("shWa").href="https://wa.me/?text="+encodeURIComponent((by?by+"'s":"My")+(st.view==="learn"?" Carlebach songs to learn: ":" favorite Carlebach songs: ")+l)};
$("shareBtn").onclick=()=>{$("shT").textContent=st.view==="learn"?"Share my To learn list":"Share my favorites";$("shSub").textContent=LIST(st.view).length+" songs. Anyone with the link sees your list and can save it.";try{$("shName").value=localStorage.getItem(FK+".by")||""}catch(e){}upd();$("sheet").classList.add("open");$("shName").focus()};
$("shName").oninput=()=>{upd();try{localStorage.setItem(FK+".by",$("shName").value.trim())}catch(e){}};
$("shCopy").onclick=async()=>{try{await navigator.clipboard.writeText(link());toast("Link copied")}catch(e){toast("Copy the link above")}};
const closeSh=()=>$("sheet").classList.remove("open");$("shClose").onclick=closeSh;$("sheet").onclick=e=>{if(e.target.id==="sheet")closeSh()};addEventListener("keydown",e=>{if(e.key==="Escape")closeSh()});
const openShared=(ids,by,kind)=>{st.shared={ids,by,kind};st.view="shared";st.shown=PAGE;st.open=null;draw();$("list").scrollIntoView({behavior:"smooth",block:"start"})};
{const p=new URLSearchParams(location.search);const k=p.get("learn")?"learn":"fav";if(p.get(k)){openShared(p.get(k).split(".").map(x=>S.findIndex(s=>String(s.id)===x)).filter(n=>n>=0),p.get("by")||"",k)}}
if(!PICKS.length){$("vPick").style.display="none";document.querySelector(".vsep").style.display="none"}
'''
rep("draw();route();",JS+"draw();route();")
# inline data + photo, drop live fetch


rep('if(R[0].length>18)s.pp=/^(y|yes)$/i.test(g(18))?1:0;','if(R[0].length>18)s.pp=/^(y|yes)$/i.test(g(18))?1:0;s.id=g(0);if(/^(y|yes)$/i.test(g(19)))s.pk=1;')

open(OUT,'w').write(src)
