import {endpoint, issue, limit, originKey, send} from '../backend/http.js'

export default endpoint((req,res,{installationId}) => {
  if (typeof installationId !== 'string' || !/^[a-zA-Z0-9_-]{16,100}$/.test(installationId))
    return send(res,400,{error:'Identifiant aléatoire requis'})
  if (!limit('register:'+originKey(req),10)) return send(res,429,{error:'Réessayez plus tard'})
  return send(res,200,{token:issue(installationId), expiresIn:600})
})
