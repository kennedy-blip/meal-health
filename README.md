# MEAL-HEARTH

An offline-first recipe, meal-planning, pantry and shopping studio. This checkout contains the browser app and an exact-arithmetic engine mirror. Run it with Node 22:

```sh
npm ci
npm run dev
```

`npm run build` creates the static Vite build in `dist/` and writes `source-audit.json`. `npm test`, `npm run check:ts`, `npm run golden`, and `npm run parity` exercise the implemented engine and source checks. Python reference tests can be run with `PYTHONPATH=engine-py python3 -m unittest discover -s engine-py/tests` (the supported reference runtime is Python 3.12+).

## Current implementation scope

The browser app stores its recipes, week slots, pantry, shopping lists, preferences, and paused cook-timer state in one IndexedDB database named `meal-hearth`, with five stores. It starts empty. It includes recipe create/edit/delete, local recipe favorites with a favorites filter, paste preview, exact scaling, a seven-day plan, pantry subtraction, persistent checked shopping items, CSV/text export, and a foreground-only cook timer. The core app has no sign-in or built-in analytics; the Home Beacon client is an externally hosted integration whose collection behavior is not audited here. There is no nutrition analysis, recipe website/photo/OCR import, AI generation, or substitution advice.

This repository includes a Capacitor 6 Android wrapper and a CI workflow that builds and verifies a debug-signed APK on Android-capable runners, including tagged prereleases. The tagged workflow has produced verified debug-signed CI APK releases; its CI key is not a production/Play Store signing identity. The native Storage Access Framework Document I/O bridge and device runtime tests are not implemented. Sync UI/relay, encrypted ZIP backup/restore, role presets, WebGL underlay, Admin Inspector, and the complete acceptance suite also remain unfinished. No APK checksum or download is advertised by the app itself. See [docs/ANDROID.md](docs/ANDROID.md). Do not treat this checkout as satisfying the remaining release targets.

## Local-first & scope notes

- Recipes, plans and pantry remain device-local. The user-configured Home Beacon client is loaded remotely from `home-beacon.vercel.app` with the supplied project ID and Supabase endpoint; it introduces third-party JavaScript/network activity whose behavior is not audited by this repository.
- Scaling uses exact rational arithmetic. Display rounding happens only at presentation time.
- Kitchen conversion constants are common conventions; small differences from other tables are expected. Mass and volume are never converted into one another because densities are unknown.
- Ingredient names are not singularized or translated. “egg” and “eggs” differ unless the user aliases them.
- Lines the parser cannot read remain as written and are flagged. The app does not guess.
- Timers run only while the app is open, pause on hide/close, and do not send notifications or use background execution.
- Export writes values verbatim. Spreadsheet applications may interpret cells beginning with `=`, `+`, `-`, or `@`; the app does not alter them.
- Roles, if introduced, are local presentation settings, not security boundaries. Frame Preview grants no native permission.
- The Android core has no sign-in or built-in analytics. The Home Beacon client is remote JavaScript and may make network requests.

See [docs/SCOPE.md](docs/SCOPE.md) for the current boundary and [LICENSE](LICENSE) for licensing.
