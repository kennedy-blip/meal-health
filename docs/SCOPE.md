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
- Android has no sign-in and no analytics.

## Current repository status

Implemented in the current browser application: local recipe CRUD, paste-to-preview, exact serving scaling, a seven-day/four-meal grid, pantry-aware list generation, saved checked items, CSV/plain-text export, a paused-on-hide cook timer, themes, and phone-frame preview. Data is device-local in the single IndexedDB database `meal-hearth` (five stores).

A Capacitor Android wrapper and tagged CI debug-APK workflow are configured, but no APK is verified until that workflow actually passes. The debug CI key is not a production/Play Store signing identity. Not shipped in this checkout: sync client/relay, encrypted portable backups and restore, full ingredient-line editing in import preview, complete role/preset behavior, WebGL hardware gate, Admin Inspector, full Capacitor Document I/O bridge, complete migration/restore tests, E2E browser suite, and all release acceptance checks. No APK URL or checksum is advertised by the app unless a real verified artifact is available.
