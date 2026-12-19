# Third-party notices

Dependency versions below are the versions resolved in `package-lock.json` at this checkout. The application bundles no remote fonts and no third-party script/CDN assets.

| Dependency | Version | License | Upstream |
|---|---:|---|---|
| Svelte | 5.61.1 | MIT | https://github.com/sveltejs/svelte |
| Vite | 6.4.6 | MIT | https://github.com/vitejs/vite |
| @sveltejs/vite-plugin-svelte | 5.1.1 | MIT | https://github.com/sveltejs/vite-plugin-svelte |
| @capacitor/core | 6.2.4 | MIT | https://github.com/ionic-team/capacitor |
| @capacitor/android | 6.2.4 | MIT | https://github.com/ionic-team/capacitor |
| @capacitor/cli | 6.2.4 | MIT | https://github.com/ionic-team/capacitor |
| fflate | 0.8.4 | MIT | https://github.com/101arrowz/fflate |
| fake-indexeddb (test only) | 6.2.9 | MIT | https://github.com/dumbmatter/fakeIndexedDB |
| Android Gradle Plugin | 8.2.1 | Apache-2.0 | https://developer.android.com/build |
| Kotlin Gradle plugin | 1.9.22 | Apache-2.0 | https://github.com/JetBrains/kotlin |
| Gradle wrapper | 8.2.1 | Apache-2.0 | https://github.com/gradle/gradle |
| AndroidX AppCompat | 1.6.1 | Apache-2.0 | https://developer.android.com/jetpack/androidx |
| AndroidX CoordinatorLayout | 1.2.0 | Apache-2.0 | https://developer.android.com/jetpack/androidx |

The Python reference engine uses only Python's standard library and has no third-party runtime dependency. The repository does not currently vendor a QR generator or include QR output.

## Runtime-loaded client

Home Beacon client `2.2.0` is loaded from `https://home-beacon.vercel.app/home-beacon.js` using the project ID and Supabase URL/publishable key configured by the project owner. It is not vendored or pinned by an integrity hash in this repository. Its license, contents, and runtime network behavior have not been independently audited here; the script executes with the privileges available to the page.
