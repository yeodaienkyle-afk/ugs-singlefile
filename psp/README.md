# PSP page

Copy this whole `psp/` folder into your Firebase `public/` folder (so it is served at `/psp/`),
add the `headers` block from `firebase.json.example` to your `firebase.json`, then run
`firebase deploy --only hosting`.

Check: open `/psp/`, press F12 and type `crossOriginIsolated` in the Console. It must say `true`.

GitHub Pages cannot set headers, so there `coi-serviceworker.js` adds them (the page reloads once).

Emulator: EmulatorJS 4.2.3 (GPL-3.0, see EMULATORJS-LICENSE) with the PPSSPP core. coi-serviceworker is MIT.
No game files are included. Choose your own .iso/.cso/.pbp file.
