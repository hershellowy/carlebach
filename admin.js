/* Shlomo Chai admin editor. Loaded only in a browser that signed in at /admin.
   The page sets window.__adm = {tab, noun, fields, S, rebuild(headers,row), update(i,obj)}.
   Saves go to the Google Apps Script in admin/Code.gs, which writes the sheet. */
{
const K="shlomochai.admin",C=window.SC_ADMIN||{},A=window.__adm;
let ses=null;try{ses=JSON.parse(localStorage.getItem(K)||"null")}catch(e){}
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const $=id=>document.getElementById(id);
const toast=t=>{const e=$("toast");if(!e)return;e.textContent=t;e.classList.add("on");clearTimeout(toast.t);toast.t=setTimeout(()=>e.classList.remove("on"),2600)};
if(A&&ses&&C.scriptUrl){
document.head.insertAdjacentHTML("beforeend",`<style>
body.admin .ebtn{display:inline-flex}
.ebtn{font:700 14px Assistant,sans-serif;background:#1f5f3a;color:#fff;border:0;border-radius:10px;padding:8px 14px;min-height:40px;cursor:pointer;align-items:center;gap:6px}
.abar{position:fixed;left:12px;bottom:12px;z-index:30;background:#1f5f3a;color:#fff;border-radius:14px;padding:6px 6px 6px 14px;display:flex;align-items:center;gap:8px;box-shadow:0 6px 20px rgba(0,0,0,.25);font-size:14px}
.abar a,.abar button{font:700 14px Assistant,sans-serif;border:0;border-radius:10px;padding:8px 12px;cursor:pointer;background:#fff;color:#1f5f3a;text-decoration:none}
.abar .ghost{background:transparent;color:#d8f0e0}
.abar.off{background:#7a4e08}
.ed{position:fixed;inset:0;z-index:50;display:none;background:rgba(18,12,6,.45)}
.ed.on{display:block}
.edp{position:absolute;top:0;right:0;bottom:0;width:min(520px,100%);background:#fff;display:flex;flex-direction:column;box-shadow:-8px 0 30px rgba(0,0,0,.25);color:#120c06}
.edh{padding:14px 18px;border-bottom:1px solid #e6dcc8}
.edh h3{margin:0;font:700 20px "Frank Ruhl Libre",serif}
.edh small{color:#43351f}
.edb{overflow:auto;padding:6px 18px 18px;flex:1}
.edb .wait{padding:40px 0;text-align:center;color:#43351f}
.edb .hid{background:#fbefd5;border-radius:10px;padding:8px 12px;margin-top:12px;font-size:14px}
.edb h4{margin:18px 0 8px;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#7a4e08}
.fl{display:block;margin:0 0 12px}.fl>span{display:block;font-weight:700;font-size:14px;margin-bottom:4px}
.fl input,.fl select,.fl textarea{width:100%;font:16px Assistant,sans-serif;border:1px solid #cdbb98;border-radius:10px;padding:9px 11px;background:#fff;color:#120c06}
.fl textarea{min-height:70px;resize:vertical}
.fl.chg>input,.fl.chg>select,.fl.chg>textarea,.fl.chg .tg{outline:2px solid #e0a52c;outline-offset:1px;border-radius:10px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.tg{display:flex;flex-wrap:wrap;gap:6px}
.tg button{font:600 14px Assistant,sans-serif;border:1px solid #cdbb98;background:#fff;color:#43351f;border-radius:999px;padding:6px 11px;cursor:pointer}
.tg button.on{background:#ecd29a;border-color:#7a4e08;color:#120c06}
.tg button.on::before{content:"✓ "}
.newtag{display:flex;gap:6px;margin-top:8px}.newtag input{flex:1;font:16px Assistant,sans-serif;border:1px solid #cdbb98;border-radius:10px;padding:9px 11px}
.newtag button{font:700 14px Assistant,sans-serif;border:0;border-radius:10px;padding:8px 12px;background:#120c06;color:#fff;cursor:pointer}
.sw{display:flex;align-items:center;justify-content:space-between;gap:10px;border:1px solid #e6dcc8;border-radius:10px;padding:9px 12px;cursor:pointer}
.sw>span{margin:0!important}
.sw input{width:20px;height:20px;accent-color:#1f5f3a}
.sw.chg{outline:2px solid #e0a52c}
.edf{display:flex;gap:8px;padding:12px 18px;border-top:1px solid #e6dcc8;background:#faf7f0}
.edf .save{flex:1;font:700 16px Assistant,sans-serif;background:#1f5f3a;color:#fff;border:0;border-radius:12px;min-height:46px;cursor:pointer}
.edf .save:disabled{opacity:.45;cursor:default}
.edf .cancel{font:700 16px Assistant,sans-serif;background:#fff;border:1px solid #cdbb98;border-radius:12px;padding:0 18px;cursor:pointer;color:#120c06}
@media (max-width:640px){.two{grid-template-columns:1fr}.abar{left:8px;bottom:8px}}
</style>`);
const N=A.noun||"song";
document.body.insertAdjacentHTML("beforeend",`<div class="abar" id="abar"><span>✎ <b>Admin</b></span><button type="button" id="addRow">＋ Add ${N}</button><button type="button" class="ghost" id="aOut">Sign out</button></div>
<div class="ed" id="ed" role="dialog" aria-modal="true" aria-labelledby="edT"><div class="edp"><div class="edh"><h3 id="edT"></h3><small id="edS"></small></div><div class="edb" id="edB"></div><div class="edf"><button type="button" class="cancel" id="edX">Cancel</button><button type="button" class="save" id="edV" disabled>Save to sheet</button></div></div></div>`);
const signedOut=()=>{try{localStorage.removeItem(K)}catch(e){}document.body.classList.remove("admin");$("abar").className="abar off";$("abar").innerHTML=`<span>Admin sign-in ended</span><a href="/admin">Sign in again</a>`};
if(ses.exp<Date.now())signedOut();else document.body.classList.add("admin");
const api=async body=>{const r=await fetch(C.scriptUrl,{method:"POST",body:JSON.stringify({...body,session:ses.session,tab:A.tab})});const j=await r.json();if(!j.ok){if(j.error==="SIGNED_OUT"){signedOut();closeEd()}throw new Error(j.error==="SIGNED_OUT"?"Your admin sign-in ended. Sign in again.":j.error)}return j};
const F=A.fields,FK=F.filter(f=>f.h);
const list=f=>f.t==="tags"||f.t==="sel";
let ED=null;const edB=$("edB");
const val=(H,row,h)=>{const c=H.indexOf(h);return c<0?"":String(row[c]??"").trim()};
const norm=(f,v)=>f.t==="tags"?v.split(",").map(x=>x.trim()).filter(Boolean):f.t==="sw"?/^(y|yes)$/i.test(v):v;
const out=(f,v)=>f.t==="tags"?v.join(", "):f.t==="sw"?(v?"Y":""):String(v).trim();
async function openEd(i){const isNew=i==null,s=isNew?null:A.S[i];
 ED={i,isNew,v:{},o:{},opts:{},H:null};
 $("edT").textContent=(isNew?"Add ":"Edit ")+N;$("edS").textContent=isNew?"New row at the bottom of the "+A.tab+" tab":A.tab+" row #"+s.id+" · "+s.en;
 edB.innerHTML='<p class="wait">Loading from the sheet…</p>';$("edV").disabled=true;$("ed").classList.add("on");
 try{const j=await api({action:"get",id:isNew?"":s.id,fields:FK.filter(list).map(f=>f.h)});if(!ED)return;
  ED.H=j.headers;ED.opts=j.options||{};for(const f of FK){ED.v[f.h]=norm(f,val(j.headers,j.row,f.h));ED.o[f.h]=JSON.parse(JSON.stringify(ED.v[f.h]))}
  render()}catch(e){edB.innerHTML=`<p class="wait">Couldn't load: ${esc(e.message)}</p>`}}
function render(){let h="",open=false;const close=()=>{if(open){h+="</div>";open=false}};
 for(const f of F){if(f.g){close();h+=`<h4>${esc(f.g)}</h4>`;continue}
  if(!ED.H.includes(f.h))continue;
  const v=ED.v[f.h],id="f"+FK.indexOf(f),l=esc(f.l||f.h);
  if(f.half&&!open){h+='<div class="two">';open=true}else if(!f.half)close();
  if(f.t==="tags"){const all=[...new Set([...(ED.opts[f.h]||[]),...v])];h+=`<div class="fl" data-k="${esc(f.h)}"><span>${l}</span><div class="tg">${all.map(o=>`<button type="button" class="${v.includes(o)?"on":""}" data-o="${esc(o)}">${esc(o)}</button>`).join("")}</div><div class="newtag"><input placeholder="New ${esc((f.l||f.h).toLowerCase().replace(/s$/,""))}" maxlength="40" aria-label="New value for ${l}"><button type="button" class="ntag">Add</button></div></div>`}
  else if(f.t==="sw")h+=`<label class="sw fl" data-k="${esc(f.h)}"><span>${l}</span><input type="checkbox" id="${id}" ${v?"checked":""}></label>`;
  else if(f.t==="sel"){const all=[...new Set([...(ED.opts[f.h]||[]),...(v?[v]:[])])];h+=`<label class="fl" data-k="${esc(f.h)}"><span>${l}</span><select id="${id}"><option value="">—</option>${all.map(o=>`<option ${o===v?"selected":""}>${esc(o)}</option>`).join("")}</select></label>`}
  else if(f.t==="area")h+=`<label class="fl" data-k="${esc(f.h)}"><span>${l}</span><textarea id="${id}">${esc(v)}</textarea></label>`;
  else h+=`<label class="fl" data-k="${esc(f.h)}"><span>${l}</span><input id="${id}" value="${esc(v)}"${f.dir?` dir="${f.dir}" lang="he"`:""}></label>`}
 close();if(A.hint)h+=`<p class="hid">${esc(A.hint)}</p>`;
 const sc=edB.scrollTop;edB.innerHTML=h;edB.scrollTop=sc;dirty()}
const changed=()=>FK.filter(f=>ED.H&&ED.H.includes(f.h)&&JSON.stringify(ED.v[f.h])!==JSON.stringify(ED.o[f.h]));
function dirty(){const ch=changed();for(const f of FK){const el=edB.querySelector(`[data-k="${CSS.escape(f.h)}"]`);if(el)el.classList.toggle("chg",ch.includes(f))}
 const n=ch.length,b=$("edV");b.disabled=!n||(ED.isNew&&!String(ED.v[A.nameField||"English"]||"").trim());b.textContent=n?`Save ${n} change${n>1?"s":""} to sheet`:"Save to sheet"}
edB.addEventListener("input",e=>{const el=e.target.closest("[data-k]");if(!el||e.target.closest(".newtag"))return;const f=FK.find(x=>x.h===el.dataset.k);if(!f||f.t==="tags")return;ED.v[f.h]=f.t==="sw"?e.target.checked:e.target.value;dirty()});
edB.addEventListener("change",e=>{if(e.target.tagName==="SELECT"||e.target.type==="checkbox")edB.dispatchEvent(new Event("input",{bubbles:true}))});
const addTag=(box)=>{const inp=box.querySelector(".newtag input"),v=inp.value.trim().replace(/,/g," ");if(!v)return;const f=FK.find(x=>x.h===box.dataset.k);if(!ED.v[f.h].includes(v))ED.v[f.h].push(v);if(!(ED.opts[f.h]||[]).includes(v))(ED.opts[f.h]=ED.opts[f.h]||[]).push(v);render();toast("“"+v+"” added. It's saved with the "+N)};
edB.addEventListener("keydown",e=>{if(e.key==="Enter"&&e.target.closest(".newtag")){e.preventDefault();addTag(e.target.closest("[data-k]"))}});
edB.addEventListener("click",e=>{const t=e.target.closest(".tg button");if(t){const f=FK.find(x=>x.h===t.closest("[data-k]").dataset.k),o=t.dataset.o,a=ED.v[f.h];a.includes(o)?a.splice(a.indexOf(o),1):a.push(o);t.classList.toggle("on");dirty();return}
 if(e.target.classList.contains("ntag"))addTag(e.target.closest("[data-k]"))});
const closeEd=()=>{$("ed").classList.remove("on");ED=null};
$("edX").onclick=closeEd;$("ed").addEventListener("click",e=>{if(e.target.id==="ed")closeEd()});
addEventListener("keydown",e=>{if(e.key==="Escape"&&ED)closeEd()});
$("edV").onclick=async()=>{const b=$("edV"),ch=changed();if(!ch.length)return;b.disabled=true;b.textContent="Saving…";
 const values=Object.fromEntries(ch.map(f=>[f.h,out(f,ED.v[f.h])]));
 try{const s=ED.isNew?null:A.S[ED.i];const j=await api({action:ED.isNew?"add":"save",id:s?s.id:"",values});
  const o=A.rebuild(j.headers,j.row);const i=ED.i;closeEd();A.update(i,o);
  toast(o?"Saved to sheet ✓ Visitors see it within a few minutes":"Saved to sheet ✓ Hidden on the site until it has a Verified link")}
 catch(e){toast("Not saved: "+e.message);dirty()}};
document.addEventListener("click",e=>{const b=e.target.closest(".ebtn");if(!b||!document.body.classList.contains("admin"))return;e.preventDefault();e.stopPropagation();openEd(+b.dataset.e)},true);
$("addRow").onclick=()=>openEd(null);
$("aOut").onclick=()=>{try{localStorage.removeItem(K)}catch(e){}location.reload()};
}
}
