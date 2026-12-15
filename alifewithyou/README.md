# A Life With You 4.2.0 (Py2, Ren'Py 7)

A Doki Doki Literature Club mod release, hotfix v3.

- release: https://github.com/yeodaienkyle-afk/ugs-singlefile/releases/tag/alife-v4.2.0 (single zip asset)
- official zip: https://www.mediafire.com/file/dyhhw84syuvbak7/aLifeWithYou-4.2.0-Py2-Renpy7Mod_%28Hotfix_v3%29.zip/file

## The build

`aLifeWithYou-4.2.0-Py2-Renpy7Mod/` is the full 296 MB PC release (Windows, macOS, Linux), copied out
of the official zip with the macOS metadata junk stripped. Download the folder, unpack it, and run
the launcher inside (`aLifeWithYou.exe`, the `.app`, or `LinuxLauncher.sh`).

The release packs its art, audio and script assets into one 256 MB `game/mod_assets.rpa`, which is
over GitHub's 100 MB per-file cap. That archive is split into three parts in `game/`
(`mod_assets.rpa`, `mod_assets2.rpa`, `mod_assets3.rpa`, each under 95 MB). Ren'Py indexes every
`.rpa` in the game directory and merges them, so all three are read as one archive and nothing needs
rejoining. Every entry was verified byte for byte against the original archive.

Note: jsdelivr refuses files over 20 MB, so these parts are for download, not CDN/browser play.

All credit goes to the mod's creators. Not affiliated with Team Salvato.
