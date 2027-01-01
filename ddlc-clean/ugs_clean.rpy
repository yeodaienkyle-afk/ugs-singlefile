# UGS horror filter for Doki Doki fan mods. Loaded as a loose script next to the mod's own files.
# It does not change any story text. It swaps the scary pictures and sounds for harmless ones.
init 1500 python:
    import re as _ugs_re, base64 as _ugs_b64, io as _ugs_io, sys as _ugs_sys
    import renpy.loader as _ugs_ldr

    _UGS_SILENT = _ugs_b64.b64decode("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")
    _UGS_BLANK = _ugs_b64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==")

    # scary music and sounds that have a calm version: play that instead
    _UGS_SWAP = {
        "bgm/2g.ogg": "bgm/2.ogg", "bgm/2g2.ogg": "bgm/2.ogg", "bgm/3g.ogg": "bgm/3.ogg", "bgm/3g2.ogg": "bgm/3.ogg",
        "bgm/4g.ogg": "bgm/4.ogg", "bgm/5_ghost.ogg": "bgm/5.ogg", "bgm/6g.ogg": "bgm/6.ogg", "bgm/7g.ogg": "bgm/7.ogg",
        "bgm/9g.ogg": "bgm/9.ogg", "bgm/ghostmenu.ogg": "bgm/1.ogg",
    }
    # silent
    _UGS_QUIET = set(["bgm/d.ogg", "bgm/g1.ogg", "bgm/g2.ogg", "bgm/heartbeat.ogg", "bgm/s_kill_early.ogg",
        "sfx/crack.ogg", "sfx/eyes.ogg", "sfx/fall.ogg", "sfx/fall2.ogg", "sfx/giggle.ogg", "sfx/glitch1.ogg", "sfx/glitch2.ogg",
        "sfx/glitch3.ogg", "sfx/gnid.ogg", "sfx/interference.ogg", "sfx/monikapound.ogg", "sfx/mscare.ogg",
        "sfx/s_kill_glitch1.ogg", "sfx/stab.ogg", "sfx/yuri-kill.ogg",
        "gui/sfx/glitch1.ogg", "gui/sfx/glitch2.ogg", "gui/sfx/glitch3.ogg", "gui/sfx/mscare.ogg",
        "gui/sfx/s_kill_glitch1.ogg", "gui/sfx/select_glitch.ogg", "gui/sfx/stab.ogg", "gui/sfx/yuri-kill.ogg"])
    # pictures that disappear
    _UGS_HIDE = _ugs_re.compile(
        r"^(images/cg/(s_kill|y_kill/)|images/yuri/(stab/|eyes|glitch|0b\.)|images/bg/veinmask|images/poem_special/|images/monika/g[34]|gui/poemgame/y_sticker_2g|images/natsuki/(ghost|scream|blackeyes|glitch)"
        r"|images/sayori/(end-)?glitch|images/monika/g[12]\.|images/cg/monika/(monika_scare|monika_glitch|monika_bg_glitch)"
        r"|images/bg/(end-glitch|eyes|glitch|noise|notebook-glitch|poem-glitch|splash-glitch|warning2)"
        r"|gui/(blood_drop|menu_art_[mnsy]_ghost|overlay/confirm_glitch|poemgame/y_sticker_(1_broken|cut_))"
        r")", _ugs_re.I)
    # any file of any mod whose name plainly says gore or a scare (pictures and sounds)
    _UGS_WORDS = _ugs_re.compile(r"(^|[/_\- ])(gore|blood[a-z]*|bleed[a-z]*|vomit[a-z]*|puke|corpse|gory|noose|hang[a-z]*|suicide|jumpscare|scare[a-z]*|scream[a-z]*|stab[a-z]*|kill[a-z0-9_]*|deathcg|death_cg|dead_body|glitch[a-z0-9]*|skull|guts|creepy|horror|nightmare|ghost[a-z0-9]*)([/_.\- 0-9]|$)", _ugs_re.I)

    _ugs_seen = {}
    _ugs_orig_load = _ugs_ldr.load

    def _ugs_kind(n):
        low = n.lower()
        if low.endswith((".ogg", ".mp3", ".wav", ".opus", ".flac")):
            return "a"
        if low.endswith((".png", ".jpg", ".jpeg", ".webp", ".avif")):
            return "i"
        return None

    def _ugs_load(name, *args, **kwargs):
        try:
            n = name.replace("\\", "/")
            if n.startswith("game/"):
                n = n[5:]
            k = _ugs_kind(n)
            if k is not None:
                low = n.lower()
                if low in _UGS_SWAP:
                    return _ugs_orig_load(_UGS_SWAP[low], *args, **kwargs)
                if k == "a" and (low in _UGS_QUIET or _UGS_WORDS.search(low)):
                    _ugs_seen[low] = 1
                    return _ugs_io.BytesIO(_UGS_SILENT)
                if k == "i" and (_UGS_HIDE.search(n) or _UGS_WORDS.search(low)):
                    _ugs_seen[low] = 1
                    return _ugs_io.BytesIO(_UGS_BLANK)
        except Exception:
            pass
        return _ugs_orig_load(name, *args, **kwargs)

    _ugs_ldr.load = _ugs_load
    _ugs_sys.stderr.write("UGS clean filter on\n")

    # no screen-shaking
    for _n in ("vpunch", "hpunch", "ghost_menu"):
        try:
            if hasattr(store, _n) and _n != "ghost_menu":
                setattr(store, _n, Dissolve(0.1))
        except Exception:
            pass
