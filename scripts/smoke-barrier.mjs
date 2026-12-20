// Le marqueur du second système ne paraît qu’après ses propres tests et son analyse.
import { setTimeout as sleep } from 'node:timers/promises';
const { GITHUB_API_URL, GITHUB_REPOSITORY, GITHUB_RUN_ID, GITHUB_RUN_ATTEMPT, GH_TOKEN } = process.env;
const peer = process.argv[2];
if (!['windows','android'].includes(peer) || !GH_TOKEN) throw new Error('Paramètres de synchronisation absents');
const root = GITHUB_API_URL + '/repos/' + GITHUB_REPOSITORY + '/actions/runs/' + GITHUB_RUN_ID;
async function query(path) {
  const res = await fetch(root + path, {
    headers: { Authorization: 'Bearer ' + GH_TOKEN, Accept: 'application/vnd.github+json' },
    signal: AbortSignal.timeout(15000)
  });
  if (!res.ok) throw new Error('Synchronisation GitHub indisponible, HTTP ' + res.status);
  return res.json();
}
const label = 'ok-' + peer + '-' + GITHUB_RUN_ATTEMPT;
for (let n=0; n<120; n++) {
  const { artifacts } = await query('/artifacts?name=' + label);
  if (artifacts.some(a => a.name === label && !a.expired)) {
    console.log('Contrôle réussi sur les deux systèmes');
    process.exit(0);
  }
  if (n % 4 === 0) {
    const { jobs } = await query('/attempts/' + GITHUB_RUN_ATTEMPT + '/jobs');
    if (jobs.some(j => j.status === 'completed' && j.conclusion !== 'success')) {
      throw new Error('La seconde plateforme a échoué. Livraison bloquée.');
    }
  }
  await sleep(15000);
}
throw new Error('Délai dépassé. Relancer tous les jobs ensemble.');
