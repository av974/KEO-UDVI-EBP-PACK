import test from 'node:test'
import assert from 'node:assert/strict'
import {randomBytes,randomUUID} from 'node:crypto'
import register from '../api/register.js'
import chat from '../api/chat.js'
import {verify,limit} from '../backend/http.js'

async function post(run,body,authorization,origin='https://localhost',method='POST') {
  const response = {setHeader(){},end(s){this.payload=s && JSON.parse(s)}}
  await run({method,headers:{'content-type':'application/json',origin,authorization},body},response)
  return {code:response.statusCode,...response.payload}
}

test('API KEO sans réseau',async t=>{
  const calls=[]
  t.mock.method(globalThis,'fetch',async (url,options)=>{
    calls.push({url,options})
    return {ok:calls.length===4,json:async()=>({choices:[{message:{content:'Merci pour cet exemple fictif.'}}]})}
  })
  process.env.KEO_TOKEN_SECRET=randomBytes(32).toString('hex')
  for(const k of ['GEMINI','GROQ','OPENROUTER']) process.env[k+'_API_KEY']='test-'+k
  assert.equal((await post(register,{},undefined,'null','OPTIONS')).code,204)
  const body={installationId:randomUUID()}
  assert.equal((await post(register,body,undefined,'https://example.org')).code,403)
  assert.equal((await post(register,{})).code,400)
  const {token}=await post(register,body)
  const auth='Bearer '+token
  assert.ok(verify(auth))
  assert.equal(verify(auth+'a'),null)
  const input={message:'Exemple fictif sur le sommeil'}
  assert.equal((await post(chat,input)).code,401)
  assert.equal((await post(chat,{message:'je m’appelle Exemple'},auth)).code,422)
  assert.equal((await post(chat,{message:'x'.repeat(3001)},auth)).code,400)
  assert.equal(calls.length,0)
  const output=await post(chat,input,auth,'null')
  assert.equal(output.code,200)
  assert.ok(output.degraded && output.verdict && output.text)
  assert.deepEqual(calls.map(c=>new URL(c.url).hostname),['generativelanguage.googleapis.com','api.groq.com','openrouter.ai','text.pollinations.ai'])
  assert.ok(!calls[3].options.headers.Authorization)
  assert.match(JSON.parse(calls[0].options.body).messages[0].content,/PSY012/)
  assert.doesNotMatch(JSON.parse(calls[0].options.body).messages[0].content,/### PSY013/)
  assert.equal(calls[0].options.headers.Authorization,'Bearer test-GEMINI')
  assert.equal(calls[1].options.headers.Authorization,'Bearer test-GROQ')
  assert.equal(calls[2].options.headers.Authorization,'Bearer test-OPENROUTER')
  assert.ok(calls.every(c=>c.options.body.includes('NOYAU') && !c.options.body.includes(body.installationId) && !c.options.body.includes(token)))
  assert.equal((await post(chat,input,auth)).code,503)
  assert.equal(limit('test',1),true)
  assert.equal(limit('test',1),false)
  const now=Date.now()
  t.mock.method(Date,'now',()=>now+601000)
  assert.equal(verify(auth),null)
})
