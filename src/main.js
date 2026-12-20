import {registerPlugin} from '@capacitor/core'
import {route,guard,sensitive,crisis} from './rules.js'
import cards from '../assets/keo/T3.json'
const $=id=>document.getElementById(id)
const vault=window.keoVault||registerPlugin('Vault')
const base=(import.meta.env.VITE_BACKEND_URL||'').trim().replace(/\/$/,'')
if(base && !/^https:\/\/[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{2,}$/i.test(base)) throw Error('Origine HTTPS requise')
let uid,history=[]
try{
 uid=localStorage.installation||crypto.randomUUID()
 localStorage.installation=uid
 history=JSON.parse(localStorage.decisions||'[]')
 if(!Array.isArray(history))history=[]
}catch{uid=crypto.randomUUID()}
function log(){
 $('log').replaceChildren(...history.map(item=>{
  const li=document.createElement('li');li.textContent=item;return li
 }))
 try{localStorage.decisions=JSON.stringify(history)}catch{$('status').textContent='Journal temporaire'}
}
log()
$('clear').onclick=()=>{history=[];log()}
let serial=0,controller
function display(m,answer,model,server){
 const safe=guard(m,answer)
 if(server && server.verdict!=='Conforme' && safe.verdict==='Conforme'){
  safe.verdict=server.verdict; safe.rule=server.rule
 }
 const slices=route(m).slices.join(' + ')
 $('output').classList.toggle('danger',!!crisis(m))
 $('badge').textContent=[safe.verdict,safe.rule,model,slices].join(' · ')
 $('result').textContent=safe.text
 history.unshift(new Date().toISOString()+' · '+$('badge').textContent)
 history.length=Math.min(100,history.length);log()
 window.scrollTo(0,0)
}
async function post(path,data,token,signal){
 return fetch(base+'/api/'+path,{method:'POST',redirect:'error',credentials:'omit',referrerPolicy:'no-referrer',signal,
 headers:{'Content-Type':'application/json',...(token?{Authorization:'Bearer '+token}:{})},body:JSON.stringify(data)})
}
let registering
async function register(){
 if(!registering)registering=(async()=>{
  const r=await post('register',{installationId:uid},null,AbortSignal.timeout(10000))
  if(!r.ok)throw Error()
  const {token}=await r.json()
  if(!token||typeof token!=='string')throw Error()
  await vault.set({value:token});return token
 })().finally(()=>{registering=null})
 return registering
}
async function credential(){
 const {value}=await vault.get()
 return value||register()
}
function offline(){
 $('status').textContent=base?'Serveur indisponible · contrôle local disponible':'Mode local · serveur non configuré'
}
offline()
if(!base) {
 $('consent').disabled=true
 document.querySelector('.online').hidden=true
 document.querySelector('.online').style.display='none'
}
if(base)credential().then(()=>{$('status').textContent='Accès configuré · contrôle local actif'}).catch(offline)
window.addEventListener('offline',offline)
function local(m){
 const picks=route(m).cards
 return picks.length?picks.map(k=>cards[k]).join('\n\n').replace(/[*#`]/g,''):
 'Mode local. Ouvrez une fiche avec /psy001 à /psy030 ou /ms001 à /ms060. Pour vérifier une réponse, dépliez le champ de contrôle.'
}
async function run(m,draft,online){
 const current=++serial
 controller?.abort()
 $('send').disabled=false
 $('consent').checked=false
 if(crisis(m))return display(m,draft||'', 'Secours locaux')
 if(sensitive(m)||draft)return display(m,draft,'Contrôle local')
 if(!navigator.onLine)offline()
 if(!online||!base||!navigator.onLine)return display(m,local(m),'Local')
 controller=new AbortController()
 const currentController=controller; setTimeout(()=>currentController.abort(),55000); const signal=currentController.signal
 $('send').disabled=true
 $('status').textContent='Demande en cours…'
 try{
  let res=await post('chat',{message:m},await credential(),signal)
  if([401,403].includes(res.status))res=await post('chat',{message:m},await register(),signal)
  if(current!==serial)return
  if(res.status===422){$('status').textContent='Retirez les informations privées.';return display('mon adresse est privée','','Local')}
  if(!res.ok)throw Error()
  const answer=await res.json()
  if(current!==serial)return
  if(typeof answer.text!=='string'||!answer.text)throw Error()
  $('status').textContent=answer.degraded?'Mode dégradé · Pollinations':'Réponse reçue'
  display(m,answer.text,answer.model,answer)
 }catch{if(current===serial){offline();display(m,local(m),'Local')}}
 finally{if(current===serial)$('send').disabled=false}
}
$('urgent').onclick=()=>{run('/505');$('status').textContent='Aide immédiate · disponible hors ligne'}
for(const b of document.querySelectorAll('.chip'))b.onclick=()=>run(b.textContent)
document.querySelector('form').onsubmit=e=>{
 e.preventDefault()
 const m=$('message').value.trim()
 if(m)run(m,$('review').open?$('draft').value.trim():'',$('consent').checked)
}
document.body.dataset.ready='yes'
