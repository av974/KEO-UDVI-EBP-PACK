// Contrôle statique des artefacts de construction locaux. Aucun octet suspect en sortie.
import {createReadStream, mkdtempSync, readdirSync, rmSync} from 'node:fs'
import {tmpdir} from 'node:os'
import {resolve, join, extname} from 'node:path'
import {execFileSync} from 'node:child_process'

const names = ['KEO_TOKEN_SECRET', 'KEO_API_KEYS', 'KEO_A2A_TOKEN', 'GEMINI_API_KEY',
  'GROQ_API_KEY', 'OPENROUTER_API_KEY', 'OPENAI_API_KEY', 'ANTHROPIC_API_KEY']
const markers = names.concat(names.map(n => process.env[n]).filter(v => v && v.length >= 12))
const needles = markers.flatMap(m => [Buffer.from(m), Buffer.from(m,'utf16le')])
const overlap = Math.max(1024, ...needles.map(n => n.length))
const known = /AIza[\w-]{35}|gsk_[\w-]{32,}|sk-or-v1-[a-fA-F0-9]{64}|sk-(?:proj-|ant-)?[A-Za-z0-9_]{32,}|gh[pousr]_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{50,}|(?<![A-Za-z0-9])AKIA[A-Z0-9]{16}(?![A-Za-z0-9])|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----/
let flagged = false
let count = 0
async function inspect(file) {
  let tail = Buffer.alloc(0)
  for await (const block of createReadStream(file, {highWaterMark: 512*1024})) {
    const bytes = Buffer.concat([tail, block])
    if (needles.some(n => bytes.includes(n)) || known.test(bytes.toString('latin1')) ||
        known.test(bytes.toString('utf16le')) || known.test(bytes.subarray(1).toString('utf16le'))) {
      flagged = true
      throw new Error()
    }
    tail = bytes.subarray(-overlap)
  }
  count++
}

function* walk(dir) {
  for (const entry of readdirSync(dir,{withFileTypes:true})) {
    const path = join(dir,entry.name)
    if (entry.isDirectory()) yield* walk(path)
    else if (entry.isFile()) yield path
    else throw new Error()
  }
}
function extract(file, dir, apk) {
  const opts = {stdio:'ignore',timeout:180000,windowsHide:true}
  if (apk) execFileSync('unzip',['-qq',file,'-d',dir],opts)
  else execFileSync('7z',['x','-y','-o'+dir,file],opts)
}
let temp
try {
  const file = resolve(process.argv[2])
  const ext = extname(file).toLowerCase()
  if (!['.apk','.exe'].includes(ext)) throw new Error()
  const apk = ext === '.apk'
  await inspect(file)
  temp = mkdtempSync(join(tmpdir(),'keo-scan-'))
  extract(file,temp,apk)
  const queue = [...walk(temp)]
  let found = false, nested = 0
  for (const path of queue) {
    await inspect(path)
    if (apk ? /[/\\]assets[/\\]public[/\\]index\.html$/i.test(path) : /[/\\]app\.asar$/i.test(path)) found = true
    // L'ASAR Electron contient les sources concaténées en clair après son index.
    if (!apk && /\.(7z|zip)$/i.test(path)) {
      if (++nested > 16) throw new Error()
      const dir = mkdtempSync(join(temp,'payload-'))
      extract(path,dir,false)
      queue.push(...walk(dir))
    }
  }
  if (!found) throw new Error()
  console.log('Aucun motif de secret détecté dans',count,'fichiers, dont le binaire et',apk?'les ressources Android.':'app.asar.')
} catch {
  console.error(flagged ? 'Motif de secret détecté. Distribution bloquée.' : 'Contrôle incomplet. Vérifier le binaire, son contenu et la disponibilité de unzip ou 7z.')
  process.exitCode = 1
} finally {
  if (temp) rmSync(temp,{recursive:true,force:true})
}
