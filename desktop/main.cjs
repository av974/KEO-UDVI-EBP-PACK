'use strict';
const { app, BrowserWindow, ipcMain, safeStorage } = require('electron');
const fs = require('node:fs');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { setTimeout: pause } = require('node:timers/promises');
const page = path.join(__dirname, '..', 'dist', 'index.html');
const expected = pathToFileURL(page).href;
const smoke = process.env.KEO_SMOKE;
let win;
if (smoke) app.disableHardwareAcceleration();
function trace(note) {
  if (smoke && path.isAbsolute(smoke) && path.extname(smoke) === '.png') {
    fs.appendFileSync(smoke + '.txt', String(note) + '\n');
  }
}
function samePage(url) {
  try {
    const actual = require('node:url').fileURLToPath(url);
    return path.relative(page, actual) === '';
  } catch { return false; }
}

function checkSender(event) {
  const frame = event.senderFrame;
  if (!frame || !win || win.isDestroyed() || frame !== win.webContents.mainFrame ||
      event.sender !== win.webContents || !samePage(frame.url)) {
    throw new Error('Accès refusé');
  }
}

function requireEncryption() {
  if (!safeStorage.isEncryptionAvailable() ||
      (process.platform === 'linux' && safeStorage.getSelectedStorageBackend() === 'basic_text')) {
    throw new Error('Le coffre du système est indisponible.');
  }
}

function registerVault() {
  const file = path.join(app.getPath('userData'), 'vault-v1.bin');
  ipcMain.handle('keo-vault:get', event => {
    checkSender(event);
    if (smoke || !fs.existsSync(file)) return { value: '' };
    requireEncryption();
    try {
      return { value: safeStorage.decryptString(fs.readFileSync(file)) };
    } catch {
      throw new Error('Lecture du coffre impossible.');
    }
  });
  ipcMain.handle('keo-vault:set', (event, value) => {
    checkSender(event);
    if (smoke || typeof value !== 'string' || value.length > 16384) {
      throw new Error('Écriture refusée.');
    }
    if (!value) {
      fs.rmSync(file, { force: true });
      return;
    }
    requireEncryption();
    const tmp = file + '.' + process.pid + '.tmp';
    try {
      fs.writeFileSync(tmp, safeStorage.encryptString(value), { mode: 0o600, flag: 'wx' });
      fs.renameSync(tmp, file);
    } catch {
      fs.rmSync(tmp, { force: true });
      throw new Error('Écriture du coffre impossible.');
    }
  });
}

async function verifyDisplay(contents) {
  if (!path.isAbsolute(smoke) || path.extname(smoke).toLowerCase() !== '.png') throw Error();
  for (let attempt = 0; attempt < 100; attempt++) {
    await pause(200);
    if (!samePage(contents.getURL())) throw Error('Page inattendue');
    const ready = await contents.executeJavaScript(`(() => {
      const visible = element => element.checkVisibility({opacityProperty: true, visibilityProperty: true})
        && element.getBoundingClientRect().width > 0 && element.getBoundingClientRect().height > 0;
      return document.body.dataset.ready === 'yes' &&
        [...document.querySelectorAll('h1')].some(el => visible(el) && el.textContent.includes('KEO Guardrail')) &&
        [...document.querySelectorAll('button')].some(el => visible(el) && el.textContent.includes('Envoyer'));
    })()`);
    if (!ready) continue;
    const capture = await contents.capturePage();
    if (capture.isEmpty()) continue;
    fs.writeFileSync(smoke, capture.toPNG(), { flag: 'wx' });
    return;
  }
  throw Error();
}

app.whenReady().then(async () => {
  trace('Démarrage');
  registerVault();
  win = new BrowserWindow({
    title: 'KEO Guardrail', width: 1080, height: 820, autoHideMenuBar: true,
    webPreferences: {
      contextIsolation: true, sandbox: true, nodeIntegration: false, webSecurity: true,
      devTools: false, webviewTag: false, partition: 'persist:keo',
      preload: path.join(__dirname, 'preload.cjs')
    }
  });
  win.removeMenu();
  const contents = win.webContents;
  contents.session.setPermissionRequestHandler((_wc, _permission, done) => done(false));
  contents.session.setPermissionCheckHandler(() => false);
  contents.session.on('will-download', event => event.preventDefault());
  contents.setWindowOpenHandler(() => ({ action: 'deny' }));
  for (const name of ['will-navigate', 'will-frame-navigate', 'will-redirect', 'will-attach-webview']) {
    contents.on(name, event => event.preventDefault());
  }
  contents.on('render-process-gone', () => app.exit(1));
  contents.on('did-fail-load', (_ev, code, cause) => trace([code, cause]));
  await win.loadURL(expected);
  trace('Document ouvert');
  if (smoke) {
    await verifyDisplay(contents);
    app.exit(0);
  }
}).catch(error => {
  trace(error.stack);
  console.error('Impossible de démarrer ou de vérifier KEO Guardrail.');
  app.exit(1);
});
app.on('window-all-closed', () => app.quit());
