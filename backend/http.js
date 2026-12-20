import {createHmac, timingSafeEqual} from 'node:crypto'

const windows = new Map()
export function limit(key, max, ms = 60000) {
  const now = Date.now()
  let item = windows.get(key)
  if (!item || now >= item.until) {
    if (windows.size >= 10000) {
      for (const [k, v] of windows) if (now >= v.until) windows.delete(k)
      if (windows.size >= 10000) return false
    }
    item = {n:0, until:now+ms}
    windows.set(key, item)
  }
  return ++item.n <= max
}

export function send(res, code, data) {
  res.statusCode = code
  res.setHeader('Content-Type','application/json; charset=utf-8')
  res.end(data === undefined ? undefined : JSON.stringify(data))
}

export function endpoint(run) {
  return async (req,res) => {
    const origin = req.headers.origin
    res.setHeader('Cache-Control','no-store')
    res.setHeader('Vary','Origin')
    res.setHeader('X-Content-Type-Options','nosniff')
    if (origin !== undefined) {
      if (!['https://localhost','null'].includes(origin)) return send(res,403,{error:'Origine refusée'})
      res.setHeader('Access-Control-Allow-Origin', origin)
      res.setHeader('Access-Control-Allow-Methods','POST, OPTIONS')
      res.setHeader('Access-Control-Allow-Headers','Authorization, Content-Type')
    }
    if (req.method === 'OPTIONS') return send(res,204)
    if (req.method !== 'POST') return send(res,405,{error:'POST requis'})
    if (!/^application\/json(?:\s*;|$)/i.test(req.headers['content-type'] || '')) return send(res,415,{error:'JSON requis'})
    if (Number(req.headers['content-length']) > 16384) return send(res,413,{error:'Requête trop longue'})
    try {
      const body = req.body
      if (!body || typeof body !== 'object' || Object.keys(body).length !== 1 || JSON.stringify(body).length > 16384)
        return send(res,400,{error:'Requête invalide'})
      return await run(req,res,body)
    } catch {
      return send(res,503,{error:'Service indisponible'})
    }
  }
}

function mac(str) {
  const key = process.env.KEO_TOKEN_SECRET
  if (!key || key.length < 32) throw Error('Configuration incomplète')
  return createHmac('sha256',key).update(str).digest('base64url')
}
export function issue(id) {
  const payload = mac('device:'+id) + '.' + (Date.now() + 600000)
  return payload + '.' + mac('token:'+payload)
}
export function verify(auth) {
  const m = /^Bearer ([\w-]{43})\.(\d{13})\.([\w-]{43})$/.exec(auth)
  if (!m || Number(m[2]) <= Date.now()) return null
  const expected = mac('token:'+m[1]+'.'+m[2])
  return timingSafeEqual(Buffer.from(m[3]), Buffer.from(expected)) ? m[1] : null
}
export function originKey(req) {
  const ip = process.env.VERCEL ? req.headers['x-vercel-forwarded-for'] || req.headers['x-forwarded-for'] : req.socket?.remoteAddress
  return mac('origin:'+String(ip || 'unknown').split(',')[0].trim())
}
