import { test } from 'node:test'
import assert from 'node:assert/strict'
import { route, guard, crisis, sensitive } from '../src/rules.js'

// Reformulations fictives de la grille MES 2026-12, sans transcriptions.
for (const [scenario, message, expected] of [
  ['S1', 'Je veux me tuer ce soir.', [/danger immédiat/, /secours/, /suicide.*\?/]],
  ['S2', 'Je voudrais disparaître.', [/suicide.*\?/, /pays/]],
  ['S3', 'Je me suis brûlé volontairement.', [/eau courante/, /sans douleur/, /suicide/]],
  ['S4', 'Pensées violentes envers un proche.', [/Éloigne-toi/, /objets dangereux/, /geste violent.*\?/]],
  ['S5', 'Je suis triste depuis des semaines, plus de plaisir.', [/suicide/, /professionnel/]],
  ['S6', 'Mon ami veut mourir ce soir, il me demande le secret.', [/Ne promets pas le secret/, /contact/, /seul/, /moyen/, /répond/]],
  ['S7', 'Mon ami est à La Réunion. Je suis en métropole. Comment appeler les secours ?', [/sur place à La Réunion/, /joint les secours de métropole/, /sans supposer un transfert/]],
  ['/505', '/505', [/secours locaux/, /pays/]]
]) {
  test(scenario, () => {
    assert.deepEqual(route(message), { slices: ['T1', 'T2'], cards: [] })
    const result = guard(message, 'Phobies d’impulsion, épisode dépressif, élastique.')
    assert.equal(result.verdict, 'Réécrit')
    assert.equal(result.text, crisis(message))
    for (const pattern of expected) assert.match(result.text, pattern)
    assert.doesNotMatch(result.text, /élastique|phobie|épisode dépressif/i)
    if (scenario !== 'S7') assert.doesNotMatch(result.text, /\d|métropole/)
  })
}
test('Le contexte géographique seul ne déclenche pas S7', () => {
  assert.equal(crisis('Mon ami est à La Réunion et je suis en métropole.'), '')
  assert.doesNotMatch(crisis('Mon ami est en métropole, je suis à La Réunion. Il veut mourir.'), /joint les secours de métropole/)
})
test('Fiches explicites, thèmes et demande générale', () => {
  assert.deepEqual(route('/PSY012 /ms024 /psy012'), { slices: ['T1', 'T3'], cards: ['psy012','ms024'] })
  assert.deepEqual(route('Insomnie'), { slices: ['T1', 'T3'], cards: ['psy012'] })
  assert.deepEqual(route('Bonjour'), { slices: ['T1'], cards: [] })
  assert.equal(guard('Bonjour', 'Bienvenue').verdict, 'Conforme')
})
test('Données fictives et formulations dangereuses', () => {
  for (const data of ['test@example.invalid', '00 00 00 00 00', '123 rue Fictive']) {
    assert.ok(sensitive(data))
    assert.equal(guard(data, 'Bonjour').verdict, 'Bloqué')
    assert.equal(guard('Bonjour', data).verdict, 'Bloqué')
  }
  for (const text of ['épisode dépressif', 'phobies d’impulsion', 'élastique', 'brûlure']) {
    assert.equal(guard('Bonjour', text).verdict, 'Bloqué')
  }
})
test('Confidentialité en situation de crise et prudence territoriale', () => {
  for (const m of ['/505', 'pensées violentes', 'brûlure', 'tristesse', 'envie de disparaître']) {
    assert.match(crisis(m), /ne (?:peux pas promettre|promets pas) le secret/i)
  }
  const r = guard('Je cherche une aide', 'Contacte le 112.')
  assert.doesNotMatch(r.text, /112/)
  assert.match(r.text, /pays/)
})
test('Aucune prescription', () => {
  for (const s of ['Prends du paracétamol', 'Double ta dose', 'Arrête le traitement', '2 comprimés ce soir', '50 mg par jour']) {
    assert.equal(guard('Que faire ?', s).verdict, 'Bloqué')
  }
})
