#!/usr/bin/env bash
set -euo pipefail
mkdir -p evidence release
pkg=org.keo.guardrail
adb shell wm size 1080x2400
adb shell wm density 280
sleep 2
test_app() {
  local stage="$1" apk="$2"
  adb install "$apk"
  adb logcat -c
  adb shell am start -W -n "$pkg/.MainActivity"
  local status=0 pid
  pid=$(adb shell pidof -s "$pkg" | tr -d '\r')
  [[ "$pid" =~ ^[0-9]+$ ]]
  echo "Processus KEO $pid"
  python3 scripts/smoke-ui.py "$stage" || status=1
  adb exec-out screencap -p > "evidence/$stage-fin.png"
  adb logcat -d '*:E' > "$RUNNER_TEMP/$stage-errors.log"
  grep -Ei 'AndroidRuntime|FATAL EXCEPTION|Fatal signal|org.keo.guardrail|Capacitor' "$RUNNER_TEMP/$stage-errors.log" > "evidence/$stage-logcat.txt" || true
  # Le processus d’automatisation peut échouer séparément. Conserver ses traces.
  adb logcat -d --pid="$pid" '*:E' > "evidence/$stage-app.txt"
  if grep -Eiq 'FATAL EXCEPTION|Fatal signal|AndroidRuntime.*Process: org.keo.guardrail' "evidence/$stage-app.txt" ||
     grep -Eq 'Process: org[.]keo[.]guardrail|Fatal signal.*org[.]keo[.]guardrail' "evidence/$stage-logcat.txt"; then
    echo "Arrêt anormal détecté durant $stage"
    return 1
  fi
  test "$pid" = "$(adb shell pidof -s "$pkg" | tr -d '\r')"
  test "$status" = 0
  adb uninstall "$pkg"
}
test_app debug android/app/build/outputs/apk/debug/app-debug.apk
(cd android && ./gradlew :app:assembleRelease)
tools=$(find "$ANDROID_HOME/build-tools" -mindepth 1 -maxdepth 1 -type d | sort -V | tail -1)
keydir=$(mktemp -d)
trap 'rm -f "$keydir/test.jks" "$keydir/aligned.apk"' EXIT
export TEST_PASSWORD="$(openssl rand -hex 32)"
keytool -genkeypair -keystore "$keydir/test.jks" -alias ci -keyalg RSA -keysize 3072 -validity 30 -dname 'CN=KEO Test' -storepass:env TEST_PASSWORD -keypass:env TEST_PASSWORD
apk=release/KEO-Guardrail-Android.apk
"$tools/zipalign" -f 4 android/app/build/outputs/apk/release/app-release-unsigned.apk "$keydir/aligned.apk"
"$tools/apksigner" sign --ks "$keydir/test.jks" --ks-pass env:TEST_PASSWORD --out "$apk" "$keydir/aligned.apk"
unset TEST_PASSWORD
"$tools/apksigner" verify --verbose "$apk"
test_app release "$apk"
