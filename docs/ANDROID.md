# Android build and releases

The Android target wraps the same bundled Vite/Svelte app with Capacitor 6. The native project uses Kotlin, Gradle Kotlin DSL, Java/JVM 17 toolchains, application ID `com.mealhearth.app`, minSdk 24, targetSdk 34, compileSdk 34, versionName `1.0.0`, versionCode `1`. Its default manifest intentionally has no `INTERNET`, installer, or broad external-storage permission. App data remains in the WebView's local IndexedDB; first install needs no login or server.

## Local build

Use Node 22, JDK 17, Android SDK platform 34, and build-tools 34.0.0:

```sh
npm ci
npm run build
npx cap sync android
npm run check:android
cd android
./gradlew --no-daemon assembleDebug
```

The local output is `android/app/build/outputs/apk/debug/app-debug.apk`. The SDK/Gradle build is independent of the Vercel static build.

## CI artifact and tag release

`.github/workflows/android-apk.yml` checks the TypeScript prohibition before setup, builds the web assets, syncs Capacitor, checks app ID/SDK/permissions, assembles a debug-signed APK, and verifies its APK signature and package name. It calculates the SHA-256 from the actual APK and writes `artifacts/verification-report.json`. On pushes of `v*` tags, the workflow creates a prerelease and attaches the APK plus verification report. The artifact is explicitly a **debug-signed CI build**, not a Play Store production-signed release. A release keystore is not stored in the repository and no production signing identity is claimed.

## Current native limitations

The wrapper build configuration is present, but the Android-specific Storage Access Framework `DocumentIO` bridge, native import/export streaming, APK hub checksum UI, and automated Android runtime/device tests are not implemented in this checkout. Browser file inputs/downloads remain the web fallback; do not represent this as complete native document integration. CI must pass before a tag/release URL is advertised.
