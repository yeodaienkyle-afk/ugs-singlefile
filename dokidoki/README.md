# Because I Like Pink and Blue

A Doki Doki Literature Club mod by **Doki Doki DaEs!** (romance / drama, very short, full release Jun 21, 2026).

- listing: https://dokimods.me/mods/because-i-like-pink-and-blue
- download: https://www.mediafire.com/file/e7z8333wuz3bb3b/BecauseIlikePinkandBlue-Renpy7Mod.zip/file
- `index.html` in this folder is the hub page for it (`thumbnail.jpg` is the cover art)

## The build

`BecauseIlikePinkandBlue-Renpy7Mod/` is the full 735 MB PC release (Windows, macOS, Linux), copied
out of the official zip. Download the folder, unpack it, and run the launcher inside
(`BecauseIlikePinkandBlue-32.exe`, the `.app`, or the `.sh`).

The release packs its art, audio and script assets into one 743 MB `game/mod_assets.rpa`, which is
over GitHub's 100 MB per-file cap. That archive is split into nine parts in `game/`
(`mod_assets.rpa`, `mod_assets2.rpa` … `mod_assets9.rpa`, each under 95 MB). Ren'Py indexes every
`.rpa` in the game directory and merges them, so all nine are read as one archive and nothing needs
rejoining. Every entry was verified byte for byte against the original archive.

Note: jsdelivr refuses files over 20 MB, so these parts are for download, not CDN/browser play.

All credit goes to Doki Doki DaEs! and the DokiMods team. Not affiliated with Team Salvato.
