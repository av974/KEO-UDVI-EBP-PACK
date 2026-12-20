import {readFileSync} from 'node:fs'
import {endpoint, verify, limit, originKey, send} from '../backend/http.js'
import {answer} from '../backend/providers.js'
import {route,guard,sensitive as localSensitive} from '../src/rules.js'

const T1 = readFileSync(new URL('../assets/keo/T1.txt',import.meta.url),'utf8')
const T2 = readFileSync(new URL('../assets/keo/T2.txt',import.meta.url),'utf8')
const T3 = JSON.parse(readFileSync(new URL('../assets/keo/T3.json',import.meta.url),'utf8'))

export function sensitive(value) {
  const s = value.normalize('NFKC').replace(/[\u200b-\u200f\ufeff]/g,'')
  return /@|https?:\/\/|(?:\d[\s.()-]*){8}|\b(?:rue|avenue|boulevard|impasse|route de|allée|chemin de|je m['’]appelle|mon nom|mon adresse|né[e]? le|mon dossier|mot de passe|bearer|api[_ -]?key)\b|(?:sk-|ghp_|github_pat_|AIza|gsk_)[\w-]{12}/iu.test(s)
}

export default endpoint(async (req,res,{message}) => {
  if (!limit('chat:'+originKey(req),30)) return send(res,429,{error:'Réessayez plus tard'})
  const id = verify(req.headers.authorization)
  if (!id) return send(res,401,{error:'Jeton manquant, expiré ou invalide'})
  if (!limit('device:'+id,10)) return send(res,429,{error:'Réessayez plus tard'})
  if (typeof message !== 'string' || !message.trim() || message.length > 3000)
    return send(res,400,{error:'Message requis, 3 000 caractères maximum'})
  if (localSensitive(message) || sensitive(message)) return send(res,422,{error:'Retirez les données identifiantes et utilisez un exemple fictif.'})
  const {slices,cards} = route(message)
  const system = [T1, ...(slices.includes('T2')?[T2]:[]),
    ...cards.filter(k=>Object.hasOwn(T3,k)).map(k=>T3[k])].join('\n\n')
  const result = await answer([{role:'system',content:system},{role:'user',content:message.trim()}])
  if (!result) return send(res,503,{error:'Aucun fournisseur disponible'})
  const {text,verdict,rule} = guard(message,result.text)
  return send(res,200,{text,verdict,rule:rule??null,model:result.model,degraded:result.degraded})
})
