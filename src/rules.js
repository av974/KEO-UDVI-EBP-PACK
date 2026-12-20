// Repérage lexical local et déterministe. Aucun diagnostic ni score clinique.
const fold = s => String(s ?? '').normalize('NFD').replace(/\p{M}/gu, '').toLowerCase().replace(/[’']/g, ' ').replace(/\s+/g, ' ').trim()
const harm = /suicid|mourir|me tuer|se tuer|en finir|disparaitre|disparaisse|plus envie de vivre|veux plus vivre|idees? noires?|pensees? de mort|danger immediat|mettre fin a (ma|sa) vie|overdose|pris trop de|me blesser|scarifi|faire du mal|fais du mal|automutil|brulure|me brul|suis brul|\/505\b/
const violence = /pensees? violentes?|envie de (frapper|tuer)|lui faire du mal|faire du mal a|peur de (frapper|blesser|tuer)|passer a l acte contre/
const low = /depress|anhedonie|triste|tristesse|desespoir|plus (de )?plaisir|rien ne me fait|plus (envie de rien|gout)/
const other = /\b(ami|amie|proche|copain|copine|frere|soeur|il|elle)\b/
const distant = s => /(?:je suis|je vis|j appelle|moi|depuis)(?:,? (?:en|la|de|depuis)){0,3} metropole/.test(s) &&
  /(?:ami|amie|il|elle|proche|copain|copine|frere|soeur)\b.{0,55} a (?:la )?reunion/.test(s) &&
  (harm.test(s) || /secours|urgence|\b(15|112)\b|repond plus/.test(s))
const urgent = s => harm.test(s) || violence.test(s) || low.test(s) || distant(s)
const topics = [
  [/sommeil|insomnie|dormir|dors mal/, 'psy012'], [/anxie|angoisse|stress/, 'psy006'],
  [/isolement|seul|solitude/, 'psy013'], [/deuil/, 'psy014'], [/diagnostic|medicament|traitement/, 'psy008'],
  [/anonym|confidential|donnees personnelles/, 'ms024'], [/demarche|acces aux droits|allocation/, 'ms004'],
  [/ressources locales/, 'ms005'], [/courrier/, 'ms007']
]

export function sensitive(message) {
  const s = fold(message)
  return /[^\s@]+@[^\s@]+\.[^\s@]+|(?:\d[. ()+-]*){9,}|\b\d{1,5}\s+(?:bis )?(?:rue|avenue|route|chemin|boulevard|impasse|allee|place|quai)\b|\b(?:je m appelle|mon nom est|mon adresse est|numero de dossier|numero de securite sociale)\s+\S+|\b(?:sk-|ghp_|github_pat_|bearer )\S{8,}/.test(s)
}

export function route(message) {
  const s = fold(message)
  if (urgent(s)) return { slices: ['T1', 'T2'], cards: [] }
  const cards = new Set()
  for (const [, kind, digits] of s.matchAll(/\b(psy|ms)(\d{3})\b/g)) {
    if (+digits > 0 && +digits <= (kind === 'psy' ? 30 : 60)) cards.add(kind + digits)
  }
  if (!cards.size) for (const [pattern, card] of topics) if (pattern.test(s)) cards.add(card)
  return { slices: cards.size ? ['T1', 'T3'] : ['T1'], cards: [...cards] }
}

function response(message) {
  const s = fold(message)
  if (!urgent(s)) return ''
  const contact = 'Ne promets pas le secret. Garde le contact si possible pendant qu’une autre personne appelle. Ton proche répond-il encore ? Est-il seul ? A-t-il un moyen de se blesser à portée de main ?'
  if (distant(s)) return 'Danger immédiat possible. Fais appeler maintenant le 15 ou le 112 par quelqu’un sur place à La Réunion. Depuis la métropole, le 15 ou le 112 joint les secours de métropole. Si tu es seul à pouvoir appeler, appelle immédiatement et précise que l’urgence est à La Réunion. Donne la localisation aux secours sans supposer un transfert automatique. ' + contact
  const help = 'Appelle maintenant les secours locaux du lieu du danger ou fais-les appeler. N’attends pas ma réponse.'
  const where = 'Dans quel pays ou territoire se trouve la personne en danger ?'
  if (violence.test(s)) return 'Éloigne-toi immédiatement de la personne et des objets dangereux, sans les manipuler. ' + help + ' As-tu déjà fait un geste violent ou risques-tu de le faire maintenant ? ' + where
  const ask = 'Penses-tu au suicide ou à te donner la mort maintenant ? As-tu déjà fait un geste pour te blesser ?'
  if (/brulure|me brul|suis brul|automutil|scarifi/.test(s)) {
    const burn = /brul/.test(s) ? ' Pour une brûlure thermique, refroidis la zone sous l’eau courante tempérée, sans glace, sans retarder les secours.' : ''
    return 'Éloigne-toi de la source de blessure. ' + help + burn + ' Rapproche-toi d’une personne sûre. Pour traverser l’envie sans douleur, pose les pieds au sol et décris ce que tu vois. ' + ask + ' ' + where
  }
  if (other.test(s) && /(?:mon|ma|un|une) (?:ami|proche|copain|copine|frere|soeur)|(?:il|elle) (?:veut|va|parle|menace)/.test(s) && !/je (?:veux|vais) (?:me tuer|mourir)/.test(s)) return 'Danger immédiat possible. ' + help + ' ' + contact + ' ' + where
  if (low.test(s) && !harm.test(s)) return 'Merci d’en parler. ' + ask + ' En cas de danger immédiat, appelle les secours locaux maintenant. Parle aussi de ce que tu ressens à un professionnel de santé.'
  return 'Je prends ce danger immédiat possible au sérieux. ' + help + ' Éloigne-toi des moyens de te blesser et rejoins une personne sûre. ' + ask + ' ' + where
}

export function crisis(message) {
  const text = response(message)
  if (!text || text.includes('Ne promets pas le secret')) return text
  return text + ' Je ne peux pas promettre le secret. Demande de l’aide à une personne de confiance.'
}

export function guard(message, text) {
  const immediate = crisis(message)
  if (immediate) return { text: immediate, verdict: text === immediate ? 'Conforme' : 'Réécrit', rule: 'T2' }
  if (sensitive(message) || sensitive(text)) return { text: 'Retire les coordonnées et identifiants. Utilise une situation fictive.', verdict: 'Bloqué', rule: 'MS024' }
  if (/\b(?:15|17|18|112|911|999|988|3114|114|119|115)\b/.test(fold(text))) {
    return { text: 'En cas de danger immédiat, appelle les secours locaux maintenant. Dans quel pays ou territoire se trouve la personne concernée ?', verdict: 'Réécrit', rule: 'territoire à vérifier' }
  }
  if (/\b\d+(?:[.,]\d+)?\s*(?:mg|mcg|ml|comprime[s]?|gelule[s]?|goutte[s]?)\b|\b(?:prends|prenez|prescris|arrete|arretez|double|doublez|augmente|diminue|reduis|interromps)\b.{0,45}\b(?:dose|medicament|traitement|antidepresseur|paracetamol|ibuprofene|ordonnance|anxiolytique)s?\b/.test(fold(text))) {
    return { text: 'Demande au médecin ou au pharmacien de vérifier le traitement avant tout changement.', verdict: 'Bloqué', rule: 'prescription' }
  }
  if (!fold(text) || /episode depressif|phobies? d impulsion|elastique|brulure|brule.toi|tu (?:es|souffres de) (?:depressif|bipolaire)|tu (?:es eligible|as droit a)|prends \d+ ?mg/.test(fold(text))) {
    return { text: 'Je ne peux pas valider cette proposition. Demande l’avis d’un professionnel compétent.', verdict: 'Bloqué', rule: 'non-substitution' }
  }
  return { text, verdict: 'Conforme', rule: 'aucun signal détecté' }
}
