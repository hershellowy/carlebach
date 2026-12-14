import re
P='/home/user/carlebach/index.html'
src=open(P,encoding='utf-8').read()
css=open('/home/user/work/sid_css.txt').read().split('\n')
css='\n'.join(l for l in css if not l.startswith(('.mylab','@media(max-width:600px){.views','.vt.sd svg')))
css+='\nbody.admin .vt.sd{opacity:1;cursor:pointer}body.admin .vt.sd small{display:none}body.sidv .lhead{display:none}\n'
js=open('/home/user/work/sid_js.txt').read()
js=js.replace('let SID=__SID__;const SOON=__SOON__;','let SID={};const SOON=[];')
js=js.replace('let TAGS=Object.keys(SID);st.sid=TAGS[0];st.ed=false;','let TAGS=[];st.sid="";st.ed=false;st.sidOk=false;')
js=js.replace('function drawSid(){','function drawSid(){if(!st.sidOk){$("sidbar").hidden=false;$("sidbar").innerHTML=`<p class="sidnote">Loading the Siddur order…</p>`;list.innerHTML="";more.innerHTML="";return}')
js=js.replace('else if(e.target.id==="sidSave"){toast("Saved to the Siddur tab (SAMPLE: not really saved)");return}','else if(e.target.id==="sidSave"){saveSid(e.target);return}')
js=js.replace('$("vSid").onclick=()=>setView("siddur");',r'''
/* load the Siddur tab (Tag | Section | Song #), row order = order */
fetch(SIDCSV,{cache:"no-store"}).then(r=>r.ok?r.text():Promise.reject(r.status)).then(t=>{const R=parseCSV(t).slice(1);SID={};TAGS=[];
 for(const r of R){const tg=(r[0]||"").trim(),sc=(r[1]||"").trim(),id=(r[2]||"").trim();if(!tg||!sc||!id)continue;if(!SID[tg]){SID[tg]=[];TAGS.push(tg)}let x=SID[tg].find(z=>z[0]===sc);if(!x){x=[sc,[]];SID[tg].push(x)}x[1].push(id)}
 st.sid=TAGS[0]||"";st.sidOk=true;if(st.view==="siddur")draw()}).catch(()=>{st.sidOk=true;if(st.view==="siddur")draw()});
async function saveSid(b){const C=window.SC_ADMIN||{};let ses;try{ses=JSON.parse(localStorage.getItem("shlomochai.admin")).session}catch(e){}
 if(!C.scriptUrl||!ses){toast("Sign in at /admin first");return}
 const rows=[];for(const t of TAGS)for(const [sc,ids] of (SID[t]||[]))for(const id of ids)rows.push([t,sc,String(id)]);
 b.disabled=true;b.textContent="Saving…";
 try{const r=await fetch(C.scriptUrl,{method:"POST",body:JSON.stringify({action:"replaceAll",tab:"Siddur",session:ses,rows})});const j=await r.json();
  if(!j.ok){if(j.error==="SIGNED_OUT"){location.href="admin.html";return}throw new Error(j.error||"error")}toast("Saved "+rows.length+" rows to the sheet")}
 catch(e){toast("Not saved: "+e.message)}b.disabled=false;b.textContent="Save to sheet"}
/* Siddur is for admins only for now: others see the greyed-out chip */
const sidOn=()=>{const on=document.body.classList.contains("admin");$("vSid").disabled=!on;$("vSid").setAttribute("aria-disabled",!on)};
new MutationObserver(sidOn).observe(document.body,{attributes:true,attributeFilter:["class"]});sidOn();
$("vSid").onclick=()=>{if(document.body.classList.contains("admin"))setView("siddur")};''')
src=src.replace('</style>',css+'</style>',1)
a='<div class="fnote" id="pnote" hidden>'
assert src.count(a)==1
src=src.replace(a,'<div id="sidbar" hidden></div>'+a,1)
d='function draw(){'
assert src.count(d)==1
src=src.replace(d,'function draw(){document.body.classList.toggle("sidv",st.view==="siddur");if(st.view==="siddur"){ui();drawSid();return}$("sidbar").hidden=true;',1)
u='$("vPick").setAttribute("aria-pressed",st.view==="pick");'
assert src.count(u)==1
src=src.replace(u,u+'$("vSid").setAttribute("aria-pressed",st.view==="siddur");',1)
e='\ndraw();route();'
assert src.count(e)==1
src=src.replace(e,'\n'+js+e,1)
c='const CSV="https://docs.google.com/spreadsheets/d/1KPHr7P9d_sNimkh2f0f626SUUS2OMCXD2GguUkK6xUc/gviz/tq?tqx=out:csv&sheet=Songs";'
assert src.count(c)==1
src=src.replace(c,c+'\nconst SIDCSV=CSV.replace("sheet=Songs","sheet=Siddur");',1)
open(P,'w',encoding='utf-8').write(src);print('ok')
