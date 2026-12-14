import re,sys
live=open('/home/user/favwork/live.py').read()
CSS=re.search(r"CSS=r'''(.*?)'''",live,re.S).group(1)
p='/home/user/carlebach/stories.html';src=open(p).read()
def rep(a,b):
    global src
    assert a in src,a[:60]; src=src.replace(a,b,1)
HEART='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7.5-4.6-9.6-9.3C.9 8.2 3 4.5 6.6 4.5c2.2 0 3.7 1.3 5.4 3.3 1.7-2 3.2-3.3 5.4-3.3 3.6 0 5.7 3.7 4.2 7.2C19.5 16.4 12 21 12 21z"/></svg>'
STAR='<svg viewBox="0 0 24 24"><path d="M12 2.5l2.9 6.2 6.6.7-5 4.5 1.4 6.6L12 17.2l-5.9 3.3 1.4-6.6-5-4.5 6.6-.7z"/></svg>'
rep('</style>',CSS+'</style>')
rep('<div class="lhead"','''<div class="views"><button type="button" class="vt" id="vAll" aria-pressed="true">All<span class="x"> stories</span> <span class="n" id="nAll"></span></button><span class="tipw"><button type="button" class="vt" id="vFav" aria-pressed="false">'''+HEART.replace(' aria-hidden="true"','')+'''<span class="x">My favorites</span><span class="y">Favorites</span> <span class="n" id="nFav">0</span></button><button type="button" class="ib" aria-label="About My favorites" aria-expanded="false">i</button><span class="tip" role="tooltip"><b>Saved in this browser only</b>Your favorites stay on this device and this browser. Clearing your browser data (cache, cookies) erases them. To keep them, tap <i>Share list</i> and save the link.</span></span><span class="vsep" aria-hidden="true"></span><button type="button" class="vt pk" id="vPick" aria-pressed="false">'''+STAR+'''Our picks <span class="n" id="nPick"></span></button><button type="button" class="share" id="shareBtn" hidden><svg viewBox="0 0 24 24"><path d="M4 12v7a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-7M16 6l-4-4-4 4M12 2v13"/></svg>Share list</button></div>
<div class="fnote" id="fnote" hidden>Saved in this browser only. Clearing browser data erases it. Use <b>Share list</b> to keep a copy.</div>
<div class="fnote" id="pnote" hidden>Stories we love most. Tap ♡ on any of them to add it to your own favorites.</div>
<div class="fbar" id="fbar" hidden></div>
<div class="lhead"''')
rep('<footer','''<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-labelledby="shT"><div class="sbox"><h3 id="shT">Share my favorite stories</h3><p id="shSub"></p>
<label for="shName">Your name (shown on the list)</label><input id="shName" placeholder="e.g. Hershel" maxlength="30" autocomplete="off">
<div class="slink" id="shLink"></div>
<div class="sbtns"><button type="button" class="pri" id="shCopy">Copy link</button><a id="shWa" href="#" target="_blank" rel="noopener">WhatsApp</a></div>
<button type="button" class="sclose" id="shClose">Close</button></div></div>
<div class="toast" id="toast" role="status"></div>
<footer''')
rep('const G=["thm","len","occ","typ","lng"];','''const G=["thm","len","occ","typ","lng"];
const HEART='%s';
const FK="shlomochai.sfav";let FAV=[];try{FAV=JSON.parse(localStorage.getItem(FK)||"null")}catch(e){}
if(!Array.isArray(FAV))FAV=[];FAV=FAV.map(String);
const saveF=()=>{try{localStorage.setItem(FK,JSON.stringify(FAV))}catch(e){}};
const sid=i=>String(S[i]&&S[i].id||"");const isF=i=>FAV.includes(sid(i));
st.view="all";st.shared=null;'''%HEART)
rep("const match=s=>{const w=qw();","const match=s=>{if(st.view==='fav'&&!isF(s.i))return false;if(st.view==='shared'&&!st.shared.ids.includes(s.i))return false;if(st.view==='pick'&&!s.pick)return false;const w=qw();")
rep('''return `<li class="song${open?" open":""}" data-i="${s.i}"><button''','''return `<li class="song${open?" open":""}" data-i="${s.i}"><button type="button" class="heart${isF(s.i)?" on":""}" data-h="${s.i}" aria-pressed="${isF(s.i)}" aria-label="${isF(s.i)?"Remove from":"Add to"} my favorites: ${esc(s.en)}">${HEART}</button><button''')
rep('list.innerHTML=vis.length?vis.map(row).join(""):`<li class="empty">No stories match. Try fewer filters or another spelling.</li>`;','ui();list.innerHTML=vis.length?vis.map(row).join(""):(st.view===\'fav\'&&!FAV.length?`<li class="fempty">${HEART}<b>No favorites yet.</b><br>Tap the heart on any story to save it here.</li>`:`<li class="empty">No stories match. Try fewer filters or another spelling.</li>`);')
JS=r'''
const $=id=>document.getElementById(id),fbar=$("fbar");const NP=S.filter(s=>s.pick).length;
if(!NP){$("vPick").style.display="none";document.querySelector(".vsep").style.display="none"}
function ui(){$("nAll").textContent=S.length;$("nFav").textContent=FAV.length;$("nPick").textContent=NP;["All","Fav","Pick"].forEach(k=>$("v"+k).setAttribute("aria-pressed",st.view===k.toLowerCase()));$("shareBtn").hidden=st.view!=="fav";$("shareBtn").disabled=!FAV.length;$("shareBtn").title=FAV.length?"":"Save a story first";$("fnote").hidden=st.view!=="fav";$("pnote").hidden=st.view!=="pick";
 if(st.view==="shared"){const sh=st.shared,n=sh.ids.length,mine=sh.ids.filter(isF).length;
  fbar.hidden=false;fbar.innerHTML=`<div><b>${sh.by?esc(sh.by)+"'s favorite stories":"A shared list"}</b> · ${n} stories</div><div class="sp"><button type="button" class="pri" id="saveAll"${mine===n?" disabled":""}>${mine===n?"All saved ✓":"Save to my favorites"}</button><button type="button" id="exitSh">See all stories</button></div>`}
 else fbar.hidden=true}
const toast=t=>{const e=$("toast");e.textContent=t;e.classList.add("on");clearTimeout(toast.t);toast.t=setTimeout(()=>e.classList.remove("on"),1800)};
const setView=v=>{st.view=v;st.shown=PAGE;st.open=null;draw()};
$("vAll").onclick=()=>setView("all");$("vFav").onclick=()=>setView("fav");$("vPick").onclick=()=>setView("pick");
const closeTips=()=>document.querySelectorAll(".ib").forEach(b=>{b.nextElementSibling.classList.remove("open");b.setAttribute("aria-expanded",false)});
document.querySelectorAll(".ib").forEach(b=>b.onclick=e=>{e.stopPropagation();const t=b.nextElementSibling,o=!t.classList.contains("open");closeTips();t.classList.toggle("open",o);b.setAttribute("aria-expanded",o)});document.addEventListener("click",closeTips);
document.addEventListener("click",e=>{const h=e.target.closest("[data-h]");if(!h)return;e.stopPropagation();const i=+h.dataset.h;if(!sid(i))return;
 if(isF(i))FAV=FAV.filter(x=>x!==sid(i));else FAV.push(sid(i));saveF();toast(isF(i)?"Saved to My favorites":"Removed from My favorites");
 draw();const n=list.querySelector(`[data-h="${i}"]`);if(n&&isF(i)){n.classList.add("pop");setTimeout(()=>n.classList.remove("pop"),180)}},true);
fbar.addEventListener("click",e=>{if(e.target.id==="saveAll"){const add=st.shared.ids.filter(i=>!isF(i));FAV.push(...add.map(sid));saveF();toast(add.length+" stories added to My favorites");draw()}
 if(e.target.id==="exitSh"){st.shared=null;setView("all")}});
/* share link: stories?fav=<sheet #s joined by dots>&by=<name> */
const link=()=>{const by=$("shName").value.trim();return "https://shlomochai.com/stories?fav="+FAV.join(".")+(by?"&by="+encodeURIComponent(by):"")};
const upd=()=>{const l=link(),by=$("shName").value.trim();$("shLink").textContent=l;$("shWa").href="https://wa.me/?text="+encodeURIComponent((by?by+"'s":"My")+" favorite Rabbi Shlomo stories: "+l)};
$("shareBtn").onclick=()=>{$("shSub").textContent=FAV.length+" stories. Anyone with the link sees your list and can save it.";try{$("shName").value=localStorage.getItem("shlomochai.fav.by")||""}catch(e){}upd();$("sheet").classList.add("open");$("shName").focus()};
$("shName").oninput=()=>{upd();try{localStorage.setItem("shlomochai.fav.by",$("shName").value.trim())}catch(e){}};
$("shCopy").onclick=async()=>{try{await navigator.clipboard.writeText(link());toast("Link copied")}catch(e){toast("Copy the link above")}};
const closeSh=()=>$("sheet").classList.remove("open");$("shClose").onclick=closeSh;$("sheet").onclick=e=>{if(e.target.id==="sheet")closeSh()};addEventListener("keydown",e=>{if(e.key==="Escape")closeSh()});
{const p=new URLSearchParams(location.search);if(p.get("fav")){st.shared={ids:p.get("fav").split(".").map(x=>S.findIndex(s=>String(s.id)===x)).filter(n=>n>=0),by:p.get("by")||""};st.view="shared"}}
'''
rep("const placeF=()=>",JS+"const placeF=()=>")
rep('yr:parseInt(g(10))||0,song:g(11),yt,pick:/^y/i.test(g(15))}','yr:parseInt(g(10))||0,song:g(11),yt,pick:/^y/i.test(g(15)),id:g(0)}')
open(p,'w').write(src)
