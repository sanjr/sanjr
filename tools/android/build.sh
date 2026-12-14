#!/usr/bin/env bash
# Builds the COPA MCQ Android app (signed APK) without Gradle.
# Needs: JDK 17+, Android SDK with platforms;android-35 and build-tools;35.0.0 (ANDROID_HOME).
# Signing key: tools/android/keystore/copamcq.jks + keystore/password.txt (NOT in git – keep them safe:
# the same key is needed for every future update of the app).
set -euo pipefail
cd "$(dirname "$0")"
SDK="${ANDROID_HOME:-/opt/android}"; BT="$SDK/build-tools/35.0.0"; JAR="$SDK/platforms/android-35/android.jar"
OUT=build; rm -rf "$OUT"; mkdir -p "$OUT/res" "$OUT/gen" "$OUT/classes" "$OUT/dex"
"$BT/aapt2" compile --dir res -o "$OUT/res/"
"$BT/aapt2" link -I "$JAR" --manifest AndroidManifest.xml -A assets --java "$OUT/gen" -o "$OUT/unsigned.apk" "$OUT"/res/*.flat
javac -nowarn --release 17 -classpath "$JAR" -d "$OUT/classes" $(find src "$OUT/gen" -name '*.java') 2>&1 | grep -v "^Picked up" || true
"$BT/d8" --release --min-api 23 --lib "$JAR" --output "$OUT/dex" $(find "$OUT/classes" -name '*.class')
(cd "$OUT/dex" && zip -q -u ../unsigned.apk classes.dex)
"$BT/zipalign" -f -p 4 "$OUT/unsigned.apk" "$OUT/aligned.apk"
if [ ! -f keystore/copamcq.jks ]; then
  mkdir -p keystore; head -c 24 /dev/urandom | base64 | tr -dc 'A-Za-z0-9' > keystore/password.txt
  keytool -genkeypair -keystore keystore/copamcq.jks -storepass "$(cat keystore/password.txt)" -keypass "$(cat keystore/password.txt)" \
    -alias copamcq -keyalg RSA -keysize 4096 -validity 10000 -dname "CN=COPA MCQ, O=COPA MCQ, C=IN" 2>&1 | grep -v "^Picked up" || true
fi
KSPASS="$(cat keystore/password.txt)" "$BT/apksigner" sign --ks keystore/copamcq.jks --ks-key-alias copamcq --ks-pass env:KSPASS --key-pass env:KSPASS --v4-signing-enabled false \
  --out ../../downloads/COPA-MCQ.apk "$OUT/aligned.apk"
"$BT/apksigner" verify ../../downloads/COPA-MCQ.apk && ls -l ../../downloads/COPA-MCQ.apk
