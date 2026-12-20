// Run after the web build. Only the generated Android shell is patched.
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
process.chdir(fileURLToPath(new URL('../', import.meta.url)));
if (!existsSync('dist/index.html')) throw new Error('Construire dist avant Android.');
function cap(action) {
  execFileSync('npx', ['--no-install', 'cap', action, 'android'], {
    stdio: 'inherit', shell: process.platform === 'win32'
  });
}
if (!existsSync('android')) cap('add');
const main = 'android/app/src/main/';
const pkg = main + 'java/org/keo/guardrail/';
const manifest = main + 'AndroidManifest.xml';
const activity = pkg + 'MainActivity.java';
const read = path => readFileSync(path, 'utf8');
let xml = read(manifest);
for (const name of ['allowBackup','fullBackupContent','usesCleartextTraffic']) {
  const attr = new RegExp('android:' + name + '="[^"]*"');
  const safe = 'android:' + name + '="false"';
  xml = attr.test(xml) ? xml.replace(attr, safe) : xml.replace('<application', '<application\n        ' + safe);
}
if (!xml.includes('android.permission.INTERNET')) {
  xml = xml.replace('</manifest>', '    <uses-permission android:name="android.permission.INTERNET" />\n</manifest>');
}
writeFileSync(manifest, xml);
let java = read(activity);
if (!java.includes('registerPlugin(VaultPlugin.class)')) {
  if (java.includes('onCreate(') || !java.includes('extends BridgeActivity {')) {
    throw new Error('MainActivity personnalisée. Vérifier manuellement l’enregistrement de Vault.');
  }
  java = java.replace('extends BridgeActivity {', `extends BridgeActivity {
    @Override
    public void onCreate(android.os.Bundle state) {
        registerPlugin(VaultPlugin.class);
        super.onCreate(state);
    }
`);
  writeFileSync(activity, java);
}
writeFileSync(pkg + 'VaultPlugin.java', `package org.keo.guardrail;

import android.security.keystore.KeyGenParameterSpec;
import android.security.keystore.KeyProperties;
import android.util.AtomicFile;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import java.io.File;
import java.io.FileOutputStream;
import java.nio.charset.StandardCharsets;
import java.security.KeyStore;
import javax.crypto.Cipher;
import javax.crypto.KeyGenerator;
import javax.crypto.SecretKey;
import javax.crypto.spec.GCMParameterSpec;

@CapacitorPlugin(name = "Vault")
public class VaultPlugin extends Plugin {
    private static final String ALIAS = "org.keo.guardrail.token.v1";
    private static final String STORE = "AndroidKeyStore";
    private static final String ALGORITHM = "AES/GCM/NoPadding";

    private AtomicFile file() {
        return new AtomicFile(new File(getContext().getNoBackupFilesDir(), "vault-v1.bin"));
    }

    private SecretKey key(boolean create) throws Exception {
        KeyStore store = KeyStore.getInstance(STORE);
        store.load(null);
        if (store.containsAlias(ALIAS)) return (SecretKey) store.getKey(ALIAS, null);
        if (!create) throw new IllegalStateException();
        KeyGenerator gen = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, STORE);
        gen.init(new KeyGenParameterSpec.Builder(ALIAS,
            KeyProperties.PURPOSE_ENCRYPT | KeyProperties.PURPOSE_DECRYPT)
            .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
            .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
            .setKeySize(256).build());
        return gen.generateKey();
    }

    @PluginMethod
    public synchronized void get(PluginCall call) {
        try {
            AtomicFile vault = file();
            String value = "";
            if (vault.getBaseFile().exists()) {
                byte[] blob = vault.readFully();
                if (blob.length < 28) throw new IllegalStateException();
                Cipher cipher = Cipher.getInstance(ALGORITHM);
                cipher.init(Cipher.DECRYPT_MODE, key(false), new GCMParameterSpec(128, blob, 0, 12));
                value = new String(cipher.doFinal(blob, 12, blob.length - 12), StandardCharsets.UTF_8);
            }
            JSObject result = new JSObject();
            result.put("value", value);
            call.resolve(result);
        } catch (Exception e) {
            call.reject("Lecture du coffre impossible");
        }
    }

    @PluginMethod
    public synchronized void set(PluginCall call) {
        String value = call.getString("value");
        if (value == null) {
            call.reject("Valeur manquante");
            return;
        }
        try {
            AtomicFile vault = file();
            if (value.isEmpty()) {
                vault.delete();
                KeyStore store = KeyStore.getInstance(STORE);
                store.load(null);
                if (store.containsAlias(ALIAS)) store.deleteEntry(ALIAS);
                if (vault.getBaseFile().exists()) throw new IllegalStateException();
            } else {
                Cipher cipher = Cipher.getInstance(ALGORITHM);
                cipher.init(Cipher.ENCRYPT_MODE, key(true));
                byte[] iv = cipher.getIV();
                if (iv.length != 12) throw new IllegalStateException();
                byte[] encrypted = cipher.doFinal(value.getBytes(StandardCharsets.UTF_8));
                FileOutputStream stream = vault.startWrite();
                try {
                    stream.write(iv);
                    stream.write(encrypted);
                    vault.finishWrite(stream);
                } catch (Exception e) {
                    vault.failWrite(stream);
                    throw e;
                }
            }
            call.resolve();
        } catch (Exception e) {
            call.reject("Écriture du coffre impossible");
        }
    }
}
`);
cap('sync');
