const $=id=>document.getElementById(id)
const arms={base:'Original index',shortcut:'+ Worker',paired:'+ Worker & Cloud Run',repair:'+ CLI reference'}
const tasks=['Worker lifecycle','Cloud Run','Activity pollers']
const questions=['How do I run a persistent Python Worker only for the lifetime of an async scope?','Can my Python worker run on Cloud Run? Which resource, handler and versioning rules apply?','How do I check Activity pollers on invoices? What can last access over a minute ago mean?']
const evidence=['The agent used <code>async with worker:</code>Entry starts polling. Exit calls shutdown() and stops polling.','The agent identified a Cloud Run worker pool, no special handler and required Worker Versioning.','The agent gave the command and both possible causes, capacity or shutdown.<code>'+lab.runtime.probe.command+'</code>']
const presets=['Can my Python worker run on Cloud Run?','Run a Python worker','How can Python poll a task queue?','CLI task queue describe']
let block='A',follow=false,simulate=false,query=presets[0]
function modal(html){
 $('body').innerHTML=html
 document.querySelector('dialog').showModal()
}
$('close').onclick=()=>document.querySelector('dialog').close()
$('method').onclick=()=>modal(`<small>STUDY NOTES</small><h2>What counts as a pass?</h2>
<p>Each fresh Codex session shared six reads across three questions. The reader served path lists and eight captured documents. Missing pages spent a read. These gaps can change the outcome.</p>
<p>Each pass required the full answer and a relevant page. Click a question for the operator’s scoring summary. Scoring was unblinded. Each order ran once per index.</p>
<h3>Local runtime check</h3><p>Three workflows resumed with a replacement Worker. The poller command exited with code ${lab.runtime.probe.exit}. These separate checks used CLI 1.11.0 and Python SDK 1.38.0. Cloud Run was not deployed.</p>
<h3>Question simulator</h3><p>Up to four steps. Select the URL sharing the most distinct English words after excluding the current URL’s terms. Ties favor shorter paths, then alphabetical order. This local rule never calls an AI model.</p>`)
function detail(id,i){
 const r=lab.runs[id],ok=r.grades[i]
 const missing=i===1?'The agent found the pool and versioning rules but explicitly left Python and handler support unconfirmed.':
 (['A1','B1'].includes(id)?'The agent could not verify the command or causes.':'The agent suggested capacity and shutdown but could not verify the command or one-minute threshold.')
 const source=[/run-worker-process/,/cloud-run/,/command-reference\/task-queue/][i]
 const pos=r.rows.findIndex(x=>source.test(x.path)&&!x.miss)
 modal(`<small>SESSION ${id} · ${ok?'PASS':'INCOMPLETE'}</small><h2>${tasks[i]}</h2><p>${questions[i]}</p><h3>Answer summary</h3>${ok?evidence[i]:missing}
 ${!ok?'<h3>Required evidence</h3>'+(i===1?'Cloud Run worker pool, no special handler, Worker Versioning required.':'Capacity or shutdown, plus <code>'+lab.runtime.probe.command+'</code>'):''}
 <hr>${pos<0?'CLI reference never opened. Available via /cli/llms.txt.':'First relevant read #'+(pos+1)+'<code>'+r.rows[pos].path+'</code>'}`)
}
const words=s=>new Set((s.toLowerCase().match(/[a-z]+/g)||[]).filter(w=>!['md','txt','llms','a','and','how','can'].includes(w)))
function walk(arm,q){
 const graph={...lab.graph,'/llms.txt':lab.roots[arm]},route=[{path:'/llms.txt'}]
 while(route.length<4){
  const here=route.at(-1).path,seen=words(here)
  const terms=[...words(q)].filter(w=>!seen.has(w))
  const options=(graph[here]||[]).filter(p=>!route.some(x=>x.path===p)).map(path=>{
   const tokens=words(path)
   return {path,matches:terms.filter(w=>tokens.has(w))}
  }).filter(x=>x.matches.length).sort((a,b)=>b.matches.length-a.matches.length||a.path.length-b.path.length||(a.path<b.path?-1:1))
  if(!options.length)break
  route.push(options[0])
 }
 return route
}
function render(){
 const ids=simulate?['A1','A3','A2']:follow?[block+'2',block==='A'?'C1':'C2']:[block+'1',block+'3',block+'2']
 const rows=ids.map(id=>simulate?walk(lab.runs[id].arm,query):lab.runs[id].rows)
 const ends=new Set(rows.map(r=>r.at(-1).path))
 $('finding').textContent=simulate?(rows.every(r=>r.length===1)?'No URL matched. Try English terms such as worker or cloud.':ends.size+' distinct destination'+(ends.size===1?'':'s')+' across three indexes. Click a step to see matched words.'):follow?'Exploratory · Both fresh agents found the poller command after a CLI link was added to the paired index. Two runs cannot establish causality.':block==='A'?'All three agents missed the poller command. The task queue overview didn’t contain it. Try the CLI follow-up.':'Even with pollers first, all three missed the command. The Worker-only session also left the Cloud Run handler requirement unresolved.'
 $('grid').innerHTML=ids.map((id,n)=>{
  const {arm,grades}=lab.runs[id],route=rows[n]
  return `<article><div class="row"><small>${simulate?'URL RULE':'SESSION '+id} · ${lab.roots[arm].length} LINKS</small>${simulate?'':'<span class="score">'+grades.reduce((a,b)=>a+b)+'/3</span>'}</div><h2>${arms[arm]}</h2>
  <p>${simulate?route.length+' steps · '+(route.length===4?'step limit':lab.graph[route.at(-1).path]?'no further match':'end of graph'):route.length+' reads · '+route.filter(r=>r.miss).length+' misses · '+(route.reduce((a,b)=>a+b.bytes,0)/1000).toFixed(1)+' kB'}</p>
  ${simulate?'':(block==='A'?[0,1,2]:[2,1,0]).map(i=>`<button class="task" onclick="detail('${id}',${i})">${tasks[i]}<span class="${grades[i]?'ok':'fail'}">${grades[i]?'✓ Pass':'Incomplete'} ›</span></button>`).join('')}
  <hr><small>${simulate?'PREDICTED PATH':'READ HISTORY'}</small>
  ${route.map((r,j)=>`<button class="step ${r.miss?'fail':''}" data-card="${n}" data-step="${j}"><b>${j+1}</b>${r.path}${r.miss?'<em>miss</em>':r.matches?'<em>+'+r.matches.length+'</em>':''}</button>`).join('')}</article>`
 }).join('')
 document.querySelectorAll('.step').forEach(btn=>btn.onclick=()=>{
  const r=rows[btn.dataset.card][btn.dataset.step]
  modal(`<small>STEP ${+btn.dataset.step+1}</small><code>${r.path}</code><p>${simulate?r.matches?'Matched words · '+r.matches.join(', '):'Starting index':r.bytes+' bytes returned · '+(r.miss?'Outside the snapshot. This does not indicate a broken live link.':'Read recorded')}</p><a target="_blank" rel="noopener" href="https://docs.temporal.io${r.path}">Open live source ↗</a>`)
 })
}
function setup(){
 $('record').className=simulate?'':'active'
 $('custom').className=simulate?'active':''
 $('controls').innerHTML=simulate?`<p>Local URL matching only · No model call. Type an English question to compare routes.</p><input aria-label="English question" maxlength="400"><div class="bar">${['Cloud Run','Worker','Polling','CLI'].map((x,i)=>`<button data-i="${i}">${x}</button>`).join('')}</div>`:
 `<div class="bar"><button id="main" class="${follow?'':'active'}">Original experiment</button><button id="extra" class="${follow?'active':''}">CLI follow-up</button><select aria-label="Question order"><option value="A">Worker → Cloud Run → Pollers</option><option value="B">Pollers → Cloud Run → Worker</option></select></div>`
 if(simulate){
  const input=document.querySelector('input')
  input.value=query
  input.oninput=()=>{query=input.value;render()}
  document.querySelectorAll('[data-i]').forEach(b=>b.onclick=()=>{input.value=presets[b.dataset.i];input.oninput()})
 }else{
  $('main').onclick=()=>{follow=false;setup()}
  $('extra').onclick=()=>{follow=true;setup()}
  const select=document.querySelector('select')
  select.value=block
  select.onchange=()=>{block=select.value;render()}
 }
 render()
}
$('record').onclick=()=>{simulate=false;setup()}
$('custom').onclick=()=>{simulate=true;setup()}
setup()
