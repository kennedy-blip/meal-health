# Scope and limitations

MEAL-HEARTH is designed as a private, offline-first kitchen organizer. This document distinguishes the target product scope from what this repository currently implements.

## Product limits

- No nutrition data, calorie counts, or dietary analysis.
- No recipe import from websites, photo/OCR import, AI recipe generation, or substitution suggestions.
- Unit conversions use fixed app constants. Mass and volume are never converted into each other, because ingredient density is unknown. The constants are common kitchen conventions; small differences from other tables are expected.
- Ingredient names are not singularized or translated. `egg` and `eggs` are different names unless the user aliases them.
- Parser-unreadable lines stay as written and are flagged; the app never guesses.
- Cook timers run only while the app is open. There are no notifications or background execution.
- Export writes values verbatim. Spreadsheet applications may interpret cells beginning with `=`, `+`, `-`, or `@`; the app does not alter those values.
- Optional encrypted sync, when implemented, stores ciphertext on a self-hosted relay. The relay operator can still see metadata including workspace ID, operation timing, and payload sizes.
- Roles are local presentation roles, not security boundaries.
- Frame Preview grants no native permission.
- Android core has no sign-in or built-in analytics. The Home Beacon script is a user-requested remote JavaScript integration; it executes in the page and may send network traffic. Its source, license and collection behavior are not audited by this repository.

## Current repository status

Implemented in the current browser application: local recipe CRUD and persistent favorites, a favorites filter, paste-to-preview, exact serving scaling, a seven-day/four-meal grid, pantry-aware list generation, saved checked items, CSV/plain-text export, a paused-on-hide cook timer, themes, and phone-frame preview. Core app records are device-local in the single IndexedDB database `meal-hearth` (five stores). The configured Home Beacon integration is an exception to a fully local-only network boundary: its remote code is loaded from `home-beacon.vercel.app` with the project-provided Supabase settings.

A Capacitor Android wrapper and tagged CI workflow produced a verified debug-signed APK at `v1.0.0-ci.1`. The CI key is not a production/Play Store signing identity. Not shipped in this checkout: sync client/relay, encrypted portable backups and restore, full ingredient-line editing in import preview, complete role/preset behavior, WebGL hardware gate, Admin Inspector, full Capacitor Document I/O bridge, complete migration/restore tests, E2E browser suite, and all release acceptance checks. The app does not currently surface the verified APK URL itself.
