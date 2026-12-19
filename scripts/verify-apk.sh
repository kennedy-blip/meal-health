#!/usr/bin/env bash
set -euo pipefail
APK_PATH="${1:-android/app/build/outputs/apk/debug/app-debug.apk}"
REPORT_PATH="${2:-artifacts/verification-report.json}"
mkdir -p "$(dirname "$REPORT_PATH")"
[[ -f "$APK_PATH" ]] || { echo "APK not found: $APK_PATH" >&2; exit 2; }
command -v apksigner >/dev/null 2>&1 || { echo "apksigner is required" >&2; exit 2; }
command -v aapt2 >/dev/null 2>&1 || { echo "aapt2 is required" >&2; exit 2; }
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT
set +e
apksigner verify --print-certs "$APK_PATH" > "$TMP_DIR/cert.txt" 2>&1
SIGNER_EXIT=$?
aapt2 dump badging "$APK_PATH" > "$TMP_DIR/badging.txt" 2>&1
BADGING_EXIT=$?
aapt2 dump permissions "$APK_PATH" > "$TMP_DIR/permissions.txt" 2>&1
PERMISSIONS_EXIT=$?
set -e
APPLICATION_ID="$(sed -n "s/^package: name='\([^']*\)'.*/\1/p" "$TMP_DIR/badging.txt" | head -n 1)"
VERSION_CODE="$(sed -n "s/^package:.*versionCode='\([^']*\)'.*/\1/p" "$TMP_DIR/badging.txt" | head -n 1)"
VERSION_NAME="$(sed -n "s/^package:.*versionName='\([^']*\)'.*/\1/p" "$TMP_DIR/badging.txt" | head -n 1)"
FORBIDDEN_PERMISSIONS='android\.permission\.(INTERNET|REQUEST_INSTALL_PACKAGES|READ_EXTERNAL_STORAGE|WRITE_EXTERNAL_STORAGE|READ_MEDIA_[A-Z_]+)'
if grep -Eq "$FORBIDDEN_PERMISSIONS" "$TMP_DIR/permissions.txt"; then PERMISSIONS_OK=false; else PERMISSIONS_OK=true; fi
SHA256="$(sha256sum "$APK_PATH" | awk '{print $1}')"
VERIFIED=false
if [[ "$SIGNER_EXIT" -eq 0 && "$BADGING_EXIT" -eq 0 && "$PERMISSIONS_EXIT" -eq 0 && "$APPLICATION_ID" == "com.mealhearth.app" && "$VERSION_CODE" == "1" && "$VERSION_NAME" == "1.0.0" && "$PERMISSIONS_OK" == true ]]; then VERIFIED=true; fi
python3 - "$REPORT_PATH" "$SHA256" "$APPLICATION_ID" "$VERSION_CODE" "$VERSION_NAME" "$SIGNER_EXIT" "$BADGING_EXIT" "$PERMISSIONS_EXIT" "$PERMISSIONS_OK" "$VERIFIED" <<'PY'
import datetime,json,sys
path,sha,app,version_code,version_name,signer,badging,permission_exit,permission_ok,verified=sys.argv[1:]
report={'sha256':sha,'applicationId':app,'versionCode':int(version_code) if version_code.isdigit() else version_code,'versionName':version_name,'apksignerExitCode':int(signer),'aapt2ExitCode':int(badging),'permissionDumpExitCode':int(permission_exit),'permissionsVerified':permission_ok=='true','verified':verified=='true','verifiedAtUtc':datetime.datetime.now(datetime.timezone.utc).isoformat().replace('+00:00','Z')}
with open(path,'w',encoding='utf-8') as stream: json.dump(report,stream,indent=2);stream.write('\n')
PY
if [[ "$VERIFIED" != true ]]; then echo "APK verification failed (signer=$SIGNER_EXIT, aapt2=$BADGING_EXIT, permissions=$PERMISSIONS_EXIT/$PERMISSIONS_OK, package=$APPLICATION_ID, version=$VERSION_NAME/$VERSION_CODE)" >&2; exit 1; fi
echo "Verified APK: applicationId=$APPLICATION_ID version=$VERSION_NAME ($VERSION_CODE) sha256=$SHA256"
