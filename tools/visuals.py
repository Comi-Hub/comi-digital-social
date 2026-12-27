"""Visual blocks (HTML/CSS mockups) for Comi Digital carousels.

All mockups are invented, generic UIs: "Il tuo ristorante", "La tua azienda", "Concorrente A".
"""

VCSS = """
.visual { flex: 1; position: relative; display: flex; align-items: center; justify-content: center; margin-top: 36px; }
.pair { display: flex; gap: 56px; align-items: flex-end; justify-content: center; }
.col { display: flex; flex-direction: column; align-items: center; gap: 22px; }
.chip { display: inline-flex; align-items: center; gap: 12px; padding: 12px 22px; border-radius: 999px; font-size: 28px; font-weight: 600; letter-spacing: -0.01em; white-space: nowrap; }
.chip.bad { background: linear-gradient(rgba(255,92,122,0.16), rgba(255,92,122,0.16)), #0B1226; color: #FF7A93; border: 1.5px solid rgba(255,92,122,0.5); }
.chip.good { background: linear-gradient(rgba(0,195,154,0.16), rgba(0,195,154,0.16)), #0B1226; color: #3BE0B4; border: 1.5px solid rgba(0,195,154,0.5); }
.chip.info { background: linear-gradient(rgba(0,229,255,0.14), rgba(0,229,255,0.14)), #0B1226; color: #7DEBFF; border: 1.5px solid rgba(0,229,255,0.45); }
.float { position: absolute; z-index: 10; box-shadow: 0 12px 30px rgba(0,0,0,0.45); backdrop-filter: blur(6px); }

/* phone */
.phone { border-radius: 46px; padding: 11px; background: linear-gradient(145deg, #222c4a, #0b1122);
  box-shadow: 0 40px 90px rgba(0,0,0,0.55), 0 0 0 1.5px rgba(232,240,255,0.14), 0 0 120px rgba(0,229,255,0.10); position: relative; flex: none; }
.screen { width: 100%; height: 100%; border-radius: 36px; overflow: hidden; background: #fff; position: relative; color: #111827; font-family: 'Instrument Sans', sans-serif; }
.island { position: absolute; top: 10px; left: 50%; transform: translateX(-50%); width: 84px; height: 24px; border-radius: 20px; background: #0b1122; z-index: 5; }
.sb { height: 44px; }
.nav { display: flex; justify-content: space-between; align-items: center; padding: 6px 18px 12px; font-weight: 600; font-size: 15px; }
.burger { width: 20px; height: 12px; border-top: 2.5px solid #111; border-bottom: 2.5px solid #111; position: relative; }
.burger:after { content: ''; position: absolute; left: 0; right: 0; top: 2.5px; border-top: 2.5px solid #111; }
.hero { margin: 0 12px; border-radius: 16px; height: 150px; position: relative; overflow: hidden;
  background: radial-gradient(circle at 75% 35%, #f59e0b 0 22px, transparent 23px), radial-gradient(circle at 30% 70%, #dc2626 0 30px, transparent 31px),
  radial-gradient(circle at 60% 75%, #65a30d 0 14px, transparent 15px), linear-gradient(135deg, #7c2d12, #c2410c); }
.hero span { position: absolute; left: 14px; bottom: 12px; color: #fff; font-weight: 600; font-size: 19px; letter-spacing: -0.01em; }
.lines { padding: 14px 18px; display: flex; flex-direction: column; gap: 9px; }
.lines i { display: block; height: 9px; border-radius: 5px; background: #e5e7eb; }
.pdfbtn { margin: 6px 18px; display: flex; align-items: center; gap: 10px; padding: 10px 12px; border: 1.5px solid #e5e7eb; border-radius: 12px; font-size: 13px; color: #374151; }
.pdficon { width: 28px; height: 34px; border-radius: 4px; background: #dc2626; color: #fff; font-size: 9px; font-weight: 700; display: flex; align-items: flex-end; justify-content: center; padding-bottom: 4px; flex: none; }
.spinner { width: 46px; height: 46px; border-radius: 50%; border: 5px solid #e5e7eb; border-top-color: #9ca3af; }
.overlay { position: absolute; inset: 0; background: rgba(255,255,255,0.7); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; font-size: 14px; color: #6b7280; z-index: 4; }

/* pdf viewer */
.pdfbar { background: #374151; color: #e5e7eb; font-size: 12px; padding: 50px 14px 10px; display: flex; justify-content: space-between; }
.pdfpage { margin: 14px; background: #fff; box-shadow: 0 1px 6px rgba(0,0,0,0.25); padding: 14px 12px; display: flex; flex-direction: column; gap: 5px; }
.pdfpage i { display: block; height: 4px; background: #9ca3af; border-radius: 2px; }
.pdfpage b { display: block; height: 7px; width: 50%; background: #4b5563; border-radius: 2px; margin: 6px 0 3px; }
.pdfgray { background: #6b7280; height: 100%; }

/* menu page */
.mtitle { padding: 4px 18px 6px; font-size: 22px; font-weight: 600; }
.tabs { display: flex; gap: 8px; padding: 6px 18px 10px; }
.tabs span { font-size: 12px; padding: 6px 11px; border-radius: 999px; background: #f3f4f6; color: #374151; }
.tabs span.on { background: #111827; color: #fff; }
.item { display: flex; justify-content: space-between; align-items: baseline; padding: 11px 18px; border-bottom: 1px solid #f1f1f1; font-size: 15px; }
.item small { display: block; font-size: 11.5px; color: #6b7280; margin-top: 3px; }
.item b { font-weight: 600; }

/* info bar + actions */
.infocard { margin: 4px 12px 10px; border-radius: 14px; background: #f9fafb; border: 1px solid #eef0f3; padding: 12px 14px; font-size: 13.5px; display: flex; flex-direction: column; gap: 7px; }
.open { color: #059669; font-weight: 600; display: flex; align-items: center; gap: 7px; }
.open:before { content: ''; width: 9px; height: 9px; border-radius: 50%; background: #10b981; }
.btnrow { display: flex; gap: 8px; margin-top: 4px; }
.btnrow span { flex: 1; text-align: center; padding: 9px 0; border-radius: 10px; font-size: 13px; font-weight: 600; background: #111827; color: #fff; }
.btnrow span.alt { background: #fff; color: #111827; border: 1.5px solid #e5e7eb; }
.actionbar { position: absolute; left: 10px; right: 10px; bottom: 14px; display: flex; gap: 8px; z-index: 3; }
.actionbar span { flex: 1; text-align: center; padding: 14px 0; border-radius: 12px; font-size: 13px; font-weight: 600; background: #f3f4f6; color: #111827; }
.actionbar span.wa { background: #25D366; color: #fff; }
.actionbar span.go { background: #111827; color: #fff; position: relative; }
.ripple { position: absolute; width: 150px; height: 150px; border-radius: 50%; border: 3px solid rgba(0,229,255,0.85); z-index: 6;
  box-shadow: 0 0 0 22px rgba(0,229,255,0.18), 0 0 0 46px rgba(0,229,255,0.08); }

/* photo cards */
.photo { width: 400px; height: 400px; border-radius: 28px; overflow: hidden; position: relative; box-shadow: 0 30px 70px rgba(0,0,0,0.5), 0 0 0 1.5px rgba(232,240,255,0.12); }
.mosaic { display: grid; grid-template-columns: repeat(8, 1fr); width: 100%; height: 100%; filter: saturate(0.35) contrast(0.9); }
.wm { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; transform: rotate(-24deg); font-size: 64px; font-weight: 700; letter-spacing: 0.2em; color: rgba(255,255,255,0.55); }
.fname { position: absolute; left: 18px; bottom: 16px; font-family: 'Martian Mono', monospace; font-size: 17px; color: #fff; background: rgba(0,0,0,0.45); padding: 6px 10px; border-radius: 8px; }

/* search */
.search { width: 900px; background: #fff; border-radius: 30px; padding: 30px 34px 26px; color: #1f2937; box-shadow: 0 40px 90px rgba(0,0,0,0.55), 0 0 0 1.5px rgba(232,240,255,0.14), 0 0 120px rgba(0,229,255,0.10); position: relative; }
.sbox { display: flex; align-items: center; gap: 18px; border: 2px solid #e5e7eb; border-radius: 999px; padding: 16px 26px; font-size: 27px; color: #111827; margin-bottom: 18px; }
.mag { width: 26px; height: 26px; border: 4px solid #6b7280; border-radius: 50%; position: relative; flex: none; }
.mag:after { content: ''; position: absolute; width: 12px; height: 4px; background: #6b7280; right: -11px; bottom: -6px; transform: rotate(45deg); border-radius: 2px; }
.res { padding: 14px 10px; border-radius: 16px; display: flex; flex-direction: column; gap: 6px; }
.res .site { display: flex; align-items: center; gap: 12px; font-size: 18px; color: #4b5563; }
.fav { width: 30px; height: 30px; border-radius: 50%; background: #e5e7eb; flex: none; }
.res .t { font-size: 25px; color: #1d4ed8; font-weight: 500; letter-spacing: -0.01em; }
.res .d { height: 9px; width: 78%; background: #eef0f3; border-radius: 5px; }
.res.you { background: rgba(0,195,154,0.10); box-shadow: inset 0 0 0 2.5px #00C39A; }
.res.lost { opacity: 0.38; }
.pagesep { display: flex; align-items: center; gap: 16px; font-size: 17px; color: #9ca3af; margin: 10px 0 4px; font-family: 'Martian Mono', monospace; text-transform: uppercase; letter-spacing: 0.15em; }
.pagesep:before, .pagesep:after { content: ''; flex: 1; border-top: 2px dashed #e5e7eb; }

/* business profile */
.biz { width: 820px; background: #fff; border-radius: 30px; overflow: hidden; color: #1f2937; box-shadow: 0 40px 90px rgba(0,0,0,0.55), 0 0 0 1.5px rgba(232,240,255,0.14); position: relative; }
.map { height: 150px; background:
  linear-gradient(28deg, transparent 47%, #fde68a 47% 53%, transparent 53%), linear-gradient(-62deg, transparent 46%, #fff 46% 50%, transparent 50%),
  linear-gradient(90deg, transparent 60%, #fff 60% 62.5%, transparent 62.5%), #e8efe4; position: relative; }
.pin { position: absolute; left: 58%; top: 34px; width: 46px; height: 46px; border-radius: 50% 50% 50% 0; transform: rotate(-45deg); background: #ef4444; }
.pin:after { content: ''; position: absolute; width: 16px; height: 16px; border-radius: 50%; background: #fff; left: 15px; top: 15px; }
.bizbody { padding: 26px 34px 30px; display: flex; flex-direction: column; gap: 14px; }
.bizname { font-size: 38px; font-weight: 600; letter-spacing: -0.02em; }
.stars { font-size: 22px; color: #4b5563; } .stars b { color: #f59e0b; letter-spacing: 2px; font-weight: 400; }
.bizbtns { display: flex; gap: 14px; margin: 6px 0; }
.bizbtns span { padding: 12px 22px; border-radius: 999px; border: 2px solid #e5e7eb; font-size: 21px; font-weight: 600; color: #1d4ed8; }
.bizbtns span.miss { border: 2.5px dashed #ff5c7a; color: #ff5c7a; }
.row { display: flex; gap: 16px; font-size: 22px; padding-top: 12px; border-top: 1px solid #f1f1f1; }
.row .k { width: 110px; color: #6b7280; } .row .warn { color: #e11d48; font-weight: 600; }

/* desktop squeezed */
.tiny { padding: 48px 8px 8px; }
.tiny .tnav { display: flex; justify-content: space-between; font-size: 6px; color: #374151; padding: 0 4px 6px; border-bottom: 1px solid #eee; }
.tiny .tcols { display: grid; grid-template-columns: 2fr 1fr; gap: 6px; padding: 6px 4px; }
.tiny .tcols div { display: flex; flex-direction: column; gap: 3px; }
.tiny i { display: block; height: 3px; background: #d1d5db; border-radius: 2px; }
.tiny .timg { height: 46px; background: linear-gradient(135deg, #1e3a8a, #3b82f6); border-radius: 3px; margin: 6px 4px; }
.tiny .tbtn { width: 34px; height: 8px; background: #2563eb; border-radius: 2px; margin: 4px; }
.mob h3 { font-size: 26px; line-height: 1.15; padding: 8px 18px; letter-spacing: -0.02em; }
.mob p { font-size: 15px; line-height: 1.45; color: #4b5563; padding: 0 18px 12px; }
.mob .big { margin: 6px 18px; text-align: center; padding: 15px 0; border-radius: 14px; background: #2563eb; color: #fff; font-weight: 600; font-size: 16px; }
.mob .big.alt { background: #fff; color: #111827; border: 1.5px solid #e5e7eb; }
.mob .bimg { margin: 0 12px 10px; height: 120px; border-radius: 14px; background: linear-gradient(135deg, #1e3a8a, #3b82f6); }

/* browser tabs */
.browser { width: 900px; border-radius: 22px; overflow: hidden; box-shadow: 0 30px 70px rgba(0,0,0,0.5), 0 0 0 1.5px rgba(232,240,255,0.14); }
.bbar { background: #dfe3ea; padding: 16px 18px 0; display: flex; align-items: flex-end; gap: 14px; }
.dots { display: flex; gap: 9px; padding-bottom: 18px; } .dots i { width: 14px; height: 14px; border-radius: 50%; background: #f87171; } .dots i:nth-child(2) { background: #fbbf24; } .dots i:nth-child(3) { background: #34d399; }
.tab { background: #fff; border-radius: 14px 14px 0 0; padding: 16px 22px; display: flex; align-items: center; gap: 14px; font-size: 25px; color: #111827; max-width: 760px; white-space: nowrap; overflow: hidden; }
.tab .fv { width: 24px; height: 24px; border-radius: 6px; background: linear-gradient(135deg, #2563eb, #00E5FF); flex: none; }
.urlbar { background: #fff; padding: 12px 22px 18px; } .urlbar div { background: #f3f4f6; border-radius: 999px; padding: 10px 20px; font-size: 19px; color: #6b7280; }

/* checklist */
.check { width: 860px; background: rgba(8,20,48,0.75); border: 1.5px solid rgba(0,229,255,0.2); border-radius: 30px; padding: 18px 36px; box-shadow: 0 30px 80px rgba(0,0,0,0.45); }
.crow { display: flex; align-items: center; gap: 24px; padding: 22px 0; font-size: 31px; color: #E8F0FF; border-bottom: 1px solid rgba(232,240,255,0.1); }
.crow:last-child { border-bottom: 0; }
.cic { width: 46px; height: 46px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 26px; font-weight: 700; flex: none; }
.cic.ok { background: rgba(0,195,154,0.18); color: #3BE0B4; } .cic.ko { background: rgba(255,92,122,0.18); color: #FF7A93; }
.crow.ko { color: #FFB3C1; }

/* impiantisti */
.hero.imp { background: linear-gradient(135deg, #0c4a6e, #0369a1 55%, #0ea5e9); }
.hero.imp svg { position: absolute; right: 6px; top: 8px; width: 104px; height: 76px; }
.hero.imp span { max-width: 62%; font-size: 17px; line-height: 1.15; }
.tiles { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; padding: 4px 12px; }
.tile { border-radius: 12px; overflow: hidden; background: #f3f4f6; }
.tile .art { height: 96px; display: flex; align-items: center; justify-content: center; }
.tile .cap { font-size: 11.5px; padding: 7px 8px 8px; color: #111827; font-weight: 600; line-height: 1.2; }
.tile .cap small { display: block; font-weight: 400; color: #6b7280; font-size: 10.5px; margin-top: 2px; }
.form { padding: 4px 16px; display: flex; flex-direction: column; gap: 9px; }
.form .lbl { font-size: 12.5px; color: #374151; font-weight: 600; }
.form .inp { height: 34px; border: 1.5px solid #e5e7eb; border-radius: 10px; background: #fff; }
.form .inp.s { height: 22px; border-radius: 6px; }
.form .opts { display: flex; flex-wrap: wrap; gap: 6px; }
.form .opts span { font-size: 12px; padding: 7px 10px; border-radius: 999px; border: 1.5px solid #e5e7eb; color: #374151; }
.form .opts span.on { border-color: #0369a1; background: #e0f2fe; color: #0369a1; font-weight: 600; }
.form .send { margin-top: 4px; text-align: center; padding: 13px 0; border-radius: 12px; background: #0369a1; color: #fff; font-weight: 600; font-size: 14px; }
.zones { width: 860px; background: #fff; border-radius: 30px; overflow: hidden; color: #1f2937; box-shadow: 0 40px 90px rgba(0,0,0,0.55), 0 0 0 1.5px rgba(232,240,255,0.14); position: relative; }
.zones .zt { padding: 24px 32px 8px; font-size: 32px; font-weight: 600; letter-spacing: -0.02em; }
.zones .zs { padding: 0 32px 24px; display: flex; flex-wrap: wrap; gap: 10px; }
.zones .zs span { font-size: 20px; padding: 9px 16px; border-radius: 999px; background: #e0f2fe; color: #0369a1; font-weight: 600; }
.rev { width: 840px; background: #fff; border-radius: 30px; padding: 30px 36px; color: #1f2937; box-shadow: 0 40px 90px rgba(0,0,0,0.55), 0 0 0 1.5px rgba(232,240,255,0.14); position: relative; display: flex; flex-direction: column; gap: 18px; }
.rev .big { display: flex; align-items: baseline; gap: 18px; } .rev .big b { font-size: 64px; font-weight: 600; letter-spacing: -0.03em; } .rev .big span { font-size: 34px; color: #f59e0b; letter-spacing: 3px; } .rev .big small { font-size: 21px; color: #6b7280; }
.rrow { display: flex; gap: 16px; align-items: center; padding-top: 14px; border-top: 1px solid #f1f1f1; }
.av { width: 46px; height: 46px; border-radius: 50%; background: linear-gradient(135deg, #cbd5e1, #94a3b8); flex: none; }
.rrow .rl { flex: 1; display: flex; flex-direction: column; gap: 8px; } .rrow .rl i { display: block; height: 10px; border-radius: 5px; background: #eef0f3; } .rrow .st { color: #f59e0b; font-size: 20px; letter-spacing: 2px; }
.badges { display: flex; gap: 12px; flex-wrap: wrap; padding-top: 6px; }
.badges span { font-size: 20px; font-weight: 600; padding: 10px 16px; border-radius: 12px; background: #ecfdf5; color: #047857; border: 1.5px solid #a7f3d0; }
"""


def phone(inner, w=300, h=600, style=""):
    return f'<div class="phone" style="width:{w}px;height:{h}px;{style}"><div class="screen"><div class="island"></div>{inner}</div></div>'


def chip(text, kind="bad", style="", floating=False):
    sym = {"bad": "✕", "good": "✓", "info": "●"}[kind]
    cls = f"chip {kind}" + (" float" if floating else "")
    return f'<div class="{cls}" style="{style}"><span>{sym}</span>{text}</div>'


def lines(widths):
    return '<div class="lines">' + "".join(f'<i style="width:{w}%"></i>' for w in widths) + "</div>"


def site_header(name="Il tuo ristorante"):
    return f'<div class="sb"></div><div class="nav"><span>{name}</span><span class="burger"></span></div>'


def bad_site(spinner=True):
    inner = site_header() + '<div class="hero"><span>Benvenuti!</span></div>' + lines([92, 85, 96, 70, 88, 60]) + \
        '<div class="pdfbtn"><span class="pdficon">PDF</span>Scarica il menù<br>(12 MB)</div>' + lines([90, 75, 84])
    if spinner:
        inner += '<div class="overlay"><div class="spinner"></div>Caricamento…</div>'
    return inner


def good_site():
    return site_header() + '<div class="hero"><span>Cucina di casa</span></div>' + \
        '<div class="infocard"><div class="open">Aperto ora · fino alle 23:00</div><div>Via Roma 12 · 0331 000000</div>' + \
        '<div class="btnrow"><span>Prenota</span><span class="alt">Menù</span></div></div>' + lines([90, 80, 86, 70])


def pdf_viewer():
    page = '<b></b>' + "".join(f'<i style="width:{w}%"></i>' for w in [95, 80, 88, 70, 92, 60]) + '<b></b>' + \
        "".join(f'<i style="width:{w}%"></i>' for w in [90, 85, 75, 95, 66, 82, 74]) + '<b></b>' + \
        "".join(f'<i style="width:{w}%"></i>' for w in [88, 93, 71, 80, 90, 64, 86, 77])
    return f'<div class="pdfgray"><div class="pdfbar"><span>menu_def_2019.pdf</span><span>1/6</span></div><div class="pdfpage">{page}</div></div>'


def menu_page():
    items = [("Bruschette miste", "Pomodoro, basilico, olio", "7 €"), ("Tagliatelle al ragù", "Pasta fatta in casa", "12 €"),
             ("Risotto ai funghi", "Porcini e parmigiano", "14 €"), ("Tagliata di manzo", "Rucola e grana", "18 €"),
             ("Tiramisù", "Ricetta della casa", "6 €")]
    rows = "".join(f'<div class="item"><div><b>{a}</b><small>{b}</small></div><b>{c}</b></div>' for a, b, c in items)
    return site_header() + '<div class="mtitle">Menù</div><div class="tabs"><span class="on">Primi</span><span>Secondi</span><span>Dolci</span></div>' + rows


def mosaic():
    import random
    random.seed(7)
    cells = ""
    for _ in range(64):
        r = random.randint(120, 200)
        g = r - random.randint(10, 40)
        b = g - random.randint(10, 40)
        cells += f'<i style="background:rgb({r},{g},{b})"></i>'
    return f'<div class="mosaic">{cells}</div>'


def dish_svg():
    return """<svg viewBox="0 0 400 400" width="400" height="400" xmlns="http://www.w3.org/2000/svg">
<defs><radialGradient id="bgw" cx="50%" cy="40%" r="75%"><stop offset="0" stop-color="#f6d7a7"/><stop offset="1" stop-color="#b45309"/></radialGradient>
<radialGradient id="plate" cx="45%" cy="40%" r="60%"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e5e7eb"/></radialGradient></defs>
<rect width="400" height="400" fill="url(#bgw)"/>
<rect x="0" y="300" width="400" height="100" fill="#7c2d12" opacity="0.25"/>
<ellipse cx="200" cy="215" rx="160" ry="150" fill="#000" opacity="0.18"/>
<circle cx="200" cy="200" r="150" fill="url(#plate)"/>
<circle cx="200" cy="200" r="112" fill="none" stroke="#d1d5db" stroke-width="3"/>
<g fill="none" stroke="#f2c14e" stroke-width="10" stroke-linecap="round">
<path d="M140 200 C150 150, 250 150, 255 200 S170 250, 160 205 S220 165, 230 200"/>
<path d="M150 225 C175 260, 250 250, 262 215"/><path d="M145 175 C170 140, 240 135, 258 172"/>
<path d="M170 215 C185 235, 225 232, 235 212"/></g>
<g fill="#dc2626"><circle cx="175" cy="182" r="13"/><circle cx="232" cy="225" r="12"/><circle cx="212" cy="168" r="10"/><circle cx="160" cy="228" r="9"/></g>
<g fill="#16a34a"><ellipse cx="205" cy="200" rx="18" ry="9" transform="rotate(-30 205 200)"/><ellipse cx="222" cy="192" rx="15" ry="8" transform="rotate(40 222 192)"/></g>
<g fill="#fff" opacity="0.9"><circle cx="190" cy="210" r="3"/><circle cx="240" cy="190" r="3"/><circle cx="168" cy="200" r="3"/><circle cx="215" cy="240" r="3"/></g>
</svg>"""


def result(site, title, cls="", desc_w=78):
    return f'<div class="res {cls}"><div class="site"><span class="fav"></span>{site}</div><div class="t">{title}</div><div class="d" style="width:{desc_w}%"></div></div>'


# ---------- visual builders by name ----------

def v_cover_ristorante():
    p = phone(bad_site(), 300, 580)
    return (f'<div style="position:relative">{p}'
            + chip("Menù in PDF", "bad", "left:-250px; top:150px", True)
            + chip("Orari introvabili", "bad", "right:-270px; top:300px", True)
            + chip("Lento da telefono", "bad", "left:-260px; top:450px", True)
            + '</div>')


def v_pdf():
    return ('<div class="pair">'
            f'<div class="col">{chip("Così no", "bad")}{phone(pdf_viewer(), 290, 560)}</div>'
            f'<div class="col">{chip("Così sì", "good")}{phone(menu_page(), 290, 560)}</div></div>')


def v_orari():
    bad = site_header() + '<div class="hero" style="height:230px"><span>La nostra storia</span></div>' + lines([95, 88, 92, 80, 90, 70, 85, 92, 60, 88, 76])
    return ('<div class="pair">'
            f'<div class="col">{chip("Orari? Indirizzo?", "bad")}{phone(bad, 290, 560)}</div>'
            f'<div class="col">{chip("Tutto in alto", "good")}{phone(good_site(), 290, 560)}</div></div>')


def v_prenota():
    inner = good_site() + lines([80, 90, 70]) + \
        '<div class="actionbar"><span>Chiama</span><span class="wa">WhatsApp</span><span class="go">Prenota</span></div>'
    return (f'<div style="position:relative">{phone(inner, 290, 540)}'
            '<div class="ripple" style="right:-24px; bottom:-26px; width:120px; height:120px"></div>'
            + chip("Un tocco e hai il tavolo", "good", "left:-360px; top:140px", True) + '</div>')


def v_foto():
    bad = f'<div class="photo">{mosaic()}<div class="wm">STOCK</div><div class="fname">foto_2014.jpg</div></div>'
    good = f'<div class="photo">{dish_svg()}</div>'
    return ('<div class="pair" style="align-items:center">'
            f'<div class="col">{chip("Vecchie o prese dal web", "bad")}{bad}</div>'
            f'<div class="col">{chip("I tuoi piatti veri", "good")}{good}</div></div>')


def v_lento():
    inner = site_header() + '<div class="hero" style="opacity:.25"></div>' + lines([90, 80, 85]) + \
        '<div class="overlay" style="background:rgba(255,255,255,.9)"><div class="spinner"></div>Caricamento…' \
        '<div style="width:170px;height:8px;border-radius:5px;background:#e5e7eb;overflow:hidden"><div style="width:32%;height:100%;background:#9ca3af"></div></div></div>'
    return (f'<div style="position:relative">{phone(inner, 300, 580)}'
            + chip("8,2 secondi…", "bad", "right:-250px; top:170px", True)
            + chip("Torna a Google", "info", "left:-290px; top:380px", True).replace("●", "←") + '</div>')


def v_cta_ristorante():
    return f'<div style="position:relative">{phone(good_site() + lines([85, 70, 90]), 320, 620)}</div>'


def v_cover_google():
    res = (result("concorrente-a.it", "Elettricista a Legnano | Concorrente A")
           + result("concorrente-b.it", "Impianti elettrici Legnano | Concorrente B", desc_w=70)
           + result("concorrente-c.it", "Pronto intervento elettricista | Concorrente C", desc_w=82)
           + '<div class="pagesep">Pagina 2</div>'
           + result("latuaazienda.it", "La tua azienda", "lost", 60))
    return (f'<div style="position:relative"><div class="search"><div class="sbox"><span class="mag"></span>elettricista legnano</div>{res}</div>'
            + chip("Qui non ti vede nessuno", "bad", "right:-30px; bottom:40px", True) + '</div>')


def v_nome_citta():
    res = (result("latuaazienda.it", "La tua azienda | Impianti elettrici a Legnano", "you")
           + result("elenco-aziende.it", "La tua azienda - Legnano: indirizzo e telefono", desc_w=66)
           + result("mappe", "La tua azienda · Elettricista · Legnano", desc_w=58))
    return (f'<div style="position:relative"><div class="search"><div class="sbox"><span class="mag"></span>la tua azienda legnano</div>{res}</div>'
            + chip("Devi essere qui", "good", "right:-20px; top:96px", True) + '</div>')


def v_scheda():
    body = ('<div class="bizbody"><div class="bizname">La tua azienda</div>'
            '<div class="stars">4,8 <b>★★★★★</b> · 32 recensioni · Elettricista</div>'
            '<div class="bizbtns"><span>Chiama</span><span>Indicazioni</span><span class="miss">Sito web</span></div>'
            '<div class="row"><span class="k">Orari</span><span class="warn">Chiuso · orari non aggiornati</span></div>'
            '<div class="row"><span class="k">Foto</span><span>2 foto, ultima del 2019</span></div></div>')
    return (f'<div style="position:relative"><div class="biz"><div class="map"><div class="pin"></div></div>{body}</div>'
            + chip("Manca il sito", "bad", "right:-20px; top:250px", True)
            + chip("Orari sbagliati", "bad", "left:-24px; top:96px", True) + '</div>')


def v_telefono():
    tiny = ('<div class="tiny"><div class="tnav"><span>LA TUA AZIENDA</span><span>Home · Servizi · Chi siamo · Lavori · Contatti</span></div>'
            '<div class="timg"></div><div class="tcols"><div>' + "<i></i>" * 9 + '</div><div>' + "<i></i>" * 6 + '</div></div>'
            '<div class="tbtn"></div><div class="tcols"><div>' + "<i></i>" * 7 + '</div><div>' + "<i></i>" * 5 + '</div></div></div>')
    mob = (site_header("La tua azienda") + '<div class="mob"><h3>Impianti elettrici a Legnano</h3>'
           '<p>Installazione, manutenzione e pronto intervento.</p><div class="bimg"></div>'
           '<div class="big">Chiama ora</div><div class="big alt">Richiedi un preventivo</div></div>')
    return ('<div class="pair">'
            f'<div class="col">{chip("Va ingrandito", "bad")}{phone(tiny, 290, 560)}</div>'
            f'<div class="col">{chip("Si legge subito", "good")}{phone(mob, 290, 560)}</div></div>')


def v_titolo():
    def win(title, url, kind, label):
        return (f'<div style="position:relative"><div class="browser"><div class="bbar"><div class="dots"><i></i><i></i><i></i></div>'
                f'<div class="tab"><span class="fv"></span>{title}</div></div><div class="urlbar"><div>{url}</div></div></div>'
                + chip(label, kind, "right:-14px; top:-26px", True) + '</div>')
    return ('<div style="display:flex; flex-direction:column; gap:70px">'
            + win("Home", "latuaazienda.it", "bad", "Non dice niente")
            + win("Impianti elettrici a Legnano | La tua azienda", "latuaazienda.it", "good", "Cosa fai e dove")
            + '</div>')


def v_checklist():
    rows = [("ok", "Primo su Google con nome e città"), ("ok", "Scheda Google aggiornata"),
            ("ko", "Sito leggibile da telefono"), ("ok", "Titolo della pagina chiaro")]
    html_rows = "".join(f'<div class="crow {k}"><span class="cic {k}">{"✓" if k == "ok" else "✕"}</span>{t}</div>' for k, t in rows)
    return f'<div class="check">{html_rows}</div>'


# ---------- impiantisti ----------

def panels_svg(w=150, h=110):
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 150 110"><circle cx="122" cy="22" r="13" fill="#fde047"/>
<polygon points="10,100 75,40 140,100" fill="#7c2d12" opacity=".85"/>
<g transform="translate(40,58) skewX(-20)" fill="#1e3a8a" stroke="#93c5fd" stroke-width="1.5">
<rect x="0" y="0" width="22" height="14"/><rect x="24" y="0" width="22" height="14"/><rect x="48" y="0" width="22" height="14"/>
<rect x="0" y="16" width="22" height="14"/><rect x="24" y="16" width="22" height="14"/><rect x="48" y="16" width="22" height="14"/></g></svg>"""


def art(kind):
    if kind == "solar":
        return f'<div class="art" style="background:linear-gradient(#bae6fd,#e0f2fe)">{panels_svg(120, 88)}</div>'
    if kind == "quadro":
        rows = "".join(f'<rect x="22" y="{18 + i * 20}" width="56" height="12" rx="2" fill="#e5e7eb"/>' +
                       "".join(f'<rect x="{25 + j * 9}" y="{19 + i * 20}" width="6" height="10" fill="{c}"/>' for j, c in enumerate(["#111", "#111", "#ef4444", "#111", "#111", "#111"]))
                       for i in range(3))
        return f'<div class="art" style="background:#e2e8f0"><svg width="100" height="88" viewBox="0 0 100 88"><rect x="12" y="6" width="76" height="78" rx="6" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>{rows}</svg></div>'
    if kind == "pompa":
        return ('<div class="art" style="background:#dcfce7"><svg width="110" height="80" viewBox="0 0 110 80"><rect x="8" y="10" width="94" height="60" rx="6" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>'
                '<circle cx="40" cy="40" r="22" fill="none" stroke="#64748b" stroke-width="3"/><path d="M40 18v44M18 40h44M25 25l30 30M55 25L25 55" stroke="#94a3b8" stroke-width="2"/>'
                '<rect x="72" y="22" width="20" height="36" rx="3" fill="#e2e8f0"/></svg></div>')
    if kind == "wallbox":
        return ('<div class="art" style="background:#fef3c7"><svg width="90" height="84" viewBox="0 0 90 84"><rect x="22" y="6" width="44" height="58" rx="10" fill="#1f2937"/>'
                '<rect x="32" y="16" width="24" height="12" rx="3" fill="#22d3ee"/><path d="M44 64 C44 74, 70 70, 70 80" fill="none" stroke="#1f2937" stroke-width="5"/></svg></div>')
    return '<div class="art"></div>'


def imp_header():
    return site_header("La tua azienda impianti")


def imp_hero(text, h=150):
    return f'<div class="hero imp" style="height:{h}px">{panels_svg()}<span>{text}</span></div>'


def bad_imp_site():
    return (imp_header() + '<div class="hero" style="height:150px;background:linear-gradient(135deg,#9ca3af,#6b7280)"><span>Benvenuti nel nostro sito</span></div>'
            + lines([94, 86, 92, 78, 90, 66, 88, 74, 92, 60]) + '<div style="padding:4px 18px;font-size:12px;color:#6b7280">Tel. 0331 000000</div>' + lines([80, 70]))


def good_imp_site():
    return (imp_header() + imp_hero("Fotovoltaico e impianti elettrici")
            + '<div class="infocard"><div class="open">Rispondiamo entro 24 ore</div><div>Legnano, Busto Arsizio e dintorni</div>'
            + '<div class="btnrow"><span style="background:#0369a1">Preventivo</span><span class="alt">Lavori</span></div></div>' + lines([90, 80, 86]))


def v_cover_impiantisti():
    return (f'<div style="position:relative">{phone(bad_imp_site(), 300, 580)}'
            + chip("Nessuna foto dei lavori", "bad", "left:-330px; top:130px", True)
            + chip("Modulo con 15 campi", "bad", "right:-300px; top:300px", True)
            + chip("Solo un numero fisso", "bad", "left:-300px; top:450px", True) + '</div>')


def v_lavori():
    tiles = [("solar", "Fotovoltaico 6 kW", "Villetta · Legnano"), ("quadro", "Quadro elettrico", "Capannone · Busto A."),
             ("pompa", "Pompa di calore", "Condominio · Castellanza"), ("wallbox", "Wallbox 7 kW", "Box auto · Magenta")]
    grid = "".join(f'<div class="tile">{art(k)}<div class="cap">{a}<small>{b}</small></div></div>' for k, a, b in tiles)
    inner = imp_header() + '<div class="mtitle">Lavori realizzati</div><div class="tiles">' + grid + '</div>'
    return (f'<div style="position:relative">{phone(inner, 310, 580)}'
            + chip("La prova che sai farlo", "good", "left:-350px; top:160px", True) + '</div>')


def v_form():
    long_form = imp_header() + '<div class="mtitle" style="font-size:17px">Richiesta informazioni</div><div class="form">' + \
        "".join('<div class="inp s"></div>' for _ in range(13)) + '</div>'
    short_form = (imp_header() + '<div class="mtitle" style="font-size:19px">Preventivo gratuito</div><div class="form">'
                  '<div class="lbl">Che lavoro ti serve?</div><div class="opts"><span class="on">Fotovoltaico</span><span>Elettrico</span><span>Clima</span><span>Wallbox</span></div>'
                  '<div class="lbl">Comune</div><div class="inp"></div><div class="lbl">Telefono</div><div class="inp"></div>'
                  '<div class="send">Richiedi preventivo</div></div>')
    return ('<div class="pair">'
            f'<div class="col">{chip("15 campi: si arrende", "bad")}{phone(long_form, 290, 560)}</div>'
            f'<div class="col">{chip("3 domande e via", "good")}{phone(short_form, 290, 560)}</div></div>')


def v_zone():
    pins = [(180, 120, "Legnano"), (420, 70, "Busto Arsizio"), (560, 150, "Castellanza"), (300, 215, "Vanzaghello"), (650, 250, "Parabiago"), (110, 255, "Magenta")]
    svg_pins = "".join(f'<g><circle cx="{x}" cy="{y}" r="11" fill="#0369a1"/><circle cx="{x}" cy="{y}" r="4" fill="#fff"/>'
                       f'<text x="{x + 18}" y="{y + 7}" font-size="21" font-family="Instrument Sans" font-weight="600" fill="#0f172a">{n}</text></g>' for x, y, n in pins)
    svg = (f'<svg width="860" height="300" viewBox="0 0 860 300"><rect width="860" height="300" fill="#eef4ec"/>'
           '<path d="M0 200 C200 160, 400 260, 860 180" stroke="#fde68a" stroke-width="14" fill="none"/>'
           '<path d="M300 0 C320 120, 260 200, 330 300" stroke="#fff" stroke-width="10" fill="none"/>'
           '<ellipse cx="400" cy="165" rx="360" ry="130" fill="rgba(3,105,161,0.10)" stroke="#0369a1" stroke-width="3" stroke-dasharray="10 8"/>'
           f'{svg_pins}</svg>')
    return (f'<div style="position:relative"><div class="zones">{svg}<div class="zt">Dove lavoriamo</div>'
            '<div class="zs"><span>Legnano</span><span>Busto Arsizio</span><span>Castellanza</span><span>Vanzaghello</span><span>Parabiago</span><span>Magenta</span></div></div>'
            + chip("Così Google sa dove trovarti", "good", "right:-20px; top:-26px", True) + '</div>')


def v_recensioni():
    rows = "".join('<div class="rrow"><span class="av"></span><div class="rl"><span class="st">★★★★★</span><i style="width:%d%%"></i><i style="width:%d%%"></i></div></div>' % (a, b)
                   for a, b in [(92, 70), (85, 60), (95, 76)])
    return (f'<div style="position:relative"><div class="rev"><div class="big"><b>4,9</b><span>★★★★★</span><small>47 recensioni Google</small></div>{rows}'
            '<div class="badges"><span>Abilitati DM 37/08</span><span>Certificazione F-Gas</span><span>Assicurazione RC</span></div></div>'
            + chip("Fiducia prima della chiamata", "good", "right:-20px; top:-26px", True) + '</div>')


def v_contatto_imp():
    inner = good_imp_site() + lines([80, 70]) + \
        '<div class="actionbar"><span>Chiama</span><span class="wa">WhatsApp</span><span class="go" style="background:#0369a1">Preventivo</span></div>'
    return (f'<div style="position:relative">{phone(inner, 290, 540)}'
            '<div class="ripple" style="right:-24px; bottom:-26px; width:120px; height:120px"></div>'
            + chip("Un tocco dal cantiere", "good", "right:-330px; top:170px", True) + '</div>')


def v_cta_impiantisti():
    inner = good_imp_site() + '<div class="tiles">' + "".join(f'<div class="tile">{art(k)}</div>' for k in ["solar", "pompa"]) + '</div>'
    return f'<div style="position:relative">{phone(inner, 320, 620)}</div>'


# ---------- desktop window, shared ----------

VCSS += """
.win { width: 920px; border-radius: 22px; overflow: hidden; background: #fff; color: #111827; position: relative; font-family: 'Instrument Sans', sans-serif;
  box-shadow: 0 40px 90px rgba(0,0,0,0.55), 0 0 0 1.5px rgba(232,240,255,0.14), 0 0 120px rgba(0,229,255,0.10); }
.wbar { background: #e6e9ef; padding: 14px 20px; display: flex; align-items: center; gap: 20px; }
.wbar .dots { padding: 0; }
.wurl { flex: 1; background: #fff; border-radius: 999px; padding: 10px 22px; font-size: 19px; color: #4b5563; display: flex; align-items: center; gap: 10px; white-space: nowrap; overflow: hidden; }
.wurl svg { flex: none; }
.wurl .ns { color: #dc2626; font-weight: 600; display: flex; align-items: center; gap: 8px; padding-right: 12px; border-right: 1.5px solid #e5e7eb; }
.wnav { display: flex; justify-content: space-between; align-items: center; padding: 18px 30px; border-bottom: 1px solid #eef0f3; font-size: 17px; color: #4b5563; }
.wnav b { font-size: 21px; font-weight: 600; letter-spacing: -0.01em; color: #0f172a; display: flex; align-items: center; gap: 10px; }
.wnav b i { width: 26px; height: 26px; border-radius: 7px; background: linear-gradient(135deg, #0f3d6e, #3b82c4); display: block; }
.wnav .links { display: flex; gap: 22px; align-items: center; }
.wnav .lang { display: flex; gap: 4px; padding: 4px; border-radius: 999px; background: #f1f5f9; font-size: 15px; font-weight: 600; }
.wnav .lang span { padding: 5px 10px; border-radius: 999px; color: #64748b; }
.wnav .lang span.on { background: #0f3d6e; color: #fff; }
.wbody { padding: 22px 30px 28px; }
.wk { font-size: 13px; letter-spacing: .16em; text-transform: uppercase; color: #0f6cbd; font-family: 'Martian Mono', monospace; }
.wh { font-size: 32px; font-weight: 600; letter-spacing: -0.02em; margin: 6px 0 14px; color: #0f172a; }

/* fornitori da valutare */
.sheet { width: 900px; background: #fff; border-radius: 26px; overflow: hidden; color: #111827; position: relative;
  box-shadow: 0 40px 90px rgba(0,0,0,0.55), 0 0 0 1.5px rgba(232,240,255,0.14), 0 0 120px rgba(0,229,255,0.10); }
.shead { display: flex; justify-content: space-between; align-items: center; padding: 26px 32px; background: #f8fafc; border-bottom: 1px solid #e5e7eb; }
.shead small { display: block; font-size: 14px; color: #64748b; font-family: 'Martian Mono', monospace; text-transform: uppercase; letter-spacing: .1em; margin-bottom: 8px; }
.shead b { font-size: 29px; font-weight: 600; letter-spacing: -0.02em; }
.stag { font-size: 17px; font-weight: 600; padding: 9px 15px; border-radius: 999px; background: #e0ecff; color: #1d4ed8; white-space: nowrap; }
.srow { display: grid; grid-template-columns: 250px 1fr 210px; gap: 18px; align-items: center; padding: 22px 32px; border-bottom: 1px solid #f1f5f9; font-size: 21px; }
.srow:last-child { border-bottom: 0; }
.srow.h { font-size: 13px; padding: 14px 32px; color: #94a3b8; font-family: 'Martian Mono', monospace; text-transform: uppercase; letter-spacing: .12em; }
.srow .nm { display: flex; align-items: center; gap: 14px; font-weight: 600; }
.srow .nm i { width: 40px; height: 40px; border-radius: 10px; background: linear-gradient(135deg, #cbd5e1, #94a3b8); flex: none; }
.srow .why { color: #64748b; font-size: 19px; }
.srow .st { justify-self: start; font-size: 17px; font-weight: 600; padding: 8px 14px; border-radius: 10px; white-space: nowrap; }
.srow .st.ok { background: #ecfdf5; color: #047857; }
.srow .st.ko { background: #fff1f2; color: #e11d48; }
.srow.you { background: #fff5f7; box-shadow: inset 4px 0 0 #f43f5e; }
.srow.you .why { color: #e11d48; }

/* parco macchine */
.mrow { display: grid; grid-template-columns: 64px 1fr 240px 48px; gap: 18px; align-items: center; padding: 11px 0; border-top: 1px solid #eef0f3; font-size: 20px; }
.mrow.h { font-size: 12px; color: #94a3b8; text-transform: uppercase; letter-spacing: .12em; font-family: 'Martian Mono', monospace; padding: 4px 0 8px; border-top: 0; }
.mrow .ic { width: 64px; height: 52px; border-radius: 10px; background: #eef4fb; display: flex; align-items: center; justify-content: center; }
.mrow b { font-weight: 600; color: #0f172a; display: block; } .mrow small { display: block; font-size: 15px; color: #64748b; margin-top: 2px; }
.mrow .cp { color: #334155; font-family: 'Martian Mono', monospace; font-size: 15px; line-height: 1.5; white-space: nowrap; }
.mrow .q { font-weight: 600; color: #0f3d6e; text-align: right; }

/* certificazioni e settori */
.certs { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 22px; }
.cert { border: 1.5px solid #e5e7eb; border-radius: 16px; padding: 16px 18px; display: flex; gap: 16px; align-items: center; }
.cert svg { flex: none; }
.cert b { font-size: 22px; display: block; letter-spacing: -0.01em; } .cert small { font-size: 15px; color: #64748b; display: block; margin: 2px 0 8px; }
.cert .dl { font-size: 15px; font-weight: 600; color: #0f6cbd; }
.sects { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }
.sect { border-radius: 14px; background: #f1f5f9; padding: 14px 16px; display: flex; align-items: center; gap: 12px; font-size: 18px; font-weight: 600; color: #0f172a; }
.sect svg { flex: none; }

/* galleria officina */
.gal { width: 400px; height: 400px; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 1fr; gap: 8px; padding: 8px; background: #fff; border-radius: 28px;
  box-shadow: 0 30px 70px rgba(0,0,0,0.5), 0 0 0 1.5px rgba(232,240,255,0.12); }
.gal .g { position: relative; border-radius: 20px; overflow: hidden; }
.gal .g svg { display: block; width: 100%; height: 100%; }
.gal .g span { position: absolute; left: 9px; bottom: 9px; font-size: 14px; font-weight: 600; color: #fff; background: rgba(0,0,0,0.55); padding: 4px 9px; border-radius: 8px; }

/* richiesta d'offerta */
.rdo { display: grid; grid-template-columns: 1fr 1fr; gap: 14px 20px; }
.fld .l { font-size: 15px; font-weight: 600; color: #334155; margin-bottom: 6px; }
.fld .i { border: 1.5px solid #e2e8f0; border-radius: 10px; padding: 10px 14px; font-size: 18px; color: #0f172a; }
.fld.full { grid-column: 1 / -1; }
.mats { display: flex; gap: 8px; flex-wrap: wrap; }
.mats span { font-size: 16px; padding: 8px 12px; border-radius: 999px; border: 1.5px solid #e2e8f0; color: #334155; }
.mats span.on { border-color: #0f3d6e; background: #e8f0fa; color: #0f3d6e; font-weight: 600; }
.drop { border: 2px dashed #93c5fd; background: #f5f9ff; border-radius: 14px; padding: 10px; display: flex; flex-direction: column; gap: 8px; }
.drop .hint { font-size: 15px; color: #64748b; text-align: center; }
.file { display: flex; align-items: center; gap: 14px; background: #fff; border-radius: 10px; padding: 10px 14px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); font-size: 18px; }
.file .ft { width: 40px; height: 48px; border-radius: 6px; color: #fff; font-size: 11px; font-weight: 700; display: flex; align-items: flex-end; justify-content: center; padding-bottom: 6px; flex: none; }
.file .ft.step { background: #7c3aed; } .file .ft.pdf { background: #dc2626; }
.file small { color: #64748b; font-size: 15px; margin-left: 6px; } .file .okk { margin-left: auto; color: #059669; font-weight: 700; }
.wsend { margin-top: 14px; background: #0f3d6e; color: #fff; text-align: center; padding: 15px; border-radius: 12px; font-weight: 600; font-size: 19px; }

/* sito in inglese */
.ehero { background: radial-gradient(circle at 85% 30%, rgba(59,130,196,.55), transparent 55%), linear-gradient(135deg, #0b2440, #0f3d6e); color: #fff; padding: 38px 34px; position: relative; overflow: hidden; }
.ehero .wk { color: #7cc4ff; }
.ehero h4 { font-size: 40px; line-height: 1.1; font-weight: 600; letter-spacing: -0.025em; max-width: 560px; margin-top: 10px; }
.ehero p { font-size: 19px; color: rgba(255,255,255,.8); margin: 14px 0 22px; }
.ehero .eb { display: inline-block; background: #f59e0b; color: #111827; font-weight: 600; font-size: 19px; padding: 12px 20px; border-radius: 10px; }
.ehero svg { position: absolute; right: 26px; bottom: 26px; }
.ecards { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; padding: 22px 30px 28px; }
.ecard { border-radius: 14px; border: 1.5px solid #e5e7eb; padding: 14px 16px; font-size: 19px; font-weight: 600; }
.ecard small { display: block; font-weight: 400; font-size: 15px; color: #64748b; margin-top: 4px; }
"""


def win(url, inner, w=920, style="", url_html=None):
    u = url_html if url_html is not None else f'{LOCK}{url}'
    return (f'<div class="win" style="width:{w}px;{style}"><div class="wbar"><div class="dots"><i></i><i></i><i></i></div>'
            f'<div class="wurl">{u}</div></div>{inner}</div>')


LOCK = ('<svg width="16" height="18" viewBox="0 0 16 18"><rect x="1" y="8" width="14" height="10" rx="2" fill="#6b7280"/>'
        '<path d="M4 8V5.5a4 4 0 0 1 8 0V8" fill="none" stroke="#6b7280" stroke-width="2"/></svg>')
WARN = ('<svg width="20" height="18" viewBox="0 0 20 18"><path d="M10 1L19 17H1z" fill="#dc2626"/>'
        '<rect x="9" y="6" width="2" height="6" fill="#fff"/><rect x="9" y="13.5" width="2" height="2" fill="#fff"/></svg>')


def off_nav(links=("Lavorazioni", "Macchine", "Qualità", "Contatti"), lang="IT"):
    ls = "".join(f"<span>{l}</span>" for l in links)
    lg = "".join(f'<span class="{"on" if x == lang else ""}">{x}</span>' for x in ("IT", "EN", "DE"))
    return f'<div class="wnav"><b><i></i>La tua officina</b><div class="links">{ls}<div class="lang">{lg}</div></div></div>'


# ---------- meccanica di precisione ----------

def mach_icon(kind):
    paths = {
        "fresa": '<rect x="4" y="30" width="36" height="5" rx="1" fill="#0f3d6e"/><path d="M6 30V8h4v22M34 30V8h4v22" fill="#cbd5e1"/><rect x="6" y="5" width="32" height="5" rx="1" fill="#94a3b8"/>'
                 '<rect x="18" y="10" width="8" height="9" fill="#3b82c4"/><path d="M20 19h4l-1 5h-2z" fill="#0f3d6e"/><rect x="11" y="25" width="22" height="5" rx="1" fill="#94a3b8"/>',
        "tornio": '<rect x="2" y="29" width="40" height="6" rx="1" fill="#0f3d6e"/><rect x="3" y="9" width="11" height="20" rx="2" fill="#3b82c4"/>'
                  '<rect x="14" y="16" width="20" height="7" fill="#94a3b8"/><path d="M34 14l7 5.5-7 5.5z" fill="#0f3d6e"/>',
        "rettifica": '<circle cx="22" cy="13" r="10" fill="#e2e8f0" stroke="#3b82c4" stroke-width="3"/><circle cx="22" cy="13" r="3" fill="#0f3d6e"/>'
                     '<rect x="8" y="24" width="28" height="5" fill="#94a3b8"/><rect x="3" y="29" width="38" height="6" rx="1" fill="#0f3d6e"/>',
        "cmm": '<rect x="2" y="28" width="40" height="7" rx="1" fill="#334155"/><path d="M8 28V6h28v22" fill="none" stroke="#3b82c4" stroke-width="3"/>'
               '<rect x="19" y="6" width="6" height="13" fill="#0f3d6e"/><circle cx="22" cy="21" r="2.2" fill="#ef4444"/><rect x="14" y="23" width="16" height="5" rx="1" fill="#94a3b8"/>',
    }
    return f'<svg width="44" height="38" viewBox="0 0 44 38">{paths[kind]}</svg>'


def v_cover_meccanica():
    rows = [("Concorrente A", "Macchine, ISO 9001, inglese", "ok", "Richiesta d'offerta"),
            ("Concorrente B", "Macchine e certificazioni", "ok", "Richiesta d'offerta"),
            ("Concorrente C", "Foto del reparto, settori", "ok", "Richiesta d'offerta"),
            ("La tua officina", "Solo indirizzo e telefono", "ko", "Scartato")]
    body = "".join(f'<div class="srow {"you" if k == "ko" else ""}"><span class="nm"><i></i>{n}</span><span class="why">{w}</span><span class="st {k}">{s}</span></div>'
                   for n, w, k, s in rows)
    sheet = ('<div class="sheet"><div class="shead"><div><small>Ufficio acquisti · nuovo codice</small><b>Flangia Ø 120 in C45 · 2.000 pz</b></div>'
             '<span class="stag">Fornitori da valutare</span></div>'
             '<div class="srow h"><span>Fornitore</span><span>Cosa mostra il sito</span><span>Esito</span></div>' + body + '</div>')
    return (f'<div style="position:relative">{sheet}'
            + chip("Dal sito non si capiva cosa sai fare", "bad", "right:24px; bottom:-84px", True) + '</div>')


def v_parco_macchine():
    rows = [("fresa", "Centro di lavoro 5 assi", "Fresatura simultanea", "650 × 520 × 475", "× 2"),
            ("fresa", "Centro di lavoro verticale", "Pallet automatico", "1.020 × 560 × 510", "× 3"),
            ("tornio", "Tornio CNC bimandrino", "Utensili motorizzati", "Ø 320 · barra Ø 65", "× 4"),
            ("rettifica", "Rettificatrice in tondo", "Esterni e interni", "Ø 300 × 1.000", "× 1"),
            ("cmm", "Macchina di misura CMM", "Sala metrologica", "700 × 1.000 × 600", "× 1")]
    body = "".join(f'<div class="mrow"><span class="ic">{mach_icon(k)}</span><span><b>{n}</b><small>{d}</small></span><span class="cp">{c}</span><span class="q">{q}</span></div>'
                   for k, n, d, c, q in rows)
    inner = (off_nav() + '<div class="wbody"><div class="wk">Fresatura · tornitura · rettifica</div><div class="wh">Parco macchine</div>'
             '<div class="mrow h"><span></span><span>Macchina</span><span>Corse e capacità (mm)</span><span>N.</span></div>' + body + '</div>')
    return (f'<div style="position:relative">{win("latuaofficina.it/parco-macchine", inner)}'
            + chip("Capisce subito se fai al caso suo", "good", "right:-16px; top:-28px", True) + '</div>')


def sector_icon(kind):
    p = {
        "auto": '<path d="M3 17l3-7h16l3 7v5H3z"/><circle cx="8.5" cy="22" r="2.5" fill="#fff"/><circle cx="19.5" cy="22" r="2.5" fill="#fff"/>',
        "oleo": '<rect x="2" y="10" width="17" height="9" rx="1.5"/><path d="M19 14.5h7"/><path d="M8 10V6h4v4"/>',
        "med": '<path d="M11 4h6v7h7v6h-7v7h-6v-7H4v-6h7z"/>',
        "pack": '<path d="M4 9l10-5 10 5v11l-10 5-10-5z M4 9l10 5 10-5 M14 14v11"/>',
        "agri": '<path d="M6 23C6 11 14 5 24 5c0 10-5 18-17 18z M6 23l10-10"/>',
        "energia": '<path d="M16 3L6 16h7l-2 9 10-13h-7z"/>',
    }[kind]
    return f'<svg width="30" height="30" viewBox="0 0 28 28" fill="none" stroke="#0f3d6e" stroke-width="2" stroke-linejoin="round">{p}</svg>'


def seal(label="ISO"):
    return (f'<svg width="62" height="62" viewBox="0 0 64 64"><circle cx="32" cy="32" r="29" fill="#e8f0fa" stroke="#0f3d6e" stroke-width="2.5" stroke-dasharray="5 3"/>'
            f'<circle cx="32" cy="32" r="20" fill="#0f3d6e"/><text x="32" y="37" text-anchor="middle" font-size="13" font-weight="700" fill="#fff" font-family="Instrument Sans">{label}</text></svg>')


def v_certificazioni():
    certs = ('<div class="certs">'
             f'<div class="cert">{seal()}<div><b>ISO 9001:2015</b><small>Sistema di gestione qualità</small><span class="dl">↓ Scarica il certificato</span></div></div>'
             f'<div class="cert">{seal()}<div><b>ISO 14001:2015</b><small>Gestione ambientale</small><span class="dl">↓ Scarica il certificato</span></div></div></div>')
    sects = [("auto", "Automotive"), ("oleo", "Oleodinamica"), ("med", "Medicale"), ("pack", "Packaging"), ("agri", "Agricoltura"), ("energia", "Energia")]
    grid = '<div class="sects">' + "".join(f'<div class="sect">{sector_icon(k)}{n}</div>' for k, n in sects) + '</div>'
    inner = (off_nav() + '<div class="wbody"><div class="wk">Qualità</div><div class="wh">Certificazioni</div>' + certs
             + '<div class="wh" style="font-size:26px;margin-top:0">Settori serviti</div>' + grid + '</div>')
    return (f'<div style="position:relative">{win("latuaofficina.it/qualita", inner)}'
            + chip("Il buyer si riconosce", "good", "right:-16px; top:-28px", True) + '</div>')


def svg_cnc():
    return """<svg viewBox="0 0 200 200" preserveAspectRatio="xMidYMid slice"><defs>
<linearGradient id="c1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a5668"/><stop offset="1" stop-color="#202734"/></linearGradient>
<linearGradient id="c2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f1f3f6"/><stop offset="1" stop-color="#aeb7c3"/></linearGradient>
<linearGradient id="c3" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6d8fb8"/><stop offset=".5" stop-color="#22395a"/><stop offset="1" stop-color="#0f1d30"/></linearGradient></defs>
<rect width="200" height="200" fill="url(#c1)"/><circle cx="175" cy="20" r="60" fill="rgba(255,255,255,.07)"/>
<rect x="0" y="164" width="200" height="36" fill="#2b2f36"/><path d="M0 166H200" stroke="#f59e0b" stroke-width="3" stroke-dasharray="12 8"/>
<rect x="18" y="30" width="140" height="138" rx="6" fill="url(#c2)"/><rect x="18" y="30" width="140" height="14" rx="4" fill="#d5dbe2"/>
<rect x="28" y="34" width="34" height="6" rx="1" fill="#0f3d6e"/>
<rect x="30" y="54" width="90" height="88" rx="4" fill="url(#c3)"/>
<rect x="68" y="58" width="16" height="32" fill="#c7ced8"/><path d="M72 90h8l-1.5 12h-5z" fill="#e5e7eb"/>
<path d="M76 104 l-10 10 M76 104 l10 10" stroke="#7dd3fc" stroke-width="1.5" opacity=".7"/>
<rect x="52" y="114" width="48" height="14" fill="#8a96a6"/><rect x="40" y="128" width="72" height="7" fill="#5b6574"/>
<path d="M36 58 L58 140" stroke="rgba(255,255,255,.16)" stroke-width="10"/>
<rect x="128" y="54" width="22" height="50" rx="3" fill="#1f2937"/><rect x="131" y="58" width="16" height="14" fill="#22d3ee"/>
<g fill="#475569"><rect x="131" y="76" width="4" height="4"/><rect x="137" y="76" width="4" height="4"/><rect x="143" y="76" width="4" height="4"/><rect x="131" y="82" width="4" height="4"/><rect x="137" y="82" width="4" height="4"/><rect x="143" y="82" width="4" height="4"/></g>
<circle cx="139" cy="95" r="4" fill="#ef4444"/><rect x="164" y="60" width="10" height="104" fill="#3b4656"/><rect x="161" y="56" width="16" height="10" rx="2" fill="#22c55e"/></svg>"""


def svg_cmm():
    return """<svg viewBox="0 0 200 200" preserveAspectRatio="xMidYMid slice"><defs>
<linearGradient id="m1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3f5f8"/><stop offset="1" stop-color="#cfd6de"/></linearGradient>
<linearGradient id="m2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a3e44"/><stop offset="1" stop-color="#1e2125"/></linearGradient></defs>
<rect width="200" height="200" fill="url(#m1)"/><rect x="0" y="150" width="200" height="50" fill="#b8c2cd"/>
<rect x="16" y="112" width="168" height="44" rx="3" fill="url(#m2)"/><rect x="16" y="110" width="168" height="5" fill="#55595f"/>
<g fill="#3d4149"><circle cx="40" cy="134" r="2"/><circle cx="70" cy="134" r="2"/><circle cx="130" cy="134" r="2"/><circle cx="160" cy="134" r="2"/></g>
<rect x="30" y="156" width="16" height="44" fill="#6b7684"/><rect x="154" y="156" width="16" height="44" fill="#6b7684"/>
<rect x="38" y="44" width="11" height="68" fill="#eef1f4" stroke="#9aa3ae"/><rect x="152" y="44" width="11" height="68" fill="#eef1f4" stroke="#9aa3ae"/>
<rect x="32" y="36" width="137" height="13" fill="#fafbfc" stroke="#9aa3ae"/><rect x="40" y="39" width="22" height="6" fill="#0f3d6e"/>
<rect x="92" y="48" width="17" height="42" fill="#d5dbe2" stroke="#9aa3ae"/><path d="M100.5 90v12" stroke="#4b5563" stroke-width="2.5"/>
<circle cx="100.5" cy="104" r="3.5" fill="#ef4444"/><rect x="78" y="102" width="46" height="10" rx="2" fill="#aeb7c3"/>
<circle cx="101" cy="107" r="3" fill="#7d8896"/><rect x="0" y="0" width="200" height="22" fill="#e6eaef"/>
<rect x="20" y="6" width="40" height="10" rx="2" fill="#fff" opacity=".8"/><rect x="140" y="6" width="40" height="10" rx="2" fill="#fff" opacity=".8"/></svg>"""


def svg_pezzi():
    holes = "".join(f'<circle cx="{88 + 44 * c:.1f}" cy="{96 + 44 * s:.1f}" r="6.5" fill="#1c232d"/>'
                    for c, s in [(1, 0), (0.5, 0.866), (-0.5, 0.866), (-1, 0), (-0.5, -0.866), (0.5, -0.866)])
    return f"""<svg viewBox="0 0 200 200" preserveAspectRatio="xMidYMid slice"><defs>
<radialGradient id="p1" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="#f7f9fb"/><stop offset=".55" stop-color="#b3bcc8"/><stop offset="1" stop-color="#6b7684"/></radialGradient>
<linearGradient id="p2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1f4f7"/><stop offset=".45" stop-color="#a3adb9"/><stop offset="1" stop-color="#5d6876"/></linearGradient>
<linearGradient id="p3" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#344255"/><stop offset="1" stop-color="#1b2330"/></linearGradient></defs>
<rect width="200" height="200" fill="url(#p3)"/><ellipse cx="94" cy="104" rx="66" ry="66" fill="rgba(0,0,0,.35)"/>
<circle cx="88" cy="96" r="64" fill="url(#p1)"/><circle cx="88" cy="96" r="30" fill="none" stroke="#8b96a4" stroke-width="2"/>
<circle cx="88" cy="96" r="20" fill="#1c232d"/>{holes}
<g transform="rotate(-28 160 165)"><rect x="112" y="156" width="92" height="17" rx="2" fill="url(#p2)"/><rect x="100" y="159" width="16" height="11" fill="url(#p2)"/>
<rect x="150" y="156" width="3" height="17" fill="#7d8896"/></g></svg>"""


def svg_magazzino():
    import random
    random.seed(3)
    marks = ["#ef4444", "#22c55e", "#eab308", "#3b82f6"]
    bars = ""
    for row, y in enumerate([30, 85, 140]):
        for i in range(8):
            x = 30 + i * 20 + (row % 2) * 4
            for j in range(2):
                cy = y + 22 - j * 15
                cx = x + (j * 9)
                if cx > 178:
                    continue
                m = marks[(i + row) % 4]
                bars += (f'<circle cx="{cx}" cy="{cy}" r="7.5" fill="#c4ccd6" stroke="#7d8896" stroke-width="1.2"/>'
                         f'<path d="M{cx - 7.5} {cy} A7.5 7.5 0 0 1 {cx} {cy - 7.5} L{cx} {cy} Z" fill="{m}"/>')
    beams = "".join(f'<rect x="12" y="{y + 30}" width="176" height="7" fill="#f59e0b"/>' for y in [30, 85, 140])
    return f"""<svg viewBox="0 0 200 200" preserveAspectRatio="xMidYMid slice"><rect width="200" height="200" fill="#3a4350"/>
<rect x="0" y="0" width="200" height="200" fill="rgba(255,255,255,.04)"/>{bars}{beams}
<rect x="10" y="0" width="8" height="200" fill="#1d4ed8"/><rect x="182" y="0" width="8" height="200" fill="#1d4ed8"/></svg>"""


def v_foto_officina():
    bad = f'<div class="photo">{mosaic()}<div class="wm">STOCK</div><div class="fname">ingranaggi_stock.jpg</div></div>'
    tiles = [(svg_cnc(), "Reparto CNC"), (svg_cmm(), "Sala metrologica"), (svg_pezzi(), "Pezzi finiti"), (svg_magazzino(), "Magazzino barre")]
    good = '<div class="gal">' + "".join(f'<div class="g">{s}<span>{t}</span></div>' for s, t in tiles) + '</div>'
    return ('<div class="pair" style="align-items:center">'
            f'<div class="col">{chip("Foto prese dal web", "bad")}{bad}</div>'
            f'<div class="col">{chip("Il tuo reparto, vero", "good")}{good}</div></div>')


def v_rdo():
    mats = '<div class="mats"><span class="on">Acciaio C45</span><span>Inox AISI 316</span><span>Alluminio 6082</span><span>Ottone</span></div>'
    files = ('<div class="drop"><div class="file"><span class="ft step">STEP</span>flangia_rev3.step<small>2,4 MB</small><span class="okk">✓</span></div>'
             '<div class="file"><span class="ft pdf">PDF</span>flangia_rev3.pdf<small>380 KB</small><span class="okk">✓</span></div>'
             '</div>')
    form = ('<div class="rdo">'
            '<div class="fld"><div class="l">Azienda</div><div class="i">Cliente Srl</div></div>'
            '<div class="fld"><div class="l">Quantità</div><div class="i">2.000 pz / anno</div></div>'
            f'<div class="fld full"><div class="l">Materiale</div>{mats}</div>'
            f'<div class="fld full"><div class="l">Disegni</div>{files}</div></div>'
            '<div class="wsend">Invia la richiesta d\'offerta</div>')
    inner = off_nav() + f'<div class="wbody"><div class="wh" style="margin-top:0">Richiedi un\'offerta</div>{form}</div>'
    return (f'<div style="position:relative">{win("latuaofficina.it/richiesta-offerta", inner)}'
            + chip("Tutto quello che serve per quotare", "good", "right:-16px; top:-28px", True) + '</div>')


def v_inglese():
    part = ('<svg width="150" height="150" viewBox="0 0 200 200"><defs><radialGradient id="e1" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="#f7f9fb"/>'
            '<stop offset=".55" stop-color="#b3bcc8"/><stop offset="1" stop-color="#6b7684"/></radialGradient></defs>'
            '<circle cx="100" cy="100" r="92" fill="url(#e1)"/><circle cx="100" cy="100" r="30" fill="#0b2440"/>'
            + "".join(f'<circle cx="{100 + 62 * c:.1f}" cy="{100 + 62 * s:.1f}" r="9" fill="#0b2440"/>'
                      for c, s in [(1, 0), (0.5, 0.866), (-0.5, 0.866), (-1, 0), (-0.5, -0.866), (0.5, -0.866)]) + '</svg>')
    hero = ('<div class="ehero"><div class="wk">ISO 9001 certified</div>'
            '<h4>Precision CNC machining for automotive and hydraulics</h4>'
            '<p>From prototypes to series production</p><span class="eb">Request a quote →</span>' + part + '</div>')
    cards = ('<div class="ecards"><div class="ecard">5-axis milling<small>Up to 1,020 mm</small></div>'
             '<div class="ecard">CNC turning<small>Bar stock up to Ø 65</small></div>'
             '<div class="ecard">Grinding<small>Internal and external</small></div></div>')
    inner = off_nav(("Machining", "Machines", "Quality", "Contact"), "EN") + hero + cards
    return (f'<div style="position:relative">{win("latuaofficina.it/en", inner)}'
            + chip("Pronto per i buyer esteri", "good", "right:-16px; top:-28px", True) + '</div>')


def checklist(rows, width=860):
    html_rows = "".join(f'<div class="crow {k}"><span class="cic {k}">{"✓" if k == "ok" else "✕"}</span>{t}</div>' for k, t in rows)
    return f'<div class="check" style="width:{width}px">{html_rows}</div>'


def v_cta_meccanica():
    return checklist([("ok", "Parco macchine con le capacità"), ("ok", "Certificazioni e settori serviti"),
                      ("ok", "Foto vere dell'officina"), ("ok", "Richiesta d'offerta con disegni"), ("ok", "Versione in inglese")])


# ---------- AI e automazioni ----------

VCSS += """
.pcard { width: 420px; height: 540px; border-radius: 24px; overflow: hidden; background: #fff; color: #111827; position: relative; font-family: 'Instrument Sans', sans-serif;
  box-shadow: 0 30px 70px rgba(0,0,0,.5), 0 0 0 1.5px rgba(232,240,255,.12); }
.pcard.dim { filter: saturate(.6) brightness(.9); }
.wd-bar { background: #2b579a; color: #fff; font-size: 14px; padding: 12px 16px; white-space: nowrap; overflow: hidden; }
.xl-bar { background: #217346; color: #fff; font-size: 14px; padding: 12px 16px; white-space: nowrap; overflow: hidden; }
.wd-rib { background: #f3f4f6; border-bottom: 1px solid #e5e7eb; display: flex; gap: 8px; padding: 9px 14px; }
.wd-rib i { width: 24px; height: 16px; background: #d1d5db; border-radius: 3px; display: block; }
.wd-page { margin: 16px; background: #fff; box-shadow: 0 1px 6px rgba(0,0,0,.2); padding: 18px; height: 410px; font-size: 13.5px; display: flex; flex-direction: column; gap: 9px; position: relative; color: #374151; }
.wd-page i { display: block; height: 6px; border-radius: 3px; background: #e5e7eb; }
.wd-page .tb { display: grid; grid-template-columns: 2fr .6fr 1fr; border: 1px solid #d1d5db; font-size: 12.5px; }
.wd-page .tb span { padding: 6px 7px; border-right: 1px solid #e5e7eb; border-bottom: 1px solid #e5e7eb; }
.hl { background: #fde047; padding: 0 4px; font-weight: 700; color: #111827; }
.sticky { position: absolute; right: -10px; bottom: 30px; width: 170px; background: #fef08a; color: #713f12; font-size: 15px; padding: 12px 14px; transform: rotate(5deg); box-shadow: 0 8px 18px rgba(0,0,0,.22); font-weight: 700; line-height: 1.3; }
.cursor { display: inline-block; width: 2px; height: 15px; background: #111; vertical-align: middle; margin-left: 1px; }
.xl-fx { display: flex; gap: 10px; font-size: 12.5px; padding: 8px 12px; border-bottom: 1px solid #e5e7eb; color: #374151; font-family: 'Martian Mono', monospace; white-space: nowrap; overflow: hidden; }
.xl-fx b { color: #6b7280; font-weight: 500; }
.xl { display: grid; font-size: 13px; }
.xl span { border-right: 1px solid #e5e7eb; border-bottom: 1px solid #e5e7eb; padding: 8px 7px; white-space: nowrap; overflow: hidden; height: 33px; }
.xl span.hd { background: #f3f4f6; color: #6b7280; font-weight: 600; text-align: center; }
.xl span.err { background: #fee2e2; color: #b91c1c; font-weight: 700; box-shadow: inset 0 0 0 2px #ef4444; }
.xl span.sel { box-shadow: inset 0 0 0 2px #217346; }
.xtabs { position: absolute; bottom: 0; left: 0; right: 0; display: flex; gap: 3px; background: #f3f4f6; padding: 7px 8px; font-size: 12px; border-top: 1px solid #e5e7eb; }
.xtabs span { padding: 5px 9px; background: #e5e7eb; border-radius: 4px; color: #374151; white-space: nowrap; }
.xtabs span.on { background: #fff; color: #217346; font-weight: 700; }
.mini { margin: 16px 16px 0; border: 1.5px solid #e5e7eb; border-radius: 14px; padding: 12px 14px; font-size: 13.5px; display: flex; flex-direction: column; gap: 7px; }
.mini .t { font-weight: 700; font-size: 14.5px; display: flex; justify-content: space-between; } .mini .t span { color: #059669; font-size: 12px; }
.mini .kv { display: flex; justify-content: space-between; border-bottom: 1px dashed #e5e7eb; padding-bottom: 5px; } .mini .kv span { color: #6b7280; }
.mini .kv:last-child { border-bottom: 0; padding-bottom: 0; }
.ainode { display: flex; align-items: center; justify-content: center; gap: 12px; height: 62px; font-size: 13.5px; font-weight: 700; color: #0e7490; position: relative; }
.ainode:before { content: ''; position: absolute; left: 50%; top: 0; bottom: 0; width: 2px; background: linear-gradient(#5FD98C, #0A6CF0); z-index: 0; }
.ainode b { width: 40px; height: 40px; border-radius: 50%; background: linear-gradient(135deg, #5FD98C, #1BC0C9 45%, #0A6CF0); color: #fff; display: flex; align-items: center; justify-content: center; font-size: 13px; box-shadow: 0 0 0 6px rgba(27,192,201,.16); z-index: 1; }
.ainode em2 { position: absolute; left: calc(50% + 32px); font-style: normal; }
.pdfdoc { margin: 0 16px; border-radius: 12px; border: 1.5px solid #e5e7eb; padding: 14px; font-size: 13px; display: flex; flex-direction: column; gap: 6px; position: relative; box-shadow: 0 6px 18px rgba(0,0,0,.08); }
.pdfdoc .top { display: flex; justify-content: space-between; align-items: center; padding-bottom: 6px; border-bottom: 2px solid #0f3d6e; margin-bottom: 2px; }
.pdfdoc .lg { font-weight: 700; font-size: 12px; letter-spacing: .06em; display: flex; align-items: center; gap: 8px; } .pdfdoc .lg i { width: 22px; height: 22px; background: linear-gradient(135deg, #0f3d6e, #3b82c4); border-radius: 6px; display: block; }
.pdfdoc .nr { font-size: 12px; color: #6b7280; text-align: right; } .pdfdoc .nr b { display: block; color: #111827; font-size: 14px; }
.pdfdoc .tr { display: flex; justify-content: space-between; border-bottom: 1px solid #f1f5f9; padding: 3px 0; } .pdfdoc .tr span { color: #4b5563; }
.pdfdoc .tot { display: flex; justify-content: space-between; font-weight: 700; font-size: 14.5px; padding-top: 3px; }
.pacts { display: flex; gap: 10px; margin: 16px; } .pacts span { flex: 1; text-align: center; padding: 12px 0; border-radius: 10px; background: #0f3d6e; color: #fff; font-weight: 600; font-size: 14px; } .pacts span.alt { background: #f1f5f9; color: #0f172a; }
.ready { position: absolute; right: 12px; top: -13px; background: #059669; color: #fff; font-size: 12px; font-weight: 700; padding: 5px 11px; border-radius: 999px; }
.pdftag { position: absolute; left: 12px; top: -12px; background: #dc2626; color: #fff; font-size: 11px; font-weight: 700; padding: 4px 9px; border-radius: 6px; }
.ddt { margin: 16px 16px 0; border: 1.5px solid #e5e7eb; border-radius: 10px; padding: 13px 14px; font-size: 12.5px; background: #fffef7; display: flex; flex-direction: column; gap: 7px; box-shadow: 0 6px 18px rgba(0,0,0,.08); }
.ddt .hd { display: flex; justify-content: space-between; font-weight: 700; font-size: 13.5px; align-items: center; }
.ddt .ln { display: flex; gap: 8px; align-items: center; } .ddt .ln span { color: #6b7280; }
.ddt .tb { display: grid; grid-template-columns: 1.1fr 1.6fr .7fr; border-top: 1px solid #e5e7eb; }
.ddt .tb span { padding: 5px 4px; border-bottom: 1px solid #f1f1f1; }
.ddt .tb span.h { color: #9ca3af; font-size: 11px; text-transform: uppercase; letter-spacing: .06em; }
.mark { box-shadow: 0 0 0 2px #06b6d4; background: rgba(6,182,212,.13); border-radius: 4px; padding: 0 4px; color: #0e7490; font-weight: 700; }
.gest { margin: 0 16px; border-radius: 12px; overflow: hidden; border: 1.5px solid #e5e7eb; font-size: 12.5px; box-shadow: 0 6px 18px rgba(0,0,0,.08); }
.gest .gt { background: #0f172a; color: #e2e8f0; padding: 9px 12px; font-weight: 600; display: flex; justify-content: space-between; }
.gest .gt span { color: #94a3b8; font-weight: 400; }
.gest .gr { display: grid; grid-template-columns: .9fr .9fr 1.2fr .5fr; padding: 8px 12px; border-bottom: 1px solid #f1f5f9; gap: 6px; }
.gest .gr.h { color: #94a3b8; font-size: 10.5px; text-transform: uppercase; letter-spacing: .08em; }
.gest .gr.new { background: #ecfdf5; box-shadow: inset 3px 0 0 #10b981; font-weight: 700; }
.imported { margin: 12px 16px 0; font-size: 13.5px; font-weight: 700; color: #047857; display: flex; align-items: center; gap: 8px; }
.mail-top { background: #f8fafc; padding: 14px 16px; border-bottom: 1px solid #e5e7eb; font-size: 15px; font-weight: 700; display: flex; justify-content: space-between; align-items: center; }
.mail-top span { font-size: 12px; font-weight: 700; background: #e11d48; color: #fff; padding: 3px 9px; border-radius: 999px; }
.mrowm { display: flex; gap: 12px; padding: 12px 16px; border-bottom: 1px solid #f1f5f9; font-size: 13.5px; align-items: flex-start; }
.mrowm .av2 { width: 32px; height: 32px; border-radius: 50%; background: linear-gradient(135deg, #e2e8f0, #cbd5e1); flex: none; }
.mrowm .mc { flex: 1; min-width: 0; } .mrowm .mc b { display: block; font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.mrowm .mc span { color: #6b7280; display: block; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.mrowm .tm { font-size: 11.5px; color: #9ca3af; white-space: nowrap; }
.mrowm.lost { background: #fff1f2; box-shadow: inset 3px 0 0 #f43f5e; } .mrowm.lost .tm { color: #e11d48; font-weight: 700; } .mrowm.lost .mc b { font-weight: 800; }
.chat-h { padding: 48px 14px 10px; background: #f8fafc; display: flex; gap: 10px; align-items: center; border-bottom: 1px solid #e5e7eb; }
.chat-h .bot { width: 34px; height: 34px; border-radius: 50%; background: linear-gradient(135deg, #1BC0C9, #0A6CF0); flex: none; display: flex; align-items: center; justify-content: center; }
.chat-h b { font-size: 14px; display: block; } .chat-h small { font-size: 11px; color: #059669; }
.chat { padding: 12px; background: #e7edf4; height: 100%; display: flex; flex-direction: column; gap: 10px; }
.bub { background: #fff; border-radius: 4px 14px 14px 14px; padding: 11px 12px; font-size: 12.5px; box-shadow: 0 1px 2px rgba(0,0,0,.08); display: flex; flex-direction: column; gap: 5px; }
.bub .bt { font-weight: 700; font-size: 13.5px; display: flex; align-items: center; gap: 6px; color: #0f172a; }
.bub .kv2 span { color: #6b7280; }
.bub .asg { margin-top: 3px; font-weight: 700; color: #0369a1; }
.bub .acts { display: flex; gap: 6px; margin-top: 5px; } .bub .acts span { flex: 1; text-align: center; padding: 8px 0; border-radius: 8px; background: #0f172a; color: #fff; font-weight: 600; font-size: 12px; } .bub .acts span.alt { background: #e2e8f0; color: #0f172a; }
.bub .tm2 { align-self: flex-end; font-size: 10.5px; color: #9ca3af; }
.bub.small { font-size: 12px; color: #374151; }
.em-h { padding: 16px; border-bottom: 1px solid #e5e7eb; font-size: 13px; display: flex; flex-direction: column; gap: 4px; }
.em-h b { font-size: 17px; letter-spacing: -0.01em; } .em-h span { color: #6b7280; }
.kpis { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; padding: 14px 16px 4px; }
.kpi { border-radius: 12px; background: #f1f5f9; padding: 10px 12px; } .kpi small { font-size: 11.5px; color: #64748b; display: block; } .kpi b { font-size: 27px; letter-spacing: -0.02em; }
.bars { display: flex; align-items: flex-end; gap: 12px; height: 120px; padding: 12px 20px 0; }
.bars div { flex: 1; display: flex; flex-direction: column; align-items: center; gap: 5px; font-size: 11px; color: #64748b; justify-content: flex-end; height: 100%; }
.bars i { display: block; width: 100%; border-radius: 6px 6px 2px 2px; background: linear-gradient(#1BC0C9, #0A6CF0); }
.todo { margin: 14px 16px; font-size: 13px; display: flex; flex-direction: column; gap: 7px; } .todo b { font-size: 13.5px; }
.todo span { display: flex; gap: 8px; align-items: center; } .todo span:before { content: ''; width: 12px; height: 12px; border-radius: 3px; border: 1.5px solid #94a3b8; flex: none; }
.paper { position: absolute; width: 290px; height: 370px; background: #fff; border-radius: 10px; box-shadow: 0 24px 50px rgba(0,0,0,.5); padding: 20px; color: #111827; font-size: 14px; display: flex; flex-direction: column; gap: 9px; }
.paper .pt2 { font-weight: 700; font-size: 18px; letter-spacing: -0.01em; } .paper small { color: #6b7280; font-size: 13px; }
.paper i { display: block; height: 7px; border-radius: 4px; background: #e5e7eb; }
.paper .stamp { margin-top: auto; align-self: flex-end; border: 2.5px solid #dc2626; color: #dc2626; font-weight: 800; font-size: 13px; padding: 5px 9px; border-radius: 6px; transform: rotate(-8deg); letter-spacing: .08em; }
.keycap { display: inline-flex; align-items: center; justify-content: center; min-width: 76px; height: 66px; padding: 0 16px; border-radius: 14px; background: linear-gradient(#2a3350, #151b30);
  border: 1.5px solid rgba(232,240,255,.22); box-shadow: 0 6px 0 #0a0e1c, 0 16px 30px rgba(0,0,0,.45); color: #E8F0FF; font-size: 24px; font-weight: 500; font-family: 'Martian Mono', monospace; }
.pipe { display: flex; align-items: center; }
.pnode { width: 250px; border-radius: 22px; padding: 22px; background: rgba(8,20,48,.85); border: 1.5px solid rgba(0,229,255,.22); display: flex; flex-direction: column; gap: 13px; }
.pnode.mid { background: linear-gradient(160deg, rgba(27,192,201,.2), rgba(10,108,240,.2)), #081430; border-color: rgba(0,229,255,.6); box-shadow: 0 0 70px rgba(0,229,255,.18); align-items: center; text-align: center; }
.pnode .pt { font-family: 'Martian Mono', monospace; font-size: 14px; letter-spacing: .14em; text-transform: uppercase; color: #7DEBFF; }
.pnode span { font-size: 24px; color: #E8F0FF; display: flex; align-items: center; gap: 12px; }
.pnode span:before { content: ''; width: 8px; height: 8px; border-radius: 50%; background: #1BC0C9; flex: none; }
.pnode.mid span:before { display: none; }
.pnode img { height: 70px; }
.parrow { width: 60px; height: 4px; background: linear-gradient(90deg, #5FD98C, #0A6CF0); position: relative; flex: none; }
.parrow:after { content: ''; position: absolute; right: -4px; top: -8px; border-left: 14px solid #0A6CF0; border-top: 10px solid transparent; border-bottom: 10px solid transparent; }
"""

BELL = ('<svg width="16" height="16" viewBox="0 0 24 24" fill="#f59e0b"><path d="M12 22a2.5 2.5 0 0 0 2.5-2.5h-5A2.5 2.5 0 0 0 12 22zm7-6V11a7 7 0 0 0-5.5-6.8V3a1.5 1.5 0 0 0-3 0v1.2A7 7 0 0 0 5 11v5l-2 2v1h18v-1z"/></svg>')


def xl_grid(cols, rows, widths):
    g = f'<div class="xl" style="grid-template-columns:{" ".join(widths)}">'
    g += "".join(f'<span class="hd">{c}</span>' for c in cols)
    for r in rows:
        for cell in r:
            cls, txt = (cell if isinstance(cell, tuple) else ("", cell))
            g += f'<span class="{cls}">{txt}</span>'
    return g + '</div>'


def v_cover_ai():
    def paper(title, sub, left, top, rot, stamp=""):
        lines_ = "".join(f'<i style="width:{w}%"></i>' for w in [90, 70, 84, 60, 92, 76, 66])
        st = f'<span class="stamp">{stamp}</span>' if stamp else ""
        return (f'<div class="paper" style="left:{left}px; top:{top}px; height:320px; transform:rotate({rot}deg)">'
                f'<div class="pt2">{title}</div><small>{sub}</small>{lines_}{st}</div>')
    papers = (paper("Ordine n. 88", "Cliente Srl · 02/12", 0, 96, -7)
              + paper("Bolletta energia", "Periodo novembre", 30, 150, -2)
              + paper("DDT n. 2417", "Fornitore Spa · 03/12", 64, 204, 4, "DA REGISTRARE"))
    rows = [["03/12", "2417", "ART-4471", "100"], ["03/12", "2417", "ART-4480", "250"], ["03/12", "2417", ("err", "ART-44B1"), ("err", "1O0")],
            ["", "", ("sel", '<span class="cursor"></span>'), ""], ["", "", "", ""], ["", "", "", ""], ["", "", "", ""]]
    sheet = ('<div class="pcard" style="position:absolute; right:0; top:110px; width:480px; height:420px">'
             '<div class="xl-bar">carico_magazzino_DEF.xlsx</div><div class="xl-fx"><b>fx</b>ART-44</div>'
             + xl_grid(["Data", "DDT", "Codice", "Q.tà"], rows, ["1fr", "1fr", "1.4fr", ".8fr"])
             + '<div class="xtabs"><span class="on">Dicembre</span><span>Novembre</span><span>Ottobre</span><span>Vecchio</span></div></div>')
    keys = ('<div style="position:absolute; left:70px; top:0; display:flex; gap:10px; z-index:6"><span class="keycap">Ctrl</span><span class="keycap">C</span></div>'
            '<div style="position:absolute; left:322px; top:22px; width:180px; height:4px; background:linear-gradient(90deg,#5FD98C,#0A6CF0); border-radius:4px"></div>'
            '<div style="position:absolute; right:150px; top:0; display:flex; gap:10px; z-index:6"><span class="keycap">Ctrl</span><span class="keycap">V</span></div>')
    return ('<div style="position:relative; width:920px; height:610px">' + papers + sheet + keys
            + chip("Ogni settimana da capo", "bad", "left:0; top:556px", True)
            + chip("Errori di battitura", "bad", "right:20px; top:556px", True) + '</div>')


def v_preventivi():
    lines_ = lambda ws: "".join(f'<i style="width:{w}%"></i>' for w in ws)
    prima = ('<div class="pcard dim"><div class="wd-bar">preventivo_cliente_DEF_v3.docx</div><div class="wd-rib">' + "<i></i>" * 9 + '</div>'
             '<div class="wd-page"><div>Spett.le <span class="hl">[NOME CLIENTE]</span></div>' + lines_([70, 45])
             + '<div>Oggetto: preventivo <span class="hl">[SERVIZIO]</span></div>' + lines_([92, 84, 88, 60])
             + '<div class="tb"><span>Descrizione</span><span>Q.tà</span><span>Prezzo</span><span>Voce 1</span><span>?</span><span class="hl">€ ???</span>'
             '<span>Voce 2</span><span>?</span><span class="hl">€ ???</span></div>' + lines_([80, 66])
             + '<div>Totale: <span class="hl">€ ????</span><span class="cursor"></span></div>'
             '<div class="sticky">Ricontrollare i prezzi del listino!</div></div></div>')
    dopo = ('<div class="pcard"><div class="mini"><div class="t">Richiesta dal sito <span>● appena arrivata</span></div>'
            '<div class="kv"><span>Servizio</span>Manutenzione impianto</div><div class="kv"><span>Quantità</span>3 unità</div>'
            '<div class="kv"><span>Comune</span>Legnano</div></div>'
            '<div class="ainode"><b>AI</b></div>'
            '<div class="pdfdoc"><span class="pdftag">PDF</span><span class="ready">Pronto da inviare</span>'
            '<div class="top"><span class="lg"><i></i>LA TUA AZIENDA</span><span class="nr">Preventivo<b>n. 128</b></span></div>'
            '<div class="tr"><span>Manutenzione impianto × 3</span>€ 540,00</div><div class="tr"><span>Uscita tecnico</span>€ 60,00</div>'
            '<div class="tr"><span>Materiali di consumo</span>€ 45,00</div><div class="tot"><span>Totale</span>€ 645,00</div></div>'
            '<div class="pacts"><span class="alt">Modifica</span><span>Invia al cliente</span></div></div>')
    return ('<div class="pair">'
            f'<div class="col">{chip("Prima: ogni volta da capo", "bad")}{prima}</div>'
            f'<div class="col">{chip("Dopo: lo controlli e via", "good")}{dopo}</div></div>')


def v_documenti():
    rows = [["01/12", "2398", "ART-4471", "100"], ["01/12", "2398", "ART-4502", "40"], ["02/12", "2405", "ART-4480", "250"],
            ["03/12", "2417", ("err", "ART-44B1"), ("err", "1O0")], ["03/12", ("sel", '24<span class="cursor"></span>'), "", ""],
            ["", "", "", ""], ["", "", "", ""], ["", "", "", ""], ["", "", "", ""], ["", "", "", ""]]
    prima = ('<div class="pcard dim"><div class="xl-bar">carico_magazzino_DEF.xlsx</div><div class="xl-fx"><b>fx</b>24</div>'
             + xl_grid(["Data", "DDT", "Codice", "Q.tà"], rows, ["1fr", "1fr", "1.4fr", ".8fr"])
             + '<div class="xtabs"><span class="on">Dicembre</span><span>Novembre</span><span>Ottobre</span></div></div>')
    ddt = ('<div class="ddt"><div class="hd"><span>DOCUMENTO DI TRASPORTO</span><span class="mark">n. 2417</span></div>'
           '<div class="ln"><span>Data</span><b class="mark">03/12/2026</b><span style="margin-left:auto">Fornitore Spa</span></div>'
           '<div class="tb"><span class="h">Codice</span><span class="h">Descrizione</span><span class="h">Q.tà</span>'
           '<span class="mark">ART-4471</span><span>Boccola Ø 20</span><span class="mark">100</span>'
           '<span class="mark">ART-4481</span><span>Perno temprato</span><span class="mark">100</span></div></div>')
    gest = ('<div class="gest"><div class="gt">Gestionale · Carichi <span>dicembre</span></div>'
            '<div class="gr h"><span>Data</span><span>DDT</span><span>Codice</span><span>Q.tà</span></div>'
            '<div class="gr"><span>02/12</span><span>2405</span><span>ART-4480</span><span>250</span></div>'
            '<div class="gr new"><span>03/12</span><span>2417</span><span>ART-4471</span><span>100</span></div>'
            '<div class="gr new"><span>03/12</span><span>2417</span><span>ART-4481</span><span>100</span></div></div>')
    dopo = (f'<div class="pcard">{ddt}<div class="ainode"><b>AI</b></div>{gest}'
            '<div class="imported">✓ Registrato dal DDT 2417, da verificare</div></div>')
    return ('<div class="pair">'
            f'<div class="col">{chip("Prima: ricopiati a mano", "bad")}{prima}</div>'
            f'<div class="col">{chip("Dopo: letti in automatico", "good")}{dopo}</div></div>')


def v_richieste():
    mails = [("Newsletter fornitore", "Le novità di dicembre", "09:12", ""), ("Fattura n. 1184", "In allegato la fattura", "ieri", ""),
             ("Promo cancelleria", "Solo per questa settimana", "ieri", ""),
             ("Modulo contatti del sito", "Buongiorno, vorrei un preventivo per…", "3 giorni fa", "lost"),
             ("Corriere espresso", "La tua spedizione è in consegna", "lun", ""), ("Commercialista", "Scadenze di fine anno", "lun", ""),
             ("Webinar", "Iscriviti all'evento", "dom", "")]
    rows = "".join(f'<div class="mrowm {c}"><span class="av2"></span><div class="mc"><b>{a}</b><span>{b}</span></div><span class="tm">{t}</span></div>'
                   for a, b, t, c in mails)
    prima = f'<div class="pcard dim"><div class="mail-top">Posta in arrivo <span>124</span></div>{rows}</div>'
    bot = '<svg width="18" height="18" viewBox="0 0 24 24" fill="#fff"><rect x="4" y="7" width="16" height="12" rx="4"/><circle cx="9" cy="13" r="1.8" fill="#0A6CF0"/><circle cx="15" cy="13" r="1.8" fill="#0A6CF0"/><rect x="11" y="3" width="2" height="4"/></svg>'
    chat = (f'<div class="chat-h"><span class="bot">{bot}</span><div><b>Richieste dal sito</b><small>● attivo</small></div></div><div class="chat">'
            '<div class="bub small">Richiesta assistenza da cliente esistente: assegnata a Sara.<span class="tm2">09:40</span></div>'
            f'<div class="bub"><div class="bt">{BELL}Nuova richiesta di preventivo</div>'
            '<div class="kv2"><span>Nome:</span> Marco B.</div><div class="kv2"><span>Comune:</span> Busto Arsizio</div>'
            '<div class="kv2"><span>Servizio:</span> Climatizzazione</div><div class="kv2"><span>Tel:</span> 333 000 0000</div>'
            '<div class="asg">→ Assegnata a Luca, ufficio tecnico</div><div class="acts"><span>Chiama</span><span class="alt">Gestita</span></div>'
            '<span class="tm2">adesso</span></div></div>')
    dopo = phone(chat, 320, 540)
    return ('<div class="pair">'
            f'<div class="col">{chip("Prima: persa tra le mail", "bad")}{prima}</div>'
            f'<div class="col">{chip("Dopo: subito al tecnico", "good")}{dopo}</div></div>')


def v_report():
    rows = [["Richieste", "=CONTA.SE(…)", ("err", "#RIF!")], ["Preventivi", "=SOMMA(B2:B9)", "11"], ["Ordini", "=CONTA.SE(…)", ("err", "#N/D")],
            ["Da richiamare", "?", ""], ["", "", ""], ["", "", ""], ["", "", ""], ["", "", ""], ["", "", ""], ["", "", ""], ["", "", ""]]
    prima = ('<div class="pcard dim"><div class="xl-bar">Report_novembre_v4_FINALE.xlsx</div><div class="xl-fx"><b>fx</b>=CONTA.SE(Richieste!C:C;"nov")</div>'
             + xl_grid(["Voce", "Formula", "Valore"], rows, ["1.2fr", "1.5fr", ".8fr"])
             + '<div class="xtabs"><span class="on">Report</span><span>Richieste</span><span>Preventivi</span><span>Ordini</span></div></div>')
    bars = "".join(f'<div><i style="height:{h}%"></i>{d}</div>' for d, h in [("Lun", 55), ("Mar", 80), ("Mer", 40), ("Gio", 95), ("Ven", 65)])
    dopo = ('<div class="pcard"><div class="em-h"><span>Da: Report automatico · lunedì 08:00</span><b>La tua settimana in breve</b></div>'
            '<div class="kpis"><div class="kpi"><small>Richieste</small><b>18</b></div><div class="kpi"><small>Preventivi</small><b>11</b></div>'
            '<div class="kpi"><small>Ordini</small><b>6</b></div></div>'
            f'<div class="bars">{bars}</div>'
            '<div class="todo"><b>Da richiamare questa settimana</b><span>Cliente Srl · preventivo n. 121</span>'
            '<span>Studio Bianchi · richiesta del 3/12</span><span>Marco B. · climatizzazione</span></div></div>')
    return ('<div class="pair">'
            f'<div class="col">{chip("Prima: a mano su Excel", "bad")}{prima}</div>'
            f'<div class="col">{chip("Dopo: arriva da solo", "good")}{dopo}</div></div>')


def v_cta_ai():
    logo = f'<img src="data:image/png;base64,{_logo_b64()}">'
    return ('<div class="pipe">'
            '<div class="pnode"><div class="pt">I tuoi dati</div><span>Moduli</span><span>Documenti</span><span>Mail</span></div>'
            '<div class="parrow"></div>'
            f'<div class="pnode mid">{logo}<div class="pt">Su misura</div><span style="font-size:22px">Automazioni e AI</span></div>'
            '<div class="parrow"></div>'
            '<div class="pnode"><div class="pt">Dove ti serve</div><span>Gestionale</span><span>Telegram</span><span>PDF e report</span></div></div>')


def _logo_b64():
    import base64
    from pathlib import Path
    return base64.b64encode((Path(__file__).resolve().parent.parent / "brand" / "logo.png").read_bytes()).decode()


# ---------- trasversale: siti che si chiudono subito ----------

VCSS += """
.netcard { width: 360px; background: rgba(8,14,32,.94); border: 1.5px solid rgba(255,92,122,.5); border-radius: 18px; padding: 18px 22px; font-family: 'Martian Mono', monospace; font-size: 17px; color: #E8F0FF; display: flex; flex-direction: column; gap: 12px; }
.netcard .nt { color: #FF7A93; font-size: 14px; letter-spacing: .12em; text-transform: uppercase; }
.netcard .nr { display: flex; justify-content: space-between; gap: 12px; } .netcard .nr b { color: #FF7A93; font-weight: 500; }
.loadbar { height: 4px; background: #e5e7eb; } .loadbar i { display: block; height: 100%; width: 28%; background: #2563eb; }
.halfimg { margin: 0 12px; border-radius: 14px; height: 170px; overflow: hidden; position: relative; background: repeating-linear-gradient(45deg, #eef0f3 0 12px, #e5e7eb 12px 24px); }
.halfimg i { position: absolute; left: 0; right: 0; top: 0; height: 38%; background: linear-gradient(135deg, #1e3a8a, #3b82f6); display: block; filter: blur(1px); }
.sk { margin: 10px 18px; height: 34px; border-radius: 10px; background: #f1f5f9; }
.warnpop { position: absolute; left: 22px; top: 70px; width: 470px; background: #fff; border-radius: 14px; box-shadow: 0 16px 40px rgba(0,0,0,.28); padding: 20px 22px; font-size: 19px; color: #1f2937; z-index: 5; display: flex; flex-direction: column; gap: 8px; border: 1px solid #e5e7eb; }
.warnpop b { display: flex; align-items: center; gap: 10px; font-size: 21px; color: #b91c1c; }
.cform { padding: 64px 30px 30px; display: flex; flex-direction: column; gap: 12px; }
.cform .l { font-size: 16px; font-weight: 600; color: #374151; } .cform .i { height: 44px; border: 1.5px solid #e2e8f0; border-radius: 10px; }
.cform .s { margin-top: 6px; height: 50px; border-radius: 12px; background: #2563eb; color: #fff; font-weight: 600; font-size: 18px; display: flex; align-items: center; justify-content: center; }
.goodurl { display: flex; align-items: center; gap: 14px; background: #fff; border-radius: 999px; padding: 18px 30px; font-size: 26px; color: #111827; box-shadow: 0 20px 50px rgba(0,0,0,.45), 0 0 0 1.5px rgba(232,240,255,.14); }
.popwrap { position: absolute; inset: 0; z-index: 4; }
.popdim { position: absolute; inset: 0; background: rgba(15,23,42,.45); }
.appban { position: absolute; left: 0; right: 0; top: 0; padding: 46px 14px 12px; background: #fff; display: flex; align-items: center; gap: 10px; font-size: 12.5px; box-shadow: 0 4px 12px rgba(0,0,0,.15); }
.appban i { width: 30px; height: 30px; border-radius: 8px; background: linear-gradient(135deg, #f97316, #ef4444); display: block; flex: none; }
.appban b { flex: 1; } .appban span { background: #2563eb; color: #fff; padding: 6px 10px; border-radius: 8px; font-weight: 600; }
.modal { position: absolute; left: 20px; right: 20px; top: 175px; background: #fff; border-radius: 18px; padding: 20px 18px; text-align: center; display: flex; flex-direction: column; gap: 10px; box-shadow: 0 20px 40px rgba(0,0,0,.3); }
.modal .x { position: absolute; right: 12px; top: 8px; font-size: 20px; color: #9ca3af; }
.modal b { font-size: 19px; letter-spacing: -0.01em; } .modal p { font-size: 12.5px; color: #6b7280; }
.modal .i { height: 36px; border: 1.5px solid #e5e7eb; border-radius: 10px; } .modal .s { height: 38px; border-radius: 10px; background: #111827; color: #fff; font-size: 13px; font-weight: 600; display: flex; align-items: center; justify-content: center; }
.cookie { position: absolute; left: 0; right: 0; bottom: 0; background: #fff; padding: 16px 14px 22px; font-size: 12px; color: #374151; display: flex; flex-direction: column; gap: 10px; box-shadow: 0 -6px 18px rgba(0,0,0,.18); }
.cookie b { font-size: 14px; color: #111827; } .cookie .cb { display: flex; gap: 8px; } .cookie .cb span { flex: 1; text-align: center; padding: 10px 0; border-radius: 10px; background: #f3f4f6; font-weight: 600; } .cookie .cb span.on { background: #16a34a; color: #fff; }
.chatb { position: absolute; right: 12px; bottom: 150px; background: #2563eb; color: #fff; font-size: 12px; font-weight: 600; padding: 10px 12px; border-radius: 14px 14px 4px 14px; box-shadow: 0 6px 16px rgba(0,0,0,.25); }
.news { margin: 8px 12px; border: 1.5px solid #eef0f3; border-radius: 14px; overflow: hidden; }
.news .ni { height: 90px; background: linear-gradient(135deg, #b91c1c, #f59e0b); position: relative; }
.news .ni.fb { background: linear-gradient(135deg, #64748b, #94a3b8); }
.news .nt2 { padding: 10px 12px; font-size: 14px; font-weight: 700; } .news .nd { padding: 0 12px 10px; font-size: 12px; color: #e11d48; font-weight: 700; }
.oldfoot { position: absolute; left: 0; right: 0; bottom: 0; background: #1f2937; color: #9ca3af; font-size: 12px; padding: 16px 16px 22px; text-align: center; line-height: 1.5; }
.oldfoot b { color: #fca5a5; }
.counter { position: absolute; right: 18px; bottom: 76px; font-size: 11px; color: #6b7280; background: #fff; border: 1px solid #e5e7eb; border-radius: 6px; padding: 4px 8px; font-family: 'Martian Mono', monospace; }
"""


def old_site(name="La tua azienda"):
    return (site_header(name) + '<div class="hero" style="height:150px;background:linear-gradient(135deg,#9ca3af,#6b7280)"><span>Benvenuti nel nostro sito</span></div>'
            + lines([94, 86, 92, 78, 90, 66, 88, 74]))


def v_cover_reel():
    inner = old_site() + '<div class="news"><div class="nt2">Auguri di buone feste!</div><div class="nd">20 dicembre 2019</div></div>'
    inner += '<div class="overlay" style="background:rgba(255,255,255,.55)"><div class="spinner"></div>Caricamento…</div>'
    return (f'<div style="position:relative">{phone(inner, 320, 600)}'
            + chip("Lento", "bad", "left:-200px; top:120px", True)
            + chip("Non sicuro", "bad", "right:-230px; top:270px", True)
            + chip("Fermo al 2019", "bad", "left:-280px; top:420px", True) + '</div>')


def v_lento_reel():
    inner = ('<div class="sb"></div><div class="loadbar"><i></i></div>' + site_header("La tua azienda").replace('<div class="sb"></div>', '')
             + '<div class="halfimg"><i></i></div><div class="sk"></div><div class="sk" style="width:70%"></div>' + lines([90, 80, 86, 60]))
    card = ('<div class="netcard float" style="left:-330px; top:290px"><div class="nt">Sto caricando…</div>'
            '<div class="nr"><span>foto-home.jpg</span><b>8,4 MB</b></div><div class="nr"><span>video-intro.mp4</span><b>24 MB</b></div>'
            '<div class="nr"><span>plugin attivi</span><b>31</b></div></div>')
    return (f'<div style="position:relative; left:130px">{phone(inner, 320, 600)}{card}'
            + chip("Torna a Google", "info", "left:-300px; top:120px", True).replace("●", "←") + '</div>')


def v_non_sicuro():
    url = f'<span class="ns">{WARN}Non sicuro</span>latuaazienda.it/contatti'
    inner = ('<div class="wnav"><b><i></i>La tua azienda</b><div class="links"><span>Servizi</span><span>Lavori</span><span>Contatti</span></div></div>'
             '<div class="cform"><div class="wh" style="margin:0">Contattaci</div><div class="l">Nome e cognome</div><div class="i"></div>'
             '<div class="l">Telefono</div><div class="i"></div><div class="s">Invia richiesta</div></div>'
             f'<div class="warnpop"><b>{WARN}La connessione non è sicura</b>Non inserire dati personali in questo sito.</div>')
    good = f'<div class="goodurl">{LOCK.replace("#6b7280", "#059669")}latuaazienda.it/contatti</div>'
    return ('<div style="display:flex; flex-direction:column; align-items:center; gap:40px">'
            f'<div style="position:relative">{win("", inner, 860, url_html=url)}</div>'
            f'<div style="display:flex; align-items:center; gap:22px">{good}' + chip("Con HTTPS, sì", "good") + '</div></div>')


def v_popup():
    under = old_site() + lines([80, 70, 90])
    pops = ('<div class="popwrap"><div class="popdim"></div>'
            '<div class="appban"><i></i><b>Scarica la nostra app!</b><span>Apri</span></div>'
            '<div class="modal"><span class="x">×</span><b>Iscriviti alla newsletter</b><p>Ricevi tutte le nostre novità</p><div class="i"></div><div class="s">Iscriviti</div></div>'
            '<div class="chatb">Ciao! Serve aiuto?</div>'
            '<div class="cookie"><b>Questo sito usa i cookie</b>Usiamo cookie tecnici e di terze parti per…<div class="cb"><span>Personalizza</span><span class="on">Accetta</span></div></div></div>')
    return (f'<div style="position:relative">{phone(under + pops, 320, 600)}'
            + chip("4 finestre prima di leggere", "bad", "left:-330px; top:108px", True) + '</div>')


def v_abbandonato():
    inner = (site_header("La tua azienda") + '<div class="mtitle">Ultime notizie</div>'
             '<div class="news"><div class="ni"></div><div class="nt2">Auguri di buone feste!</div><div class="nd">20 dicembre 2019</div></div>'
             '<div class="news"><div class="ni fb"></div><div class="nt2">Siamo anche su Facebook</div><div class="nd">3 marzo 2017</div></div>'
             '<div class="oldfoot">© 2016 La tua azienda · Tutti i diritti riservati<br><b>Sito ottimizzato per Internet Explorer</b></div>')
    return (f'<div style="position:relative">{phone(inner, 320, 600)}'
            + chip("Ultima notizia: 2019", "bad", "right:-280px; top:170px", True)
            + chip("Sei ancora aperto?", "info", "left:-270px; top:312px", True).replace("●", "?") + '</div>')


def v_cta_reel():
    return checklist([("ok", "Si apre subito, anche da telefono"), ("ok", "Lucchetto HTTPS"), ("ok", "Niente popup inutili"), ("ok", "Notizie e lavori aggiornati")])



# ---------- impiantisti: le domande che ti fanno sempre ----------

VCSS += """
.wa-h { background: #0f766e; color: #fff; padding: 50px 16px 12px; font-size: 19px; font-weight: 700; display: flex; justify-content: space-between; align-items: center; }
.wa-h small { font-size: 12px; font-weight: 600; background: rgba(255,255,255,.2); padding: 4px 9px; border-radius: 999px; }
.wa-row { display: flex; gap: 11px; padding: 11px 14px; border-bottom: 1px solid #f1f5f9; align-items: center; }
.wa-row .av3 { width: 40px; height: 40px; border-radius: 50%; flex: none; display: flex; align-items: center; justify-content: center; color: #fff; font-weight: 700; font-size: 14px; }
.wa-row .wc { flex: 1; min-width: 0; }
.wa-row .wc b { display: block; font-size: 14px; color: #0f172a; }
.wa-row .wc span { display: block; font-size: 13px; color: #374151; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; margin-top: 2px; }
.wa-row .wm2 { display: flex; flex-direction: column; align-items: flex-end; gap: 6px; font-size: 11px; color: #16a34a; font-weight: 600; }
.wa-row .wm2 i { font-style: normal; background: #16a34a; color: #fff; border-radius: 999px; min-width: 20px; height: 20px; display: flex; align-items: center; justify-content: center; font-size: 11px; padding: 0 6px; }
.fq-sub { padding: 0 18px 8px; font-size: 13.5px; color: #4b5563; }
.fct { display: flex; gap: 12px; align-items: center; margin: 0 14px 8px; padding: 10px 12px; border-radius: 14px; background: #f8fafc; border: 1px solid #eef2f6; }
.fct .fi { width: 38px; height: 38px; border-radius: 10px; background: #e0f2fe; display: flex; align-items: center; justify-content: center; flex: none; }
.fct b { display: block; font-size: 14.5px; color: #0f172a; } .fct small { display: block; font-size: 12px; color: #6b7280; margin-top: 1px; }
.excard { margin: 6px 14px 0; border-radius: 14px; overflow: hidden; border: 1.5px solid #bae6fd; display: flex; align-items: center; gap: 10px; background: #f0f9ff; }
.excard .ea { width: 82px; height: 66px; background: linear-gradient(#bae6fd, #e0f2fe); display: flex; align-items: center; justify-content: center; flex: none; }
.excard div b { display: block; font-size: 12.5px; color: #0f172a; } .excard div span { font-size: 11.5px; color: #0369a1; font-weight: 700; }
.bigbtn { margin: 10px 14px 0; text-align: center; padding: 13px 0; border-radius: 12px; background: #0369a1; color: #fff; font-weight: 700; font-size: 14px; }
.tl { padding: 4px 18px 0 18px; display: flex; flex-direction: column; }
.tst { display: flex; gap: 14px; position: relative; padding-bottom: 14px; }
.tst:before { content: ''; position: absolute; left: 16px; top: 34px; bottom: 0; width: 2px; background: #e2e8f0; }
.tst:last-child:before { display: none; }
.tst .tn { width: 34px; height: 34px; border-radius: 50%; flex: none; display: flex; align-items: center; justify-content: center; font-size: 14px; font-weight: 700; background: #f1f5f9; color: #64748b; border: 2px solid #e2e8f0; z-index: 1; }
.tst.done .tn { background: #10b981; border-color: #10b981; color: #fff; }
.tst.now .tn { background: #0369a1; border-color: #0369a1; color: #fff; box-shadow: 0 0 0 5px rgba(3,105,161,.18); }
.tst b { display: block; font-size: 14.5px; color: #0f172a; margin-top: 2px; } .tst small { display: block; font-size: 12px; color: #6b7280; margin-top: 2px; }
.tst.now b { color: #0369a1; }
.tst .tag2 { display: inline-block; margin-top: 5px; font-size: 10.5px; font-weight: 700; color: #0369a1; background: #e0f2fe; padding: 3px 8px; border-radius: 999px; }
.agrid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; padding: 2px 14px; }
.acard { border-radius: 14px; border: 1px solid #eef2f6; background: #f8fafc; padding: 12px; display: flex; flex-direction: column; gap: 6px; }
.acard .ai2 { width: 34px; height: 34px; border-radius: 10px; display: flex; align-items: center; justify-content: center; }
.acard b { font-size: 13.5px; line-height: 1.2; color: #0f172a; } .acard small { font-size: 11px; color: #6b7280; line-height: 1.3; }
.nextc { margin: 10px 14px 0; border-radius: 14px; background: #ecfdf5; border: 1.5px solid #a7f3d0; padding: 10px 12px; font-size: 12.5px; color: #065f46; display: flex; gap: 10px; align-items: center; }
.nextc b { display: block; font-size: 13.5px; }
.prow { display: flex; gap: 18px; align-items: center; padding: 11px 4px; border-top: 1px solid #eef0f3; }
.prow .pd { width: 46px; height: 56px; border-radius: 8px; background: #f1f5f9; border: 1.5px solid #e2e8f0; position: relative; flex: none; }
.prow .pd:before { content: ''; position: absolute; left: 9px; right: 9px; top: 12px; height: 4px; background: #cbd5e1; border-radius: 2px; box-shadow: 0 9px 0 #cbd5e1, 0 18px 0 #cbd5e1, 0 27px 0 #e2e8f0; }
.prow b { display: block; font-size: 23px; color: #0f172a; letter-spacing: -0.01em; } .prow small { display: block; font-size: 17px; color: #64748b; margin-top: 3px; }
.prow .pok { margin-left: auto; font-size: 16px; font-weight: 700; color: #047857; background: #ecfdf5; border: 1.5px solid #a7f3d0; padding: 8px 14px; border-radius: 999px; white-space: nowrap; }
.pbox { margin-top: 10px; border-radius: 16px; background: #0369a1; color: #fff; padding: 18px 22px; display: flex; justify-content: space-between; align-items: center; font-size: 22px; font-weight: 600; }
.pbox span { background: #fff; color: #0369a1; padding: 10px 18px; border-radius: 10px; font-size: 18px; }
.faq { margin: 0 14px; border-top: 1px solid #eef0f3; }
.faq .q { display: flex; justify-content: space-between; align-items: center; padding: 12px 2px; border-bottom: 1px solid #eef0f3; font-size: 14px; font-weight: 600; color: #0f172a; }
.faq .q i { font-style: normal; color: #0369a1; font-size: 18px; font-weight: 500; }
.faq .a { padding: 2px 2px 12px; border-bottom: 1px solid #eef0f3; font-size: 12.5px; color: #4b5563; line-height: 1.45; }
.faq .q.on { border-bottom: 0; color: #0369a1; }
"""

ICO = {
    "bolt": '<svg width="20" height="20" viewBox="0 0 24 24" fill="#0369a1"><path d="M13 2L4 14h7l-1 8 9-12h-7z"/></svg>',
    "home": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#0369a1" stroke-width="2.4" stroke-linejoin="round"><path d="M3 11l9-7 9 7v9H3z"/><path d="M10 20v-5h4v5"/></svg>',
    "batt": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#0369a1" stroke-width="2.4"><rect x="3" y="7" width="16" height="10" rx="2"/><path d="M21 10v4"/><rect x="5.5" y="9.5" width="7" height="5" fill="#0369a1" stroke="none"/></svg>',
    "doc": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#0369a1" stroke-width="2.4" stroke-linejoin="round"><path d="M6 2h8l4 4v16H6z"/><path d="M9 12h6M9 16h6"/></svg>',
    "cal": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#0f766e" stroke-width="2.4"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
    "alert": '<svg width="20" height="20" viewBox="0 0 24 24" fill="#dc2626"><path d="M12 2L1 21h22z"/><rect x="11" y="9" width="2" height="6" fill="#fff"/><rect x="11" y="17" width="2" height="2" fill="#fff"/></svg>',
    "chart": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#7c3aed" stroke-width="2.4"><path d="M3 20h18"/><path d="M6 16l4-5 3 3 5-7"/></svg>',
    "shield": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round"><path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></svg>',
}


def v_cover_domande():
    chats = [("MB", "#0ea5e9", "Marco B.", "Quanto costa un impianto da 6 kW?", "08:12", 2),
             ("GR", "#f59e0b", "Giulia R.", "In quanto tempo lo installate?", "09:40", 1),
             ("ST", "#8b5cf6", "Studio T.", "Fate anche la manutenzione?", "10:05", 3),
             ("PV", "#ef4444", "Paolo V.", "Le pratiche le seguite voi?", "11:18", 1),
             ("AC", "#10b981", "Anna C.", "Quanto costa una pompa di calore?", "12:30", 2),
             ("LF", "#64748b", "Luca F.", "Il sopralluogo si paga?", "13:02", 1),
             ("RS", "#ec4899", "Rita S.", "Quanto ci vuole per le pratiche?", "ieri", 1),
             ("DM", "#0891b2", "Davide M.", "Ma quanto costa più o meno?", "ieri", 2)]
    rows = "".join(f'<div class="wa-row"><span class="av3" style="background:{c}">{i}</span><div class="wc"><b>{n}</b><span>{m}</span></div>'
                   f'<div class="wm2">{t}<i>{u}</i></div></div>' for i, c, n, m, t, u in chats)
    inner = f'<div class="wa-h">Messaggi<small>13 non letti</small></div>{rows}'
    return (f'<div style="position:relative">{phone(inner, 340, 640)}'
            + chip("Sempre le stesse domande", "bad", "left:-360px; top:150px", True)
            + chip("Mentre sei sul tetto", "bad", "right:-300px; top:420px", True) + '</div>')


def v_prezzo():
    facts = [("bolt", "Potenza", "quanti kW ti servono davvero"), ("home", "Tetto", "tegole, lamiera o tetto piano"),
             ("batt", "Accumulo", "con o senza batteria"), ("doc", "Pratiche", "connessione e detrazioni")]
    rows = "".join(f'<div class="fct"><span class="fi">{ICO[k]}</span><div><b>{a}</b><small>{b}</small></div></div>' for k, a, b in facts)
    inner = (imp_header() + '<div class="mtitle" style="font-size:19px;line-height:1.15">Quanto costa un impianto fotovoltaico?</div>'
             '<div class="fq-sub">Dipende da quattro cose:</div>' + rows
             + f'<div class="excard"><span class="ea">{panels_svg(70, 52)}</span><div><b>Un lavoro simile al tuo</b><span>Villetta a Legnano, 6 kW →</span></div></div>'
             '<div class="bigbtn">Chiedi la tua stima</div>')
    return (f'<div style="position:relative">{phone(inner, 320, 600)}'
            + chip("Arriva già informato", "good", "right:-320px; top:200px", True) + '</div>')


def v_tempi():
    steps = [("done", "Sopralluogo", "Vediamo tetto, quadro e consumi", ""), ("done", "Preventivo scritto", "Voce per voce, da firmare online", ""),
             ("now", "Pratiche", "Ce ne occupiamo noi", "In corso"), ("", "Installazione", "Squadra nostra, cantiere pulito", ""),
             ("", "Collaudo e attivazione", "Ti spieghiamo come leggere l'app", "")]
    html = "".join(f'<div class="tst {k}"><span class="tn">{"✓" if k == "done" else i + 1}</span><div><b>{a}</b><small>{b}</small>'
                   + (f'<span class="tag2">{t}</span>' if t else "") + '</div></div>' for i, (k, a, b, t) in enumerate(steps))
    inner = imp_header() + '<div class="mtitle" style="font-size:20px">Come lavoriamo</div><div class="fq-sub">Dal primo sopralluogo all\'impianto acceso</div>' + f'<div class="tl">{html}</div>'
    return (f'<div style="position:relative">{phone(inner, 320, 600)}'
            + chip("Sa cosa aspettarsi", "good", "left:-320px; top:250px", True) + '</div>')


def v_assistenza():
    cards = [("cal", "#ccfbf1", "Manutenzione programmata", "Ti ricordiamo noi il controllo"), ("alert", "#fee2e2", "Pronto intervento", "Guasti e blocchi impianto"),
             ("chart", "#ede9fe", "Controllo da remoto", "Vediamo la produzione dall'app"), ("shield", "#fef3c7", "Garanzia e ricambi", "Pensiamo noi al produttore")]
    grid = "".join(f'<div class="acard"><span class="ai2" style="background:{bg}">{ICO[k]}</span><b>{a}</b><small>{b}</small></div>' for k, bg, a, b in cards)
    inner = (imp_header() + '<div class="mtitle" style="font-size:20px">Assistenza</div><div class="fq-sub">Dopo l\'installazione non sparisci</div>'
             f'<div class="agrid">{grid}</div>'
             '<div class="nextc">' + ICO["cal"] + '<div><b>Prossimo controllo: marzo</b>Ti scriviamo noi qualche giorno prima</div></div>'
             '<div class="bigbtn" style="background:#0f766e">Prenota un controllo</div>')
    return (f'<div style="position:relative">{phone(inner, 320, 600)}'
            + chip("Un cliente per anni", "good", "right:-300px; top:230px", True) + '</div>')


def v_pratiche():
    rows = [("Dichiarazione di conformità", "Rilasciata a fine lavori"), ("Pratica di connessione alla rete", "Con il distributore di energia"),
            ("Detrazioni fiscali", "Documenti pronti per il CAF o il commercialista"), ("Comunicazioni al Comune", "Quando servono, le prepariamo noi")]
    body = "".join(f'<div class="prow"><span class="pd"></span><div><b>{a}</b><small>{b}</small></div><span class="pok">✓ Ci pensiamo noi</span></div>' for a, b in rows)
    nav = ('<div class="wnav"><b><i style="background:linear-gradient(135deg,#0369a1,#0ea5e9)"></i>La tua azienda impianti</b>'
           '<div class="links"><span>Servizi</span><span>Lavori</span><span style="color:#0369a1;font-weight:700">Pratiche</span><span>Contatti</span></div></div>')
    inner = (nav + '<div class="wbody" style="padding-top:16px"><div class="wh" style="margin-top:0">Le pratiche le seguiamo noi</div>' + body
             + '<div class="pbox">Tu firmi, al resto pensiamo noi.<span>Chiedi un preventivo</span></div></div>')
    return (f'<div style="position:relative">{win("latuaaziendaimpianti.it/pratiche", inner)}'
            + chip("Una preoccupazione in meno", "good", "right:-16px; top:-28px", True) + '</div>')


def v_cta_faq():
    qs = ["Quanto ci vuole?", "Fate la manutenzione?", "Pensate voi alle pratiche?", "Il sopralluogo si paga?", "In che zone lavorate?"]
    faq = ('<div class="faq"><div class="q on">Quanto costa un impianto?<i>−</i></div>'
           '<div class="a">Dipende da potenza, tetto e accumulo. Qui sotto trovi tre lavori simili con quello che abbiamo installato.</div>'
           + "".join(f'<div class="q">{q}<i>+</i></div>' for q in qs) + '</div>')
    inner = imp_header() + '<div class="mtitle" style="font-size:20px">Domande frequenti</div>' + faq + '<div class="bigbtn">Non trovi la risposta? Scrivici</div>'
    return f'<div style="position:relative">{phone(inner, 320, 620)}</div>'


# ---------- AI: miti da sfatare ----------

VCSS += """
.gc-h { padding: 48px 14px 10px; background: #f8fafc; display: flex; gap: 10px; align-items: center; border-bottom: 1px solid #e5e7eb; }
.gc-h .gi { width: 36px; height: 36px; border-radius: 50%; background: linear-gradient(135deg, #64748b, #94a3b8); flex: none; display: flex; align-items: center; justify-content: center; color: #fff; font-weight: 700; font-size: 13px; }
.gc-h b { font-size: 15px; display: block; } .gc-h small { font-size: 11.5px; color: #6b7280; }
.gc { padding: 12px 12px; background: #ece5dd; height: 100%; display: flex; flex-direction: column; gap: 9px; }
.gb { max-width: 86%; background: #fff; border-radius: 4px 14px 14px 14px; padding: 8px 11px 7px; font-size: 13.5px; line-height: 1.32; box-shadow: 0 1px 1px rgba(0,0,0,.08); position: relative; color: #111827; }
.gb .nm { display: block; font-size: 11.5px; font-weight: 700; margin-bottom: 2px; }
.gb .tt { display: block; text-align: right; font-size: 10px; color: #9ca3af; margin-top: 2px; }
.gb.me { align-self: flex-end; background: #dcf8c6; border-radius: 14px 4px 14px 14px; }
.gb .myth { position: absolute; right: -12px; top: -9px; background: #e11d48; color: #fff; font-size: 10px; font-weight: 800; letter-spacing: .08em; padding: 3px 7px; border-radius: 6px; transform: rotate(6deg); }
.gpt { padding: 14px; background: #f7f7f8; height: 100%; display: flex; flex-direction: column; gap: 12px; }
.gpt .u { align-self: flex-end; background: #e5e7eb; border-radius: 16px; padding: 10px 13px; font-size: 13.5px; max-width: 80%; }
.gpt .r { display: flex; gap: 10px; } .gpt .r .ra { width: 28px; height: 28px; border-radius: 50%; background: #9ca3af; flex: none; }
.gpt .r .rl { flex: 1; display: flex; flex-direction: column; gap: 7px; padding-top: 4px; } .gpt .r .rl i { display: block; height: 8px; border-radius: 4px; background: #d1d5db; }
.gpt .inp2 { margin-top: auto; border: 1.5px solid #d1d5db; border-radius: 14px; padding: 12px; font-size: 13px; color: #9ca3af; background: #fff; }
.notif { margin: 14px 16px 0; border-radius: 14px; background: #0f172a; color: #e2e8f0; padding: 11px 13px; font-size: 12.5px; display: flex; gap: 10px; align-items: flex-start; box-shadow: 0 8px 20px rgba(0,0,0,.18); }
.notif .ni2 { width: 28px; height: 28px; border-radius: 8px; background: linear-gradient(135deg, #1BC0C9, #0A6CF0); flex: none; }
.notif b { display: block; color: #fff; font-size: 13px; }
.hub { position: relative; width: 900px; height: 590px; }
.hub svg.lk { position: absolute; inset: 0; }
.hub .core { position: absolute; left: 50%; top: 50%; width: 190px; height: 190px; margin: -95px 0 0 -95px; border-radius: 50%; background: radial-gradient(circle at 35% 30%, rgba(95,217,140,.35), rgba(10,108,240,.25)), #081430; border: 2px solid rgba(0,229,255,.6); box-shadow: 0 0 90px rgba(0,229,255,.25); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px; z-index: 2; }
.hub .core img { height: 54px; } .hub .core span { font-family: 'Martian Mono', monospace; font-size: 13px; letter-spacing: .14em; text-transform: uppercase; color: #7DEBFF; }
.app { position: absolute; width: 280px; background: #fff; border-radius: 18px; overflow: hidden; color: #111827; box-shadow: 0 24px 60px rgba(0,0,0,.5), 0 0 0 1.5px rgba(232,240,255,.14); font-size: 13px; z-index: 2; }
.app .ah { padding: 10px 14px; font-weight: 700; font-size: 14px; color: #fff; display: flex; justify-content: space-between; align-items: center; }
.app .ah span { font-weight: 500; font-size: 11.5px; opacity: .8; }
.app .ar { display: flex; justify-content: space-between; padding: 8px 14px; border-bottom: 1px solid #f1f5f9; } .app .ar span { color: #6b7280; }
.app .ar.new { background: #ecfdf5; font-weight: 700; box-shadow: inset 3px 0 0 #10b981; }
.app .fl { display: flex; gap: 10px; align-items: center; padding: 8px 14px; border-bottom: 1px solid #f1f5f9; }
.app .fl i { width: 22px; height: 26px; border-radius: 4px; background: #dc2626; display: block; flex: none; }
.tasks { width: 860px; background: #fff; border-radius: 26px; overflow: hidden; color: #111827; box-shadow: 0 40px 90px rgba(0,0,0,.55), 0 0 0 1.5px rgba(232,240,255,.14); position: relative; }
.tasks .th { padding: 24px 30px; background: #f8fafc; border-bottom: 1px solid #e5e7eb; display: flex; justify-content: space-between; align-items: center; }
.tasks .th small { display: block; font-family: 'Martian Mono', monospace; font-size: 13px; letter-spacing: .1em; text-transform: uppercase; color: #64748b; margin-bottom: 6px; }
.tasks .th b { font-size: 28px; letter-spacing: -0.02em; }
.tasks .ppl { display: flex; } .tasks .ppl i { width: 40px; height: 40px; border-radius: 50%; border: 3px solid #f8fafc; margin-left: -10px; display: block; }
.trow { display: grid; grid-template-columns: 1fr 170px 210px; gap: 14px; align-items: center; padding: 18px 30px; border-bottom: 1px solid #f1f5f9; font-size: 21px; }
.trow:last-child { border-bottom: 0; }
.trow .fr { color: #64748b; font-size: 18px; }
.trow .tg { justify-self: start; font-size: 16px; font-weight: 700; padding: 8px 13px; border-radius: 999px; white-space: nowrap; }
.trow .tg.a { background: #ecfdf5; color: #047857; border: 1.5px solid #a7f3d0; } .trow .tg.h { background: #f1f5f9; color: #475569; border: 1.5px solid #e2e8f0; }
.tapr { position: absolute; width: 74px; height: 74px; border-radius: 50%; border: 4px solid rgba(0,229,255,.95); box-shadow: 0 0 0 14px rgba(0,229,255,.18); z-index: 8; }
"""


def v_cover_miti():
    msgs = [("Sara", "#0f766e", "Ho visto un post sull'AI che legge i DDT da sola", "09:02", ""),
            ("Marco", "#b45309", "Ma è solo una chat, a noi non serve", "09:03", "MITO"),
            ("Paolo", "#7c3aed", "E poi dovremmo cambiare tutto il gestionale", "09:03", "MITO"),
            ("Marco", "#b45309", "Roba da multinazionali", "09:04", "MITO"),
            ("Sara", "#0f766e", "E se sbaglia un codice? Chi se ne accorge?", "09:05", "MITO")]
    bubbles = "".join(f'<div class="gb"><span class="nm" style="color:{c}">{n}</span>{t}<span class="tt">{h}</span>'
                      + (f'<span class="myth">{m}</span>' if m else "") + '</div>' for n, c, t, h, m in msgs)
    bubbles += '<div class="gb me">Ne parliamo lunedì in riunione<span class="tt">09:06 ✓✓</span></div>'
    inner = f'<div class="gc-h"><span class="gi">UF</span><div><b>Ufficio</b><small>Sara, Marco, Paolo, tu</small></div></div><div class="gc">{bubbles}</div>'
    return (f'<div style="position:relative">{phone(inner, 340, 620)}'
            + chip("4 miti da sfatare", "info", "left:-320px; top:250px", True).replace("●", "!") + '</div>')


def v_mito_chat():
    prima = ('<div class="pcard dim"><div class="wd-bar" style="background:#6b7280">Assistente AI · chat</div><div class="gpt">'
             '<div class="u">Scrivimi una mail di auguri per i clienti</div>'
             '<div class="r"><span class="ra"></span><div class="rl"><i style="width:92%"></i><i style="width:80%"></i><i style="width:88%"></i><i style="width:56%"></i></div></div>'
             '<div class="u">E adesso inserisci gli ordini nel gestionale</div>'
             '<div class="r"><span class="ra"></span><div class="rl"><i style="width:70%"></i><i style="width:40%"></i></div></div>'
             '<div class="inp2">Scrivi un messaggio…</div></div></div>')
    dopo = ('<div class="pcard"><div class="mini"><div class="t">Mail da Cliente Srl <span>● 08:41</span></div>'
            '<div class="kv"><span>Oggetto</span>Ordine n. 412</div><div class="kv"><span>Allegato</span>ordine_412.pdf</div></div>'
            '<div class="ainode"><b>AI</b></div>'
            '<div class="gest"><div class="gt">Gestionale · Ordini <span>dicembre</span></div>'
            '<div class="gr h"><span>N.</span><span>Cliente</span><span>Articolo</span><span>Q.tà</span></div>'
            '<div class="gr"><span>411</span><span>Beta Srl</span><span>ART-4480</span><span>250</span></div>'
            '<div class="gr new"><span>412</span><span>Cliente Srl</span><span>ART-4471</span><span>600</span></div></div>'
            '<div class="notif"><span class="ni2"></span><div><b>Ordine 412 inserito</b>Consegna richiesta: 18/12. Da confermare.</div></div></div>')
    return ('<div class="pair">'
            f'<div class="col">{chip("Mito: solo una chat", "bad")}{prima}</div>'
            f'<div class="col">{chip("Realtà: lavora per te", "good")}{dopo}</div></div>')


def v_mito_gestionale():
    logo = f'<img src="data:image/png;base64,{_logo_b64()}">'
    lines_svg = ('<svg class="lk" viewBox="0 0 900 590"><defs><linearGradient id="hl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5FD98C"/><stop offset="1" stop-color="#0A6CF0"/></linearGradient></defs>'
                 + "".join(f'<path d="M450 295 L{x} {y}" stroke="url(#hl)" stroke-width="4" stroke-dasharray="10 9" fill="none"/>' for x, y in [(160, 110), (740, 110), (160, 480), (740, 480)])
                 + '</svg>')
    gest = ('<div class="app" style="left:0; top:0"><div class="ah" style="background:#0f172a">Il tuo gestionale<span>quello di sempre</span></div>'
            '<div class="ar"><span>Ordine 411</span>Beta Srl</div><div class="ar new"><span>Ordine 412</span>Cliente Srl</div><div class="ar"><span>Ordine 413</span>Gamma Spa</div></div>')
    xl = ('<div class="app" style="right:0; top:0"><div class="ah" style="background:#217346">Foglio Excel<span>listino_2026.xlsx</span></div>'
          '<div class="ar"><span>ART-4471</span>€ 4,20</div><div class="ar"><span>ART-4480</span>€ 7,85</div><div class="ar new"><span>ART-4502</span>aggiornato</div></div>')
    mail = ('<div class="app" style="left:0; bottom:0"><div class="ah" style="background:#2563eb">Posta<span>ufficio@</span></div>'
            '<div class="ar"><span>Cliente Srl</span>Ordine n. 412</div><div class="ar"><span>Fornitore Spa</span>Fattura 1184</div><div class="ar"><span>Beta Srl</span>Conferma</div></div>')
    folder = ('<div class="app" style="right:0; bottom:0"><div class="ah" style="background:#b45309">Cartella condivisa<span>Documenti</span></div>'
              '<div class="fl"><i></i>DDT_2417.pdf</div><div class="fl"><i></i>fattura_1184.pdf</div><div class="fl"><i></i>ordine_412.pdf</div></div>')
    return (f'<div style="position:relative"><div class="hub">{lines_svg}{gest}{xl}{mail}{folder}'
            f'<div class="core">{logo}<span>Su misura</span></div></div>'
            + chip("Niente da reimparare", "good", "left:50%; transform:translateX(-50%); top:392px", True) + '</div>')


def v_mito_grandi():
    rows = [("Ricopiare i DDT nel gestionale", "ogni giorno", "a"), ("Rispondere alle solite mail", "ogni giorno", "a"),
            ("Preparare il report vendite", "ogni lunedì", "a"), ("Sollecitare i pagamenti", "ogni mese", "a"),
            ("Chiamare i clienti importanti", "quando serve", "h")]
    body = "".join(f'<div class="trow"><span>{a}</span><span class="fr">{b}</span><span class="tg {k}">{"Automatizzabile" if k == "a" else "Resta a te"}</span></div>' for a, b, k in rows)
    ppl = '<div class="ppl"><i style="background:#0ea5e9"></i><i style="background:#f59e0b"></i><i style="background:#10b981"></i></div>'
    return (f'<div style="position:relative"><div class="tasks"><div class="th"><div><small>Ufficio di 3 persone</small><b>Lavori che tornano ogni settimana</b></div></div>{body}</div>'
            + chip("Si parte da uno", "good", "right:-16px; top:-28px", True) + '</div>')


def v_mito_errori():
    bot = '<svg width="18" height="18" viewBox="0 0 24 24" fill="#fff"><rect x="4" y="7" width="16" height="12" rx="4"/><circle cx="9" cy="13" r="1.8" fill="#0A6CF0"/><circle cx="15" cy="13" r="1.8" fill="#0A6CF0"/><rect x="11" y="3" width="2" height="4"/></svg>'
    chat = (f'<div class="chat-h"><span class="bot">{bot}</span><div><b>Assistente ufficio</b><small>● attivo</small></div></div><div class="chat">'
            '<div class="bub"><div class="bt">Ho letto la fattura n. 1184</div>'
            '<div class="kv2"><span>Fornitore:</span> Fornitore Spa</div><div class="kv2"><span>Importo:</span> € 1.240,00</div>'
            '<div class="kv2"><span>Scadenza:</span> 31/12/2026</div><div class="kv2"><span>Conto:</span> Materie prime</div>'
            '<div class="asg">La registro nel gestionale?</div><div class="acts"><span style="position:relative">Conferma<i class="tapr" style="left:50%; top:50%; margin:-37px 0 0 -37px"></i></span><span class="alt">Modifica</span></div>'
            '<span class="tm2">10:14</span></div>'
            '<div class="bub small" style="align-self:flex-end;background:#dcf8c6">Conferma<span class="tm2">10:15</span></div>'
            '<div class="bub small">Fatto: registrata e archiviata in Documenti › Fatture.<span class="tm2">10:15</span></div></div>')
    return (f'<div style="position:relative">{phone(chat, 330, 600)}'
            + chip("Decidi sempre tu", "good", "left:-300px; top:200px", True)
            + chip("Prepara il lavoro", "info", "right:-290px; top:400px", True).replace("●", "→") + '</div>')


# ---------- meccanica: area clienti ----------

VCSS += """
.mailc { display: grid; grid-template-columns: 190px 1fr; min-height: 470px; }
.mailc .side { background: #f8fafc; border-right: 1px solid #eef0f3; padding: 18px 14px; display: flex; flex-direction: column; gap: 6px; font-size: 16px; color: #475569; }
.mailc .side span { padding: 9px 12px; border-radius: 10px; display: flex; justify-content: space-between; }
.mailc .side span.on { background: #e0ecff; color: #1d4ed8; font-weight: 700; }
.mailc .side span b { font-size: 13px; background: #e11d48; color: #fff; padding: 1px 8px; border-radius: 999px; }
.ml { display: grid; grid-template-columns: 210px 1fr 70px; gap: 14px; align-items: center; padding: 15px 22px; border-bottom: 1px solid #f1f5f9; font-size: 17px; }
.ml b { font-weight: 700; color: #0f172a; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.ml span { color: #334155; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; } .ml span em2 { font-style: normal; font-weight: 700; color: #0f172a; }
.ml small { font-size: 14px; color: #94a3b8; text-align: right; }
.ml.u { background: #fff7f8; box-shadow: inset 3px 0 0 #f43f5e; } .ml.u small { color: #e11d48; font-weight: 700; }
.pnav { display: flex; justify-content: space-between; align-items: center; padding: 16px 28px; border-bottom: 1px solid #eef0f3; }
.pnav b { font-size: 20px; font-weight: 600; letter-spacing: -0.01em; color: #0f172a; display: flex; align-items: center; gap: 10px; }
.pnav b i { width: 26px; height: 26px; border-radius: 7px; background: linear-gradient(135deg, #0f3d6e, #3b82c4); display: block; }
.pnav b small { font-size: 13px; font-weight: 700; color: #0f6cbd; background: #e8f0fa; padding: 4px 10px; border-radius: 999px; }
.pnav .usr { display: flex; align-items: center; gap: 10px; font-size: 16px; color: #334155; font-weight: 600; }
.pnav .usr i { width: 34px; height: 34px; border-radius: 50%; background: linear-gradient(135deg, #f59e0b, #ef4444); display: block; }
.ptabs { display: flex; gap: 8px; padding: 14px 28px 0; border-bottom: 1px solid #eef0f3; }
.ptabs span { padding: 10px 16px; font-size: 16px; color: #64748b; font-weight: 600; border-bottom: 3px solid transparent; }
.ptabs span.on { color: #0f3d6e; border-bottom-color: #0f3d6e; }
.otab { display: grid; grid-template-columns: 80px 1.3fr 90px 1.6fr 90px; gap: 14px; align-items: center; padding: 15px 28px; border-bottom: 1px solid #f1f5f9; font-size: 17px; }
.otab.h { font-size: 12px; color: #94a3b8; text-transform: uppercase; letter-spacing: .12em; font-family: 'Martian Mono', monospace; padding: 12px 28px; }
.otab b { font-weight: 700; color: #0f172a; } .otab .qty { color: #475569; font-family: 'Martian Mono', monospace; font-size: 14px; }
.stt { display: flex; flex-direction: column; gap: 6px; font-size: 14.5px; font-weight: 700; }
.stt .pb { height: 8px; border-radius: 6px; background: #eef2f6; overflow: hidden; } .stt .pb i { display: block; height: 100%; border-radius: 6px; }
.stt.w { color: #0369a1; } .stt.w .pb i { background: #0ea5e9; }
.stt.q { color: #7c3aed; } .stt.q .pb i { background: #8b5cf6; }
.stt.s { color: #047857; } .stt.s .pb i { background: #10b981; }
.stt.m { color: #b45309; } .stt.m .pb i { background: #f59e0b; }
.otab .dt { font-size: 15px; color: #334155; text-align: right; }
.dsearch { margin: 16px 28px 6px; display: flex; align-items: center; gap: 12px; border: 1.5px solid #e2e8f0; border-radius: 12px; padding: 11px 16px; font-size: 16px; color: #94a3b8; }
.dflt { display: flex; gap: 8px; padding: 6px 28px 10px; }
.dflt span { font-size: 14px; padding: 7px 12px; border-radius: 999px; border: 1.5px solid #e2e8f0; color: #475569; font-weight: 600; }
.dflt span.on { background: #0f3d6e; color: #fff; border-color: #0f3d6e; }
.drow { display: flex; align-items: center; gap: 16px; padding: 13px 28px; border-top: 1px solid #f1f5f9; font-size: 17px; }
.drow .ft { width: 38px; height: 46px; border-radius: 6px; color: #fff; font-size: 10.5px; font-weight: 700; display: flex; align-items: flex-end; justify-content: center; padding-bottom: 5px; flex: none; }
.drow b { display: block; font-weight: 700; color: #0f172a; } .drow small { display: block; font-size: 14px; color: #64748b; margin-top: 2px; }
.drow .dl2 { margin-left: auto; font-size: 15px; font-weight: 700; color: #0f6cbd; border: 1.5px solid #bfdbfe; background: #eff6ff; padding: 8px 14px; border-radius: 10px; white-space: nowrap; }
.rvw { display: grid; grid-template-columns: 410px 1fr; gap: 22px; padding: 22px 28px 26px; }
.dwg { border: 1.5px solid #cbd5e1; border-radius: 12px; background: #f8fbff; position: relative; overflow: hidden; }
.dwg .stamp2 { position: absolute; right: 10px; top: 10px; background: #059669; color: #fff; font-size: 12px; font-weight: 800; letter-spacing: .06em; padding: 5px 10px; border-radius: 6px; }
.rv { display: flex; gap: 14px; align-items: center; padding: 13px 14px; border-radius: 12px; border: 1.5px solid #e2e8f0; margin-bottom: 10px; }
.rv .rl2 { width: 52px; height: 52px; border-radius: 12px; display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 20px; flex: none; background: #f1f5f9; color: #94a3b8; }
.rv b { display: block; font-size: 18px; color: #0f172a; } .rv small { display: block; font-size: 14px; color: #64748b; margin-top: 2px; }
.rv.cur { border-color: #10b981; background: #ecfdf5; } .rv.cur .rl2 { background: #10b981; color: #fff; }
.rv.old b { text-decoration: line-through; color: #94a3b8; }
.rv .pill { margin-left: auto; font-size: 13px; font-weight: 700; padding: 6px 10px; border-radius: 999px; white-space: nowrap; }
.rv.cur .pill { background: #059669; color: #fff; } .rv.old .pill { background: #f1f5f9; color: #64748b; }
.upl { border: 2px dashed #93c5fd; border-radius: 12px; padding: 13px; text-align: center; font-size: 15px; font-weight: 700; color: #0f6cbd; background: #f5f9ff; }
.rord { display: grid; grid-template-columns: 1.4fr 110px 120px 150px; gap: 14px; align-items: center; padding: 12px 28px; border-bottom: 1px solid #f1f5f9; font-size: 17px; }
.rord.h { font-size: 12px; color: #94a3b8; text-transform: uppercase; letter-spacing: .12em; font-family: 'Martian Mono', monospace; padding: 12px 28px; }
.rord b { color: #0f172a; } .rord small { display: block; font-size: 14px; color: #64748b; margin-top: 2px; } .rord .qty { font-family: 'Martian Mono', monospace; font-size: 14px; color: #475569; }
.rord .rb { text-align: center; font-size: 15px; font-weight: 700; color: #fff; background: #0f3d6e; padding: 10px 0; border-radius: 10px; }
.rord.sel { background: #f5f9ff; }
.rpop { position: absolute; right: 28px; top: 104px; width: 380px; background: #fff; border-radius: 18px; padding: 16px 20px; box-shadow: 0 24px 60px rgba(15,23,42,.35), 0 0 0 1.5px #e2e8f0; display: flex; flex-direction: column; gap: 10px; z-index: 5; color: #0f172a; }
.rpop .pt3 { font-size: 20px; font-weight: 700; letter-spacing: -0.01em; } .rpop .ps { font-size: 14px; color: #64748b; margin-top: -6px; }
.rpop .f2 { display: flex; flex-direction: column; gap: 5px; } .rpop .f2 small { font-size: 13px; font-weight: 700; color: #334155; }
.rpop .f2 div { border: 1.5px solid #e2e8f0; border-radius: 10px; padding: 10px 12px; font-size: 16px; }
.rpop .f2 div.pre { border-color: #93c5fd; background: #f5f9ff; }
.rpop .go2 { text-align: center; padding: 13px; border-radius: 12px; background: #059669; color: #fff; font-weight: 700; font-size: 16px; }
"""


def portal(path, tab, inner):
    tabs = "".join(f'<span class="{"on" if t == tab else ""}">{t}</span>' for t in ("Ordini", "Documenti", "Disegni", "Riordina"))
    nav = ('<div class="pnav"><b><i></i>La tua officina <small>Area clienti</small></b><div class="usr"><i></i>Cliente Srl</div></div>'
           f'<div class="ptabs">{tabs}</div>')
    return win(f"clienti.latuaofficina.it/{path}", nav + inner)


def v_cover_ordine():
    mails = [("Cliente Srl", "<em2>Sollecito ordine 4471</em2>: quando spedite?", "08:14", "u"),
             ("Meccanica Beta", "Mi rimandate il certificato 3.1 del lotto 22?", "08:52", ""),
             ("Cliente Srl", "<em2>Re: Sollecito ordine 4471</em2>", "09:30", "u"),
             ("Oleodinamica Gamma", "Il disegno rev. C l'avete ricevuto?", "10:05", ""),
             ("Ufficio acquisti Delta", "Ci mandate di nuovo il DDT di marzo?", "10:47", ""),
             ("Cliente Srl", "<em2>Vi ho chiamato, richiamatemi</em2>", "11:20", "u"),
             ("Meccanica Beta", "A che punto è l'ordine 4480?", "11:58", "")]
    rows = "".join(f'<div class="ml {k}"><b>{a}</b><span>{b}</span><small>{t}</small></div>' for a, b, t, k in mails)
    side = '<div class="side"><span class="on">In arrivo <b>23</b></span><span>Inviati</span><span>Offerte</span><span>Ordini</span><span>Archivio</span></div>'
    inner = f'<div class="mailc">{side}<div>{rows}</div></div>'
    return (f'<div style="position:relative">{win("posta · ufficio commerciale", inner)}'
            + chip("Ogni giorno, le stesse richieste", "bad", "right:24px; bottom:-30px", True)
            + chip("3 chiamate perse", "bad", "right:24px; top:-30px", True) + '</div>')


def v_commesse():
    rows = [("4471", "Flangia Ø 120", "2.000", "w", "In lavorazione", 62, "18/12"),
            ("4480", "Albero scanalato", "500", "q", "Controllo qualità", 90, "15/12"),
            ("4466", "Boccola temprata", "1.200", "s", "Spedito · DDT 2417", 100, "11/12"),
            ("4490", "Perno filettato", "3.000", "m", "In attesa del materiale", 12, "08/01")]
    body = "".join(f'<div class="otab"><b>{n}</b><span>{p}</span><span class="qty">{q} pz</span>'
                   f'<div class="stt {k}">{s}<div class="pb"><i style="width:{w}%"></i></div></div><span class="dt">{d}</span></div>' for n, p, q, k, s, w, d in rows)
    inner = '<div class="otab h"><span>Ordine</span><span>Particolare</span><span>Q.tà</span><span>Stato</span><span style="text-align:right">Consegna</span></div>' + body
    return (f'<div style="position:relative">{portal("ordini", "Ordini", inner)}'
            + chip("Lo vede da solo, quando vuole", "good", "right:-16px; top:-28px", True) + '</div>')


def v_documenti_cliente():
    docs = [("#0f3d6e", "DDT", "DDT n. 2417", "Ordine 4466 · 11/12/2026"), ("#059669", "3.1", "Certificato 3.1 · C45 lotto 22", "Ordine 4466 · 10/12/2026"),
            ("#7c3aed", "PDF", "Rapporto di collaudo", "Ordine 4466 · 10/12/2026"), ("#0f3d6e", "DDT", "DDT n. 2398", "Ordine 4452 · 01/12/2026"),
            ]
    rows = "".join(f'<div class="drow"><span class="ft" style="background:{c}">{t}</span><div><b>{a}</b><small>{b}</small></div><span class="dl2">↓ Scarica</span></div>' for c, t, a, b in docs)
    inner = ('<div class="dsearch"><span class="mag" style="width:20px;height:20px;border-width:3px"></span>Cerca per ordine, lotto o codice</div>'
             '<div class="dflt"><span class="on">Tutti</span><span>DDT</span><span>Certificati 3.1</span><span>Collaudi</span><span>Fatture</span></div>' + rows)
    return (f'<div style="position:relative">{portal("documenti", "Documenti", inner)}'
            + chip("Senza chiedere a nessuno", "good", "right:-16px; top:-28px", True) + '</div>')


def svg_drawing():
    return """<svg width="410" height="300" viewBox="0 0 410 300"><g stroke="#1e3a8a" fill="none">
<rect x="8" y="8" width="394" height="284" stroke-width="1.5"/><rect x="230" y="236" width="172" height="56" stroke-width="1.2"/>
<path d="M230 254h172M230 272h172M318 254v38" stroke-width="1"/>
<circle cx="130" cy="140" r="86" stroke-width="2.4"/><circle cx="130" cy="140" r="34" stroke-width="2.4"/>
<circle cx="130" cy="140" r="62" stroke-width="1" stroke-dasharray="8 4 2 4"/>
<g stroke-width="2"><circle cx="192" cy="140" r="7"/><circle cx="68" cy="140" r="7"/><circle cx="161" cy="86.3" r="7"/><circle cx="99" cy="86.3" r="7"/><circle cx="161" cy="193.7" r="7"/><circle cx="99" cy="193.7" r="7"/></g>
<path d="M30 140h200M130 40v200" stroke-width="0.8" stroke-dasharray="10 4 2 4"/>
<path d="M44 248h172M44 242v12M216 242v12" stroke-width="1.2"/>
<rect x="282" y="58" width="40" height="164" stroke-width="2.4"/><path d="M282 106h40M282 174h40" stroke-width="1.2"/>
<path d="M262 58v164M256 58h12M256 222h12" stroke-width="1.2"/></g>
<g font-family="Martian Mono, monospace" font-size="11" fill="#1e3a8a"><text x="104" y="243">Ø 120 h7</text><text x="236" y="146" transform="rotate(-90 236 146)">22 ±0,02</text>
<text x="236" y="249">FLANGIA Ø 120 · 2.000 pz</text><text x="236" y="267">C45</text><text x="324" y="267">REV. C</text><text x="236" y="286">Cliente Srl</text><text x="324" y="286">02/12/26</text></g></svg>"""


def v_revisioni():
    revs = [("cur", "C", "Rev. C · flangia_rev_C.pdf", "Approvata il 02/12 · in produzione", "In produzione"),
            ("old", "B", "Rev. B · flangia_rev_B.pdf", "14/11 · sostituita dalla rev. C", "Superata"),
            ("old", "A", "Rev. A · flangia_rev_A.pdf", "03/10 · prima emissione", "Superata")]
    lst = "".join(f'<div class="rv {k}"><span class="rl2">{l}</span><div><b>{a}</b><small>{b}</small></div><span class="pill">{p}</span></div>' for k, l, a, b, p in revs)
    inner = (f'<div class="rvw"><div class="dwg">{svg_drawing()}<span class="stamp2">REV. C</span></div>'
             f'<div>{lst}<div class="upl">↑ Carica una nuova revisione</div></div></div>')
    return (f'<div style="position:relative">{portal("disegni/flangia-120", "Disegni", inner)}'
            + chip("Si lavora sempre sull'ultima", "good", "right:-16px; top:-28px", True) + '</div>')


def v_riordino():
    rows = [("Boccola temprata", "Ultimo ordine: 4466 · novembre", "1.200", "sel"), ("Albero scanalato", "Ultimo ordine: 4480 · ottobre", "500", ""),
            ("Perno filettato", "Ultimo ordine: 4431 · settembre", "3.000", ""), ("Flangia Ø 120", "Ultimo ordine: 4471 · dicembre", "2.000", "")]
    body = "".join(f'<div class="rord {k}"><div><b>{a}</b><small>{b}</small></div><span class="qty">{q} pz</span><span class="qty">rev. attuale</span><span class="rb">Riordina</span></div>'
                   for a, b, q, k in rows)
    pop = ('<div class="rpop"><div class="pt3">Riordina: boccola temprata</div><div class="ps">Stesso disegno, stesso materiale dell\'ordine 4466</div>'
           '<div class="f2"><small>Quantità</small><div class="pre">1.200 pz</div></div>'
           '<div class="f2"><small>Consegna desiderata</small><div class="pre">Fine febbraio</div></div>'
           '<div class="go2">Invia la richiesta</div></div>')
    inner = ('<div style="position:relative; min-height:400px"><div class="rord h"><span>Particolare</span><span>Ultima q.tà</span><span>Disegno</span><span></span></div>'
             + body + pop + '</div>')
    return (f'<div style="position:relative">{portal("riordina", "Riordina", inner)}'
            + chip("Tutto già compilato", "good", "right:-16px; top:-28px", True) + '</div>')


def v_cta_portale():
    return checklist([("ok", "Lo stato di ogni ordine"), ("ok", "DDT e certificati da scaricare"),
                      ("ok", "Disegni con tutte le revisioni"), ("ok", "Riordini in un clic")])



# ---------- comune: checklist da spuntare e card bianca ----------

VCSS += """
.acc-card { width: 860px; background: #fff; border-radius: 28px; overflow: hidden; color: #0f172a; position: relative; font-family: 'Instrument Sans', sans-serif; }
.tdl { width: 860px; background: rgba(8,20,48,0.78); border: 1.5px solid rgba(232,240,255,0.14); border-radius: 30px; padding: 10px 36px; box-shadow: 0 30px 80px rgba(0,0,0,0.45); }
.trw { display: flex; align-items: center; gap: 24px; padding: 17px 0; font-size: 30px; color: #E8F0FF; border-bottom: 1px solid rgba(232,240,255,0.1); letter-spacing: -0.01em; }
.trw:last-child { border-bottom: 0; }
.trw i { width: 42px; height: 42px; border-radius: 10px; flex: none; }
.trw.dim { color: rgba(232,240,255,0.6); }
"""


def todo(rows, color, width=860):
    """Checklist con caselle vuote, da spuntare (rows: testo o (testo, 'dim'))."""
    html = ""
    for r in rows:
        txt, cls = (r, "") if isinstance(r, str) else r
        html += f'<div class="trw {cls}"><i style="border:3px solid {color}"></i>{txt}</div>'
    return f'<div class="tdl" style="width:{width}px">{html}</div>'


# ---------- impiantisti: prima di chiudere per le feste ----------

AMBER = "#FFB547"

VCSS += """
.gs-top { padding: 48px 12px 8px; background: #fff; }
.gs-bar { display: flex; align-items: center; gap: 10px; border: 1.5px solid #e5e7eb; border-radius: 999px; padding: 9px 14px; font-size: 13.5px; color: #111827; box-shadow: 0 1px 4px rgba(0,0,0,.08); }
.gs-bar .mag { width: 15px; height: 15px; border-width: 2.5px; } .gs-bar .mag:after { width: 7px; height: 2.5px; right: -7px; bottom: -4px; }
.gs-tabs { display: flex; gap: 14px; font-size: 12px; color: #6b7280; padding: 10px 6px 0; border-bottom: 1px solid #eef0f3; }
.gs-tabs span { padding-bottom: 7px; } .gs-tabs span.on { color: #1d4ed8; border-bottom: 2.5px solid #1d4ed8; font-weight: 600; }
.gb-card { margin: 10px 10px 6px; border: 1px solid #e5e7eb; border-radius: 16px; overflow: hidden; }
.gb-card .map { height: 104px; } .gb-card .pin { top: 22px; width: 34px; height: 34px; } .gb-card .pin:after { width: 12px; height: 12px; left: 11px; top: 11px; }
.gb-b { padding: 11px 13px 13px; display: flex; flex-direction: column; gap: 5px; }
.gb-n { font-size: 17px; font-weight: 600; letter-spacing: -0.01em; }
.gb-s { font-size: 12px; color: #4b5563; } .gb-s b { color: #f59e0b; font-weight: 400; letter-spacing: 1px; }
.gb-open { font-size: 13.5px; font-weight: 700; color: #059669; } .gb-open span { color: #4b5563; font-weight: 400; }
.gb-act { display: flex; gap: 6px; margin-top: 5px; }
.gb-act span { flex: 1; text-align: center; font-size: 11.5px; font-weight: 600; color: #1d4ed8; border: 1.5px solid #dbe3f0; border-radius: 999px; padding: 7px 0; }
.gb-act span.call { background: #1d4ed8; color: #fff; border-color: #1d4ed8; }
.gs-res { padding: 10px 14px; display: flex; flex-direction: column; gap: 6px; border-top: 1px solid #f1f5f9; }
.gs-res b { font-size: 14px; color: #1d4ed8; font-weight: 500; } .gs-res i { display: block; height: 7px; border-radius: 4px; background: #eef0f3; }
.caltile { position: absolute; width: 150px; border-radius: 22px; overflow: hidden; background: #fff; text-align: center; z-index: 11;
  box-shadow: 0 20px 50px rgba(0,0,0,.5), 0 0 0 3px rgba(255,181,71,.7), 0 0 60px rgba(255,181,71,.35); transform: rotate(-6deg); }
.caltile .cm { background: #FFB547; color: #3b2300; font-family: 'Martian Mono', monospace; font-size: 17px; font-weight: 700; letter-spacing: .14em; padding: 9px 0; }
.caltile .cd { font-size: 78px; font-weight: 600; color: #0f172a; line-height: 1.05; padding-top: 6px; letter-spacing: -0.04em; }
.caltile .cw { font-size: 18px; color: #64748b; padding-bottom: 12px; font-weight: 600; text-transform: uppercase; letter-spacing: .08em; }
.os-h { padding: 22px 32px 16px; border-bottom: 1px solid #eef0f3; display: flex; align-items: center; gap: 18px; }
.os-h .bk { font-size: 34px; color: #475569; line-height: 1; }
.os-h small { display: block; font-size: 15px; color: #64748b; } .os-h b { font-size: 29px; letter-spacing: -0.02em; font-weight: 600; }
.os-r { display: grid; grid-template-columns: 1fr 230px 140px; align-items: center; gap: 16px; padding: 13px 32px; border-bottom: 1px solid #f1f5f9; font-size: 21px; }
.os-r .d { font-weight: 600; }
.os-r .hh { font-family: 'Martian Mono', monospace; font-size: 15px; color: #334155; background: #f8fafc; border: 1.5px solid #e2e8f0; border-radius: 10px; padding: 9px 10px; text-align: center; }
.os-r .hh.off { color: #cbd5e1; background: #fff; border-style: dashed; }
.os-r .ck { display: flex; align-items: center; gap: 10px; font-size: 18px; color: #64748b; justify-self: end; }
.os-r .ck i { width: 30px; height: 30px; border-radius: 8px; border: 2px solid #cbd5e1; display: flex; align-items: center; justify-content: center; font-style: normal; font-weight: 800; color: #fff; font-size: 18px; }
.os-r .ck.on i { background: #1a73e8; border-color: #1a73e8; } .os-r .ck.on { color: #0f172a; font-weight: 600; }
.os-f { display: flex; justify-content: space-between; align-items: center; padding: 16px 32px 20px; }
.os-f .add { font-size: 19px; font-weight: 600; color: #1a73e8; }
.os-f .sv { background: #1a73e8; color: #fff; font-weight: 600; font-size: 19px; padding: 12px 30px; border-radius: 999px; }
.fbar { background: #FFB547; color: #3b2300; font-size: 12px; font-weight: 700; text-align: center; padding: 8px 10px; letter-spacing: -0.01em; }
.fcard { margin: 10px 12px; border-radius: 16px; border: 2px solid #FFB547; background: #fff8eb; padding: 12px 14px; display: flex; flex-direction: column; gap: 7px; }
.fcard b { font-size: 16px; color: #7a4b00; letter-spacing: -0.01em; }
.fcard .fr { display: flex; justify-content: space-between; gap: 10px; font-size: 12.5px; color: #374151; border-top: 1px dashed #f5d39a; padding-top: 7px; }
.fcard .fr span:last-child { font-weight: 700; color: #0f172a; white-space: nowrap; }
.fcard .fr.hot span:last-child { color: #dc2626; }
.urg { margin: 10px 12px 8px; border-radius: 16px; background: #fff1f0; border: 1.5px solid #fecaca; padding: 14px; display: flex; flex-direction: column; gap: 8px; }
.urg b { font-size: 18px; line-height: 1.2; color: #7f1d1d; letter-spacing: -0.01em; } .urg small { font-size: 12.5px; color: #991b1b; }
.urg .ub { text-align: center; padding: 14px 0; border-radius: 12px; background: #dc2626; color: #fff; font-weight: 700; font-size: 14.5px; display: flex; align-items: center; justify-content: center; gap: 8px; }
.urg .uh { font-size: 12px; color: #374151; text-align: center; }
.norm { margin: 0 12px 8px; border-radius: 14px; background: #f8fafc; border: 1px solid #eef2f6; padding: 11px 13px; font-size: 12.5px; color: #374151; line-height: 1.35; }
.norm b { display: block; font-size: 13.5px; color: #0f172a; margin-bottom: 2px; }
.ar-h { padding: 20px 30px 14px; border-bottom: 1px solid #eef0f3; }
.ar-h .sj { font-size: 25px; font-weight: 600; letter-spacing: -0.01em; color: #0f172a; display: flex; align-items: center; gap: 14px; }
.ar-h .sj span { font-size: 14px; font-weight: 700; color: #92400e; background: #fff4dc; border: 1.5px solid #FFB547; padding: 5px 11px; border-radius: 999px; white-space: nowrap; }
.ar-m { display: flex; gap: 14px; align-items: center; padding: 16px 30px 6px; font-size: 16px; color: #64748b; }
.ar-m i { width: 46px; height: 46px; border-radius: 50%; display: block; background: linear-gradient(135deg, #0369a1, #0ea5e9); flex: none; }
.ar-m b { color: #0f172a; font-size: 19px; display: block; } .ar-m .tm3 { margin-left: auto; font-size: 15px; }
.ar-b { padding: 10px 30px 18px 90px; font-size: 21px; line-height: 1.5; color: #1f2937; }
.ar-b p { margin-bottom: 12px; } .ar-b .u { color: #dc2626; font-weight: 600; }
.ar-orig { margin: 0 30px 26px 90px; border-left: 3px solid #e2e8f0; padding: 8px 16px; font-size: 16px; color: #94a3b8; line-height: 1.45; }
.wa-g { background: #075e54; color: #fff; padding: 50px 14px 12px; display: flex; align-items: center; gap: 10px; }
.wa-g .gi { width: 36px; height: 36px; border-radius: 50%; background: linear-gradient(135deg, #f59e0b, #ef4444); display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 13px; flex: none; }
.wa-g b { display: block; font-size: 15px; } .wa-g small { font-size: 11.5px; opacity: .8; }
.dpill { align-self: center; background: #e1f2fb; color: #475569; font-size: 11px; font-weight: 600; padding: 4px 10px; border-radius: 8px; }
.gb .auto { display: flex; align-items: center; gap: 5px; font-size: 10.5px; font-weight: 700; color: #0f766e; margin-bottom: 3px; text-transform: uppercase; letter-spacing: .04em; }
"""

PHONE_ICO = '<svg width="18" height="18" viewBox="0 0 24 24" fill="#fff"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>'


def v_cover_feste():
    inner = ('<div class="gs-top"><div class="gs-bar"><span class="mag"></span>caldaia non parte assistenza</div>'
             '<div class="gs-tabs"><span class="on">Tutti</span><span>Maps</span><span>Immagini</span><span>Notizie</span></div></div>'
             '<div class="gb-card"><div class="map"><div class="pin"></div></div><div class="gb-b">'
             '<div class="gb-n">La tua azienda impianti</div><div class="gb-s">4,8 <b>★★★★★</b> (63) · Idraulico</div>'
             '<div class="gb-open">Aperto <span>· Chiude alle 18:00</span></div>'
             '<div class="gb-act"><span class="call">Chiama</span><span>Indicazioni</span><span>Sito web</span></div></div></div>'
             '<div class="gs-res"><b>Concorrente A · Assistenza caldaie</b><i style="width:90%"></i><i style="width:70%"></i></div>'
             '<div class="gs-res"><b>Concorrente B · Idraulico</b><i style="width:84%"></i><i style="width:60%"></i></div>')
    cal = '<div class="caltile" style="left:-250px; top:40px"><div class="cm">DICEMBRE</div><div class="cd">26</div><div class="cw">sabato</div></div>'
    return (f'<div style="position:relative">{phone(inner, 330, 600)}{cal}'
            + chip("Google dice «aperto»", "bad", "left:-360px; top:330px", True)
            + chip("Squilla a vuoto", "bad", "right:-270px; top:250px", True) + '</div>')


def v_orari_speciali():
    rows = [("gio 24 dicembre", "08:00 – 12:00", False), ("ven 25 dicembre", "", True), ("sab 26 dicembre", "", True),
            ("gio 31 dicembre", "08:00 – 12:00", False), ("ven 1 gennaio", "", True), ("mer 6 gennaio", "", True)]
    body = "".join(f'<div class="os-r"><span class="d">{d}</span><span class="hh {"off" if c else ""}">{h if h else "—"}</span>'
                   f'<span class="ck {"on" if c else ""}"><i>{"✓" if c else ""}</i>Chiuso</span></div>' for d, h, c in rows)
    card = ('<div class="acc-card"><div class="os-h"><span class="bk">←</span><div><small>Scheda Google · Orario di apertura</small><b>Orari speciali</b></div></div>'
            + body + '<div class="os-f"><span class="add">+ Aggiungi una data</span><span class="sv">Salva</span></div></div>')
    return (f'<div style="position:relative">{card}'
            + chip("Niente chiamate a vuoto", "good", "right:-16px; top:-28px", True) + '</div>')


def v_avviso_sito():
    inner = ('<div class="sb"></div><div class="fbar">Orari delle feste: guarda i giorni qui sotto ↓</div>'
             '<div class="nav"><span>La tua azienda impianti</span><span class="burger"></span></div>'
             + imp_hero("Caldaie, clima e impianti", 120)
             + '<div class="fcard"><b>Orari delle feste</b>'
             '<div class="fr"><span>24 e 31 dicembre</span><span>solo mattina</span></div>'
             '<div class="fr"><span>25-26 dicembre, 1 e 6 gennaio</span><span>chiuso</span></div>'
             '<div class="fr hot"><span>Guasti urgenti</span><span>333 000 0000</span></div></div>'
             + lines([90, 80, 86, 70]))
    return (f'<div style="position:relative">{phone(inner, 330, 610)}'
            + chip("Lo vede appena entra", "good", "right:-290px; top:220px", True) + '</div>')


def v_urgenze():
    inner = (imp_header() + '<div class="mtitle" style="font-size:19px">Assistenza durante le feste</div>'
             '<div class="urg"><b>Caldaia ferma o perdita d\'acqua?</b><small>Pronto intervento anche nei giorni di festa</small>'
             f'<div class="ub">{PHONE_ICO}Chiama il pronto intervento</div><div class="uh">Dalle 8 alle 20 · 333 000 0000</div></div>'
             '<div class="norm"><b>Per tutto il resto</b>Scrivici: ti rispondiamo il primo giorno lavorativo.</div>'
             '<div class="norm"><b>Manutenzioni e preventivi</b>Prenota ora il sopralluogo per gennaio.</div>')
    return (f'<div style="position:relative">{phone(inner, 330, 600)}'
            + chip("Sa subito chi chiamare", "good", "left:-250px; top:-26px", True) + '</div>')


def v_autorisposta():
    inner = ('<div class="ar-h"><div class="sj">Re: Richiesta dal sito: caldaia<span>Risposta automatica</span></div></div>'
             '<div class="ar-m"><i></i><div><b>La tua azienda impianti</b>a: Marco B.</div><span class="tm3">26 dic · 09:13</span></div>'
             '<div class="ar-b"><p>Ciao Marco, grazie per averci scritto.</p>'
             '<p>Oggi siamo chiusi per le feste: ti rispondiamo il primo giorno lavorativo.</p>'
             '<p class="u">Per un guasto urgente chiama il 333 000 0000.</p></div>'
             '<div class="ar-orig">Il 26 dic alle 09:12 Marco B. ha scritto:<br>Buongiorno, la caldaia non parte. Potete passare?</div>')
    return (f'<div style="position:relative">{win("posta · info@latuaazienda.it", inner, 900)}'
            + chip("Sa che l'hai ricevuta", "good", "right:-16px; top:-28px", True) + '</div>')


def v_wa_assenza():
    clock = '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#0f766e" stroke-width="3"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
    inner = ('<div class="wa-g"><span class="gi">MB</span><div><b>Marco B.</b><small>online</small></div></div>'
             '<div class="gc"><div class="dpill">SABATO 26 DICEMBRE</div>'
             '<div class="gb">Buongiorno, la caldaia non parte. Potete passare oggi?<span class="tt">09:12</span></div>'
             f'<div class="gb me"><span class="auto">{clock}Messaggio d\'assenza</span>Ciao! Oggi siamo chiusi per le feste, ti rispondiamo il primo giorno lavorativo. '
             'Per un guasto urgente chiama il 333 000 0000.<span class="tt">09:12 ✓✓</span></div>'
             '<div class="gb">Grazie, chiamo subito!<span class="tt">09:13</span></div></div>')
    return (f'<div style="position:relative">{phone(inner, 330, 600)}'
            + chip("Risponde anche a Santo Stefano", "good", "left:50%; transform:translateX(-50%); bottom:34px", True) + '</div>')


def v_cta_feste():
    return todo(["Orari speciali sulla scheda Google", "Avviso con i giorni sul sito", "Numero per le urgenze in evidenza",
                 "Risposta automatica alla mail", "Messaggio d'assenza su WhatsApp", ("Al rientro: togli gli avvisi", "dim")], AMBER)


# ---------- meccanica: sito in inglese ----------

PERI = "#8EA2FF"

VCSS += """
.wv { text-decoration: underline wavy #ff4d6d; text-decoration-thickness: 2px; text-underline-offset: 7px; text-decoration-skip-ink: none; }
.en-nav { display: flex; justify-content: space-between; align-items: center; padding: 18px 30px; border-bottom: 1px solid #eef0f3; font-size: 17px; color: #4b5563; }
.en-nav b { font-size: 21px; font-weight: 600; letter-spacing: -0.01em; color: #0f172a; display: flex; align-items: center; gap: 10px; }
.en-nav b i { width: 26px; height: 26px; border-radius: 7px; background: linear-gradient(135deg, #0f3d6e, #3b82c4); display: block; }
.en-nav .links { display: flex; gap: 20px; align-items: center; }
.en-nav .lang { display: flex; gap: 4px; padding: 4px; border-radius: 999px; background: #f1f5f9; font-size: 15px; font-weight: 600; }
.en-nav .lang span { padding: 5px 10px; border-radius: 999px; color: #64748b; } .en-nav .lang span.on { background: #0f3d6e; color: #fff; }
.en-nav .lang.hl { box-shadow: 0 0 0 4px rgba(142,162,255,.95), 0 0 0 16px rgba(142,162,255,.28); }
.ehero .eb.wvb { text-decoration: underline wavy #ff4d6d; text-decoration-thickness: 2px; text-underline-offset: 6px; }
.ehero h4 .wv, .ehero p .wv { text-decoration-color: #ff6b85; }
.gl-h { padding: 22px 30px; background: #f5f7ff; border-bottom: 1px solid #e5e9f5; }
.gl-h small { display: block; font-family: 'Martian Mono', monospace; font-size: 13px; letter-spacing: .12em; text-transform: uppercase; color: #5b6bd6; margin-bottom: 6px; }
.gl-h b { font-size: 27px; letter-spacing: -0.02em; font-weight: 600; }
.gl-r { display: grid; grid-template-columns: 1.05fr 1fr 1.15fr; gap: 16px; align-items: center; padding: 17px 30px; border-bottom: 1px solid #f1f5f9; font-size: 20px; }
.gl-r:last-child { border-bottom: 0; }
.gl-r.h { font-family: 'Martian Mono', monospace; font-size: 12px; letter-spacing: .12em; text-transform: uppercase; color: #94a3b8; padding: 12px 30px; }
.gl-r .it { font-weight: 600; color: #0f172a; }
.gl-r .no { color: #e11d48; text-decoration: line-through; text-decoration-thickness: 2px; }
.gl-r .ok { color: #047857; font-weight: 700; display: flex; align-items: center; gap: 10px; }
.gl-r .ok:before { content: '✓'; width: 28px; height: 28px; border-radius: 50%; background: #d1fae5; display: flex; align-items: center; justify-content: center; font-size: 15px; flex: none; }
.mt-r { display: grid; grid-template-columns: 1.3fr 1fr 1fr; gap: 16px; align-items: center; padding: 18px 30px; border-bottom: 1px solid #f1f5f9; font-size: 21px; }
.mt-r:last-child { border-bottom: 0; }
.mt-r.h { font-family: 'Martian Mono', monospace; font-size: 12px; letter-spacing: .12em; text-transform: uppercase; color: #94a3b8; padding: 12px 30px; }
.mt-r b { font-weight: 600; } .mt-r small { display: block; font-size: 15px; color: #64748b; margin-top: 3px; }
.mt-r .c { font-family: 'Martian Mono', monospace; font-size: 17px; color: #334155; }
.mt-r .c.k { color: #3b4fd8; background: #eef1ff; border: 1.5px solid #d4dbff; border-radius: 10px; padding: 7px 10px; justify-self: start; }
.cc { width: 420px; background: #fff; border-radius: 24px; overflow: hidden; color: #0f172a; box-shadow: 0 30px 70px rgba(0,0,0,.5), 0 0 0 1.5px rgba(232,240,255,.14); }
.cc.dim { filter: saturate(.5); opacity: .82; }
.cc .ch2 { padding: 20px 24px 14px; border-bottom: 1px solid #eef0f3; font-size: 24px; font-weight: 600; letter-spacing: -0.02em; }
.cc .ch2 small { display: block; font-family: 'Martian Mono', monospace; font-size: 11.5px; letter-spacing: .12em; text-transform: uppercase; color: #94a3b8; margin-bottom: 6px; font-weight: 400; }
.cc .cr { display: flex; gap: 14px; align-items: center; padding: 15px 24px; border-bottom: 1px solid #f5f6f8; font-size: 19px; }
.cc .cr i { width: 40px; height: 40px; border-radius: 11px; background: #eef1ff; flex: none; display: flex; align-items: center; justify-content: center; font-style: normal; font-size: 18px; color: #3b4fd8; font-weight: 700; }
.cc .cr small { display: block; font-size: 13.5px; color: #64748b; }
.cc .cr .miss { color: #e11d48; font-weight: 600; }
.cc .cbt { margin: 16px 24px 22px; text-align: center; padding: 14px; border-radius: 12px; background: #0f3d6e; color: #fff; font-weight: 600; font-size: 18px; }
.fld .i.err { border-color: #ef4444; background: #fff5f5; color: #94a3b8; }
.fld .emsg { font-size: 15px; color: #dc2626; font-weight: 700; margin-top: 6px; display: inline-flex; align-items: center; gap: 6px; padding: 3px 8px; border-radius: 8px; box-shadow: 0 0 0 3px #ef4444; }
"""


def en_nav(links, hl=False):
    ls = "".join(f"<span>{l}</span>" for l in links)
    return (f'<div class="en-nav"><b><i></i>La tua officina</b><div class="links">{ls}'
            f'<div class="lang {"hl" if hl else ""}"><span>IT</span><span class="on">EN</span><span>DE</span></div></div></div>')


def v_cover_en():
    hero = ('<div class="ehero"><div class="wk">ISO 9001 certified</div>'
            '<h4>Mechanical <span class="wv">workings</span> <span class="wv">for third parties</span></h4>'
            '<p><span class="wv">Rectification</span>, turning and milling <span class="wv">of precision</span></p>'
            '<span class="eb wvb">Ask for a preventive →</span></div>')
    cards = ('<div class="ecards"><div class="ecard"><span class="wv">Machinery park</span><small>Our machines</small></div>'
             '<div class="ecard">Certifications<small>Quality system</small></div>'
             '<div class="ecard">Contacts<small>Tel. 0331 000000</small></div></div>')
    inner = en_nav(("<span class='wv'>Workings</span>", "Quality", "Contacts")) + hero + cards
    return (f'<div style="position:relative">{win("latuaofficina.it/en", inner)}'
            + chip("Tradotto parola per parola", "bad", "right:-16px; top:-28px", True)
            + chip("Un buyer estero se ne accorge", "bad", "left:24px; bottom:-34px", True) + '</div>')


def v_lingua():
    wbody = ('<div class="wbody"><div class="wk">Precision machining</div><div class="wh" style="font-size:28px">CNC turning, milling and grinding</div>'
             + lines([92, 84, 88, 60]).replace('class="lines"', 'class="lines" style="padding:0"') + '</div>')
    w = win("latuaofficina.it/en/machining", en_nav(("Machining", "Quality", "Contact"), hl=True) + wbody, 700)
    menu = ('<div class="sb"></div><div class="nav"><span>La tua officina</span><span style="font-size:20px">✕</span></div>'
            '<div style="padding:8px 18px;display:flex;flex-direction:column;gap:2px;font-size:19px;font-weight:600">'
            + "".join(f'<div style="padding:13px 0;border-bottom:1px solid #f1f5f9">{x}</div>' for x in ("Machining", "Machines", "Quality", "Contact"))
            + '</div><div style="margin:14px 18px;display:flex;gap:8px">'
            + "".join(f'<span style="flex:1;text-align:center;padding:11px 0;border-radius:12px;font-weight:700;font-size:15px;'
                      + ('background:#0f3d6e;color:#fff' if x == "EN" else 'background:#f1f5f9;color:#475569') + f'">{x}</span>' for x in ("IT", "EN", "DE"))
            + '</div>')
    ph = phone(menu, 260, 500, "position:absolute; right:0; top:90px")
    return (f'<div style="position:relative; width:920px; height:600px"><div style="position:absolute; left:0; top:0">{w}</div>{ph}'
            + chip("Su ogni pagina", "good", "left:250px; top:-28px", True)
            + chip("Anche da telefono", "good", "right:20px; bottom:-10px", True) + '</div>')


def v_glossario():
    rows = [("Lavorazioni conto terzi", "Third-party workings", "Contract machining"),
            ("Rettifica", "Rectification", "Grinding"),
            ("Pezzi a disegno", "Pieces on design", "Parts made to drawing"),
            ("Preventivo", "Preventive", "Quote"),
            ("Ufficio tecnico", "Technical office", "Engineering department")]
    body = "".join(f'<div class="gl-r"><span class="it">{a}</span><span class="no">{b}</span><span class="ok">{c}</span></div>' for a, b, c in rows)
    card = ('<div class="acc-card" style="width:900px"><div class="gl-h"><small>Glossario da tenere a portata</small><b>Italiano → inglese tecnico</b></div>'
            '<div class="gl-r h"><span>Italiano</span><span>Parola per parola</span><span>Come lo cerca un buyer</span></div>' + body + '</div>')
    return (f'<div style="position:relative">{card}'
            + chip("Le parole che usa lui", "good", "right:-16px; top:-28px", True) + '</div>')


def v_materiali():
    rows = [("C45", "Acciaio da bonifica", "1.0503", "AISI 1045"),
            ("42CrMo4", "Acciaio legato", "1.7225", "AISI 4140"),
            ("X5CrNi18-10", "Inox austenitico", "1.4301", "AISI 304"),
            ("X2CrNiMo17-12-2", "Inox con molibdeno", "1.4404", "AISI 316L")]
    body = "".join(f'<div class="mt-r"><span><b>{a}</b><small>{b}</small></span><span class="c k">{c}</span><span class="c">≈ {d}</span></div>' for a, b, c, d in rows)
    inner = (en_nav(("Machining", "Materials", "Contact")) + '<div class="wbody" style="padding:18px 0 6px"><div class="wh" style="margin:0 30px 8px">Materials we machine</div>'
             '<div class="mt-r h"><span>Steel grade (EN)</span><span>Material no.</span><span>US equivalent</span></div>' + body + '</div>')
    return (f'<div style="position:relative">{win("latuaofficina.it/en/materials", inner)}'
            + chip("Lo trova con la sua sigla", "good", "right:-16px; top:-28px", True) + '</div>')


def v_contatti_en():
    prima = ('<div class="cc dim"><div class="ch2"><small>latuaofficina.it/en</small>Contacts</div>'
             '<div class="cr"><i>☎</i><div>Tel. 0331 000000<small class="miss">senza prefisso +39</small></div></div>'
             '<div class="cr"><i>◷</i><div>8-12 / 14-18<small class="miss">quale fuso orario?</small></div></div>'
             '<div class="cr"><i>@</i><div>info@latuaofficina.it<small class="miss">chi risponde?</small></div></div>'
             '<div class="cbt" style="background:#94a3b8">Contattaci</div></div>')
    dopo = ('<div class="cc"><div class="ch2"><small>latuaofficina.it/en/contact</small>Talk to our sales team</div>'
            '<div class="cr"><i>☎</i><div>+39 0331 000000<small>Monday to Friday</small></div></div>'
            '<div class="cr"><i>◷</i><div>8:00 – 17:00 CET<small>Central European Time</small></div></div>'
            '<div class="cr"><i>@</i><div>sales@latuaofficina.it<small>We reply in English</small></div></div>'
            '<div class="cbt">Request a quote →</div></div>')
    return ('<div class="pair" style="align-items:center">'
            f'<div class="col">{chip("Prima", "bad")}{prima}</div>'
            f'<div class="col">{chip("Dopo", "good")}{dopo}</div></div>')


def v_rfq_en():
    mats = '<div class="mats"><span class="on">C45 (1.0503)</span><span>AISI 304</span><span>EN AW-6082</span></div>'
    files = ('<div class="drop"><div class="file"><span class="ft step">STEP</span>flange_rev3.step<small>2.4 MB</small><span class="okk">✓</span></div></div>')
    form = ('<div class="rdo">'
            '<div class="fld"><div class="l">Company</div><div class="i">Kunde GmbH</div></div>'
            '<div class="fld"><div class="l">E-mail</div><div class="i err">name@company.com</div><div class="emsg">⚠ Campo obbligatorio</div></div>'
            '<div class="fld"><div class="l">Quantity</div><div class="i">5,000 pcs / year</div></div>'
            '<div class="fld"><div class="l">Required delivery</div><div class="i">Week 12</div></div>'
            f'<div class="fld full"><div class="l">Drawings (STEP, DXF, PDF)</div>{files}</div></div>'
            '<div class="wsend">Send request for quote</div>')
    inner = en_nav(("Machining", "Quality", "Contact")) + f'<div class="wbody"><div class="wh" style="margin-top:0">Request a quote</div>{form}</div>'
    return (f'<div style="position:relative">{win("latuaofficina.it/en/request-a-quote", inner)}'
            + chip("Errore ancora in italiano", "bad", "right:-16px; top:-28px", True) + '</div>')


def v_cta_en():
    return todo(["Lingua da cambiare in un tocco", "Termini del mestiere, non traduzioni", "Materiali con sigla EN e AISI",
                 "Telefono con +39 e orari CET", "Modulo e messaggi in inglese"], PERI)


# ---------- AI: il test per capire cosa automatizzare ----------

VIOLA = "#B794FF"

VCSS += """
.qz-h { padding: 22px 30px 16px; background: #f7f3ff; border-bottom: 1px solid #ece4ff; }
.qz-h small { display: block; font-family: 'Martian Mono', monospace; font-size: 13px; letter-spacing: .12em; text-transform: uppercase; color: #7c3aed; margin-bottom: 6px; }
.qz-h b { font-size: 26px; letter-spacing: -0.02em; font-weight: 600; } .qz-h span { display: block; font-size: 18px; color: #64748b; margin-top: 5px; }
.qz-r { display: flex; align-items: center; gap: 18px; padding: 14px 30px; border-bottom: 1px solid #f1f5f9; font-size: 21px; }
.qz-r .n { width: 38px; height: 38px; border-radius: 50%; background: #f1ebff; color: #7c3aed; font-weight: 700; font-size: 17px; display: flex; align-items: center; justify-content: center; flex: none; }
.qz-r .q { flex: 1; color: #0f172a; font-weight: 500; letter-spacing: -0.01em; }
.qz-r .yn { display: flex; gap: 6px; } .qz-r .yn span { font-size: 16px; font-weight: 700; padding: 7px 14px; border-radius: 999px; border: 1.5px solid #e2e8f0; color: #94a3b8; }
.qz-r .yn span.y { background: #7c3aed; border-color: #7c3aed; color: #fff; }
.qz-r.cur { background: #fbf8ff; box-shadow: inset 4px 0 0 #B794FF; }
.qz-f { padding: 16px 30px 20px; display: flex; justify-content: space-between; align-items: center; background: #fbfaff; gap: 20px; }
.qz-f b { font-size: 20px; } .qz-f .bar2 { flex: 1; max-width: 320px; height: 12px; border-radius: 8px; background: #ede9fe; overflow: hidden; }
.qz-f .bar2 i { display: block; height: 100%; background: linear-gradient(90deg, #B794FF, #7c3aed); border-radius: 8px; }
.cal { display: grid; grid-template-columns: 78px repeat(5, 1fr); gap: 8px; padding: 16px 22px 22px; }
.cal .dh { font-family: 'Martian Mono', monospace; font-size: 13px; letter-spacing: .1em; text-transform: uppercase; color: #64748b; text-align: center; padding-bottom: 4px; }
.cal .tm { font-family: 'Martian Mono', monospace; font-size: 14px; color: #94a3b8; padding-top: 12px; }
.cal .ev { border-radius: 12px; padding: 10px 9px; font-size: 14.5px; font-weight: 700; line-height: 1.2; min-height: 84px; }
.cal .ev small { display: block; font-weight: 500; font-size: 12px; opacity: .75; margin-top: 4px; }
.cal .ev.p { background: #f1ebff; color: #5b21b6; box-shadow: inset 4px 0 0 #8b5cf6; }
.cal .ev.b { background: #e0f2fe; color: #075985; box-shadow: inset 4px 0 0 #0ea5e9; }
.cal .ev.a { background: #fef3c7; color: #92400e; box-shadow: inset 4px 0 0 #f59e0b; }
.cal .ev.g { background: #ecfdf5; color: #065f46; box-shadow: inset 4px 0 0 #10b981; }
.cal .ev.e { background: repeating-linear-gradient(45deg, #fafafa 0 8px, #f4f4f5 8px 16px); }
.st-l { padding: 10px 30px 20px; display: flex; flex-direction: column; }
.st-r { display: flex; align-items: center; gap: 20px; padding: 13px 0; position: relative; }
.st-r:not(:last-child):after { content: ''; position: absolute; left: 25px; top: 66px; height: 16px; border-left: 3px dotted #c4b5fd; }
.st-r .si { width: 52px; height: 52px; border-radius: 15px; background: #f1ebff; color: #6d28d9; font-weight: 800; font-size: 21px; display: flex; align-items: center; justify-content: center; flex: none; }
.st-r b { font-size: 23px; font-weight: 600; letter-spacing: -0.01em; display: block; } .st-r small { font-size: 16px; color: #64748b; display: block; margin-top: 2px; }
.st-r .same { margin-left: auto; font-size: 14px; font-weight: 700; color: #6d28d9; background: #f5f0ff; border: 1.5px solid #ddd0ff; padding: 6px 11px; border-radius: 999px; white-space: nowrap; }
.cpw { position: relative; width: 900px; height: 560px; }
.cpw svg.lk { position: absolute; inset: 0; }
.key { position: absolute; display: flex; gap: 10px; z-index: 6; }
.key span { min-width: 76px; height: 72px; padding: 0 18px; border-radius: 15px; background: linear-gradient(#ffffff, #e5e7eb); color: #111827; font-size: 24px; font-weight: 700;
  display: flex; align-items: center; justify-content: center; box-shadow: 0 6px 0 #9ca3af, 0 16px 34px rgba(0,0,0,.45); font-family: 'Instrument Sans', sans-serif; }
.ib-r { display: grid; grid-template-columns: 52px 1fr 170px; gap: 18px; align-items: center; padding: 16px 30px; border-bottom: 1px solid #f1f5f9; }
.ib-r:last-child { border-bottom: 0; }
.ib-r .ft { width: 46px; height: 56px; border-radius: 8px; color: #fff; font-size: 11px; font-weight: 800; display: flex; align-items: flex-end; justify-content: center; padding-bottom: 7px; }
.ib-r b { display: block; font-size: 20px; font-weight: 600; color: #0f172a; } .ib-r small { display: block; font-size: 16px; color: #64748b; margin-top: 3px; }
.ib-r .rd { justify-self: end; font-size: 15px; font-weight: 700; color: #047857; background: #ecfdf5; border: 1.5px solid #a7f3d0; padding: 7px 12px; border-radius: 999px; white-space: nowrap; }
.vf { display: grid; grid-template-columns: 250px 1fr; gap: 24px; padding: 22px 28px 8px; }
.vf .doc { border: 1.5px solid #e2e8f0; border-radius: 12px; background: #fafafa; padding: 16px 14px; display: flex; flex-direction: column; gap: 7px; height: 330px; }
.vf .doc b { font-size: 14px; color: #334155; letter-spacing: .06em; } .vf .doc i { display: block; height: 7px; border-radius: 3px; background: #e2e8f0; }
.vf .doc i.hl { background: #fde68a; height: 12px; }
.vr { display: flex; justify-content: space-between; align-items: center; padding: 12px 4px; border-bottom: 1px solid #f1f5f9; font-size: 19px; }
.vr span { color: #64748b; } .vr b { font-weight: 600; display: flex; align-items: center; gap: 10px; }
.vr b:after { content: '✓'; width: 26px; height: 26px; border-radius: 50%; background: #d1fae5; color: #047857; font-size: 14px; display: flex; align-items: center; justify-content: center; }
.vr.warn { background: #fffbeb; border-radius: 10px; padding: 12px 10px; box-shadow: inset 0 0 0 2px #fbbf24; border-bottom: 0; margin: 4px 0; }
.vr.warn b:after { content: '!'; background: #fde68a; color: #92400e; font-weight: 800; }
.vr.warn small { display: block; font-size: 14px; color: #92400e; font-weight: 600; margin-top: 3px; }
.vbt { display: flex; gap: 12px; padding: 14px 28px 24px; justify-content: flex-end; }
.vbt span { padding: 13px 26px; border-radius: 12px; font-size: 19px; font-weight: 700; }
.vbt .c1 { background: #7c3aed; color: #fff; } .vbt .c2 { border: 1.5px solid #e2e8f0; color: #334155; }
.ws-r { display: grid; grid-template-columns: 1.6fr 1fr 130px; gap: 18px; align-items: end; padding: 18px 30px; border-bottom: 1px solid #f1f5f9; font-size: 20px; }
.ws-r.h { font-family: 'Martian Mono', monospace; font-size: 12px; letter-spacing: .12em; text-transform: uppercase; color: #94a3b8; padding: 12px 30px; align-items: center; }
.ws-r.ex span { color: #7c3aed; font-style: italic; }
.ws-r .bl { display: block; height: 28px; border-bottom: 2px dotted #cbd5e1; }
"""


def v_cover_test():
    qs = [("Si ripete ogni settimana?", "y"), ("Segue sempre gli stessi passaggi?", "y"), ("Copi dati da un programma all'altro?", "y"),
          ("I dati arrivano in digitale?", ""), ("Puoi controllare il risultato?", "")]
    rows = "".join(f'<div class="qz-r {"cur" if i == 3 else ""}"><span class="n">{i + 1}</span><span class="q">{q}</span>'
                   f'<span class="yn"><span class="{"y" if a else ""}">Sì</span><span>No</span></span></div>' for i, (q, a) in enumerate(qs))
    card = ('<div class="acc-card"><div class="qz-h"><small>Test · 5 domande</small><b>Questo lavoro si può automatizzare?</b>'
            '<span>Lavoro: inserire i DDT nel gestionale</span></div>' + rows
            + '<div class="qz-f"><b>3 sì finora</b><div class="bar2"><i style="width:60%"></i></div></div></div>')
    return f'<div style="position:relative">{card}</div>'


def v_settimana():
    days = ["Lun", "Mar", "Mer", "Gio", "Ven"]
    head = '<span></span>' + "".join(f'<span class="dh">{d}</span>' for d in days)
    r1 = '<span class="tm">08:30</span>' + "".join('<div class="ev p">Inserire i DDT<small>nel gestionale</small></div>' for _ in days)
    r2 = ('<span class="tm">11:00</span><div class="ev b">Report vendite<small>da 3 file Excel</small></div><div class="ev e"></div><div class="ev e"></div>'
          '<div class="ev e"></div><div class="ev a">Solleciti<small>fatture scadute</small></div>')
    r3 = '<span class="tm">17:00</span>' + "".join('<div class="ev g">Ordini dalla mail<small>nel foglio ordini</small></div>' for _ in days)
    card = ('<div class="acc-card" style="width:900px"><div class="qz-h"><small>Calendario dell\'ufficio</small><b>Una settimana qualunque</b></div>'
            f'<div class="cal">{head}{r1}{r2}{r3}</div></div>')
    return (f'<div style="position:relative">{card}'
            + chip("Torna ogni giorno, alla stessa ora", "info", "right:-16px; top:-28px", True).replace("●", "↻") + '</div>')


def v_passaggi():
    steps = [("Apri la mail del fornitore", "Oggetto: DDT n. 2417"), ("Scarichi il PDF allegato", "DDT_2417.pdf"),
             ("Cerchi codici e quantità", "riga per riga"), ("Li ricopi nel gestionale", "carico di magazzino"),
             ("Archivi il PDF", "Documenti › DDT › 2026")]
    body = "".join(f'<div class="st-r"><span class="si">{i + 1}</span><div><b>{a}</b><small>{b}</small></div><span class="same">sempre uguale</span></div>'
                   for i, (a, b) in enumerate(steps))
    card = f'<div class="acc-card"><div class="qz-h"><small>Ogni volta che arriva un DDT</small><b>Cosa fa chi lo inserisce</b></div><div class="st-l">{body}</div></div>'
    return (f'<div style="position:relative">{card}'
            + chip("Regole sempre uguali", "good", "right:-16px; top:-28px", True) + '</div>')


def v_copia():
    arrows = ('<svg class="lk" viewBox="0 0 900 560"><defs><marker id="ah" markerWidth="12" markerHeight="12" refX="6" refY="6" orient="auto">'
              '<path d="M0 0L12 6L0 12z" fill="#B794FF"/></marker></defs>'
              '<path d="M250 150 C300 160, 300 210, 330 230" stroke="#B794FF" stroke-width="4" stroke-dasharray="10 9" fill="none" marker-end="url(#ah)"/>'
              '<path d="M560 330 C610 340, 610 390, 640 410" stroke="#B794FF" stroke-width="4" stroke-dasharray="10 9" fill="none" marker-end="url(#ah)"/></svg>')
    mail = ('<div class="app" style="left:0; top:20px; width:300px"><div class="ah" style="background:#2563eb">Posta<span>ordini@</span></div>'
            '<div class="ar new"><span>Cliente Srl</span>Ordine 412</div><div class="ar"><span>Beta Srl</span>Ordine 413</div><div class="ar"><span>Gamma Spa</span>Ordine 414</div></div>')
    xl = ('<div class="app" style="left:300px; top:200px; width:300px"><div class="ah" style="background:#217346">Excel<span>ordini_2026.xlsx</span></div>'
          '<div class="ar"><span>411</span>Delta Srl · 250 pz</div><div class="ar new"><span>412</span>Cliente Srl · 600 pz</div><div class="ar"><span>413</span>…</div></div>')
    gest = ('<div class="app" style="left:600px; top:380px; width:300px"><div class="ah" style="background:#0f172a">Gestionale<span>ordini clienti</span></div>'
            '<div class="ar"><span>411</span>Delta Srl</div><div class="ar new"><span>412</span>da inserire…</div></div>')
    keys = ('<div class="key" style="left:40px; top:330px"><span>Ctrl</span><span>C</span></div>'
            '<div class="key" style="left:560px; top:120px"><span>Ctrl</span><span>V</span></div>')
    return (f'<div style="position:relative"><div class="cpw">{arrows}{mail}{xl}{gest}{keys}</div>'
            + chip("Copia, incolla, ripeti", "bad", "left:20px; bottom:20px", True) + '</div>')


def v_digitale():
    rows = [("#dc2626", "PDF", "Cliente Srl · Ordine n. 412", "ordine_412.pdf", "PDF"),
            ("#217346", "XLS", "Fornitore Spa · Listino 2027", "listino_2027.xlsx", "Excel"),
            ("#7c3aed", "JPG", "Trasporti Beta · DDT firmato", "scansione_ddt_2417.jpg", "Scansione"),
            ("#0369a1", "WEB", "Modulo dal sito · Richiesta", "Nome, telefono, messaggio", "Modulo")]
    body = "".join(f'<div class="ib-r"><span class="ft" style="background:{c}">{t}</span><div><b>{a}</b><small>{b}</small></div><span class="rd">✓ {k}</span></div>'
                   for c, t, a, b, k in rows)
    inner = f'<div class="qz-h" style="background:#f8fafc;border-color:#eef0f3"><small>Posta in arrivo · oggi</small><b>Da dove arrivano i dati</b></div>{body}'
    return (f'<div style="position:relative">{win("posta · ufficio@latuaazienda.it", inner)}'
            + chip("Anche i fogli scansionati", "good", "right:-16px; top:-28px", True) + '</div>')


def v_controllo():
    doc = ('<div class="doc"><b>DDT N. 2417</b><i style="width:70%"></i><i style="width:50%"></i><i style="width:85%"></i>'
           '<i class="hl" style="width:92%"></i><i style="width:60%"></i><i class="hl" style="width:80%"></i><i style="width:74%"></i>'
           '<i style="width:66%"></i><i style="width:88%"></i><i style="width:40%"></i></div>')
    fields = ('<div><div class="vr"><span>Fornitore</span><b>Fornitore Spa</b></div>'
              '<div class="vr"><span>Data</span><b>18/12/2026</b></div>'
              '<div class="vr"><span>Articolo</span><b>ART-4471</b></div>'
              '<div class="vr warn"><span>Quantità<small>L\'ordine ne prevedeva 500</small></span><b>600 pz</b></div>'
              '<div class="vr"><span>Ordine collegato</span><b>n. 412</b></div></div>')
    card = (f'<div class="acc-card"><div class="qz-h"><small>Da controllare prima di salvare</small><b>DDT n. 2417 · Fornitore Spa</b></div>'
            f'<div class="vf">{doc}{fields}</div><div class="vbt"><span class="c2">Correggi</span><span class="c1">Conferma</span></div></div>')
    return (f'<div style="position:relative">{card}'
            + chip("L'ultima parola resta a te", "good", "right:-16px; top:-28px", True) + '</div>')


def v_cta_test():
    card = ('<div class="acc-card"><div class="qz-h"><small>Il tuo test</small><b>I lavori che tornano ogni settimana</b></div>'
            '<div class="ws-r h"><span>Lavoro</span><span>Ogni quanto</span><span>Sì su 5</span></div>'
            '<div class="ws-r ex"><span>Inserire i DDT</span><span>ogni giorno</span><span>5 / 5</span></div>'
            + "".join('<div class="ws-r"><span class="bl"></span><span class="bl"></span><span class="bl"></span></div>' for _ in range(3)) + '</div>')
    return card


# ---------- impiantisti: foto dei lavori fatte bene col telefono ----------

CORAL = "#FF8F6B"

VCSS += """
.ph { position: relative; border-radius: 24px; overflow: hidden; background: #0b1122; flex: none;
  box-shadow: 0 34px 80px rgba(0,0,0,.55), 0 0 0 1.5px rgba(255,143,107,.38), 0 0 120px rgba(255,143,107,.16); }
.ph > svg { display: block; width: 100%; height: 100%; }
.ph .tag { position: absolute; left: 16px; top: 16px; z-index: 3; font-family: 'Martian Mono', monospace; font-size: 17px; letter-spacing: .14em; font-weight: 700;
  padding: 9px 13px; border-radius: 10px; background: rgba(5,7,20,.8); color: #fff; }
.ph .tag.ko { color: #FF8FA3; } .ph .tag.ok { color: #5BE3BD; }
.ph .exif { position: absolute; right: 14px; bottom: 12px; z-index: 3; font-family: 'Martian Mono', monospace; font-size: 13px; color: rgba(255,255,255,.92); background: rgba(0,0,0,.5); padding: 5px 9px; border-radius: 7px; }
.tilt > svg { transform: rotate(6deg) scale(1.22); }
.cam-top { height: 74px; background: #000; display: flex; align-items: flex-end; justify-content: space-between; padding: 0 22px 10px; color: #fff; font-size: 12px; font-weight: 700; }
.cam-top .hdr { border: 1.5px solid #fff; border-radius: 5px; padding: 1px 5px; font-size: 10px; letter-spacing: .05em; }
.cam-vf { position: relative; height: 382px; overflow: hidden; background: #000; }
.cam-vf > svg { position: absolute; inset: 0; width: 100%; height: 100%; transform: rotate(-8deg) scale(1.3); }
.cam-vf .grid { position: absolute; inset: 0; background:
  linear-gradient(90deg, transparent 33%, rgba(255,255,255,.42) 33% 33.4%, transparent 33.4% 66.4%, rgba(255,255,255,.42) 66.4% 66.8%, transparent 66.8%),
  linear-gradient(transparent 33%, rgba(255,255,255,.42) 33% 33.3%, transparent 33.3% 66.5%, rgba(255,255,255,.42) 66.5% 66.8%, transparent 66.8%); }
.cam-vf .lvl { position: absolute; left: 50%; top: 50%; width: 130px; height: 3px; margin-left: -65px; }
.cam-vf .lvl i { position: absolute; top: 0; height: 3px; width: 34px; background: #fff; border-radius: 2px; }
.cam-vf .lvl i.r { right: 0; }
.cam-vf .lvl b { position: absolute; left: 30px; right: 30px; top: 0; height: 3px; background: #facc15; transform: rotate(-8deg); border-radius: 2px; }
.cam-vf .fbox { position: absolute; left: 50%; top: 62%; width: 84px; height: 84px; margin: -42px; border: 2px solid #facc15; }
.cam-bot { position: absolute; left: 0; right: 0; bottom: 0; top: 456px; background: #000; color: #fff; }
.cam-modes { display: flex; justify-content: center; gap: 18px; font-size: 11.5px; font-weight: 700; letter-spacing: .06em; padding-top: 12px; color: rgba(255,255,255,.7); }
.cam-modes .on { color: #facc15; }
.cam-row { display: flex; justify-content: space-between; align-items: center; padding: 10px 28px 0; }
.cam-row .th { width: 42px; height: 42px; border-radius: 8px; overflow: hidden; border: 1.5px solid rgba(255,255,255,.5); }
.cam-row .th svg { width: 100%; height: 100%; display: block; }
.cam-row .sh { width: 64px; height: 64px; border-radius: 50%; border: 4px solid #fff; padding: 4px; }
.cam-row .sh i { display: block; width: 100%; height: 100%; border-radius: 50%; background: #fff; }
.cam-row .fl { width: 42px; height: 42px; border-radius: 50%; background: rgba(255,255,255,.18); display: flex; align-items: center; justify-content: center; }
.lens { position: absolute; width: 330px; height: 330px; border-radius: 50%; overflow: hidden; border: 8px solid #fff; z-index: 5; background: #fff;
  box-shadow: 0 30px 70px rgba(0,0,0,.6), 0 0 0 4px rgba(255,143,107,.6), 0 0 90px rgba(255,143,107,.3); }
.lens svg { width: 100%; height: 100%; display: block; }
.lens-h { position: absolute; width: 34px; height: 150px; border-radius: 17px; background: linear-gradient(90deg, #4a5366, #1f2533); z-index: 4; transform: rotate(-42deg); box-shadow: 0 20px 40px rgba(0,0,0,.5); }
.zoomsrc { position: absolute; z-index: 4; border: 3px dashed #FF8F6B; border-radius: 12px; box-shadow: 0 0 0 9999px rgba(5,7,20,.22); }
.wk-card { margin: 6px 12px 10px; border-radius: 16px; overflow: hidden; border: 1px solid #eef0f3; background: #fff; }
.wk-card .pic { height: 150px; overflow: hidden; } .wk-card .pic svg { width: 100%; height: 100%; display: block; }
.wk-card .cp { padding: 10px 13px 12px; } .wk-card .cp b { display: block; font-size: 15.5px; letter-spacing: -0.01em; }
.wk-card .cp small { display: block; font-size: 12px; color: #6b7280; margin-top: 3px; }
.wk-card .cp .tags { display: flex; gap: 6px; margin-top: 7px; }
.wk-card .cp .tags span { font-size: 10.5px; font-weight: 700; padding: 4px 8px; border-radius: 999px; background: #fff1ec; color: #c2410c; }
.fold { position: absolute; width: 330px; background: #fff; border-radius: 22px; overflow: hidden; color: #0f172a; z-index: 6;
  box-shadow: 0 30px 70px rgba(0,0,0,.55), 0 0 0 1.5px rgba(255,143,107,.45), 0 0 80px rgba(255,143,107,.18); }
.fold .fh { display: flex; align-items: center; gap: 14px; padding: 16px 18px; background: #fff7f3; border-bottom: 1px solid #fde3d8; font-size: 17px; font-weight: 700; line-height: 1.2; letter-spacing: -0.01em; }
.fold .fh svg { flex: none; }
.fold .fr { display: flex; align-items: center; gap: 12px; padding: 11px 18px; font-size: 15px; font-family: 'Martian Mono', monospace; color: #334155; border-bottom: 1px solid #f5f6f8; }
.fold .fr:last-child { border-bottom: 0; }
.fold .fr i { width: 34px; height: 34px; border-radius: 7px; flex: none; overflow: hidden; } .fold .fr i svg { width: 100%; height: 100%; display: block; }
.okmsg { position: absolute; z-index: 6; width: 380px; background: #ece5dd; border-radius: 22px; padding: 14px; color: #111827; font-size: 17px; line-height: 1.35;
  box-shadow: 0 24px 60px rgba(0,0,0,.55), 0 0 0 1.5px rgba(255,143,107,.45); display: flex; flex-direction: column; gap: 8px; }
.okmsg .b { background: #dcf8c6; border-radius: 14px 14px 4px 14px; padding: 9px 12px; align-self: flex-end; max-width: 92%; }
.okmsg .b.in { background: #fff; border-radius: 4px 14px 14px 14px; align-self: flex-start; font-weight: 600; }
.okmsg .b small { display: block; text-align: right; font-size: 11px; color: #6b7280; margin-top: 2px; font-weight: 400; }
"""

WIRES = ["#7c4a1e", "#2563eb", "#6b7280", "#111827"]


def svg_quadro(messy=False, u="q", vb="0 0 400 500"):
    """Quadro elettrico visto di fronte: in ordine (canaline, etichette) o vecchio e aggrovigliato."""
    import random
    rnd = random.Random(11)
    d = (f'<defs><linearGradient id="{u}w" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eef0f2"/><stop offset="1" stop-color="#c7ccd3"/></linearGradient>'
         f'<radialGradient id="{u}v" cx=".5" cy=".45" r=".75"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".62"/></radialGradient>'
         f'<linearGradient id="{u}l" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".28"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>')
    s = f'<rect width="400" height="500" fill="url(#{u}w)"/>'
    s += '<rect x="46" y="30" width="308" height="440" rx="16" fill="#8f98a3"/>'
    s += f'<rect x="56" y="40" width="288" height="420" rx="9" fill="{"#e6dfcd" if messy else "#f2f4f6"}"/>'
    if not messy:
        labels = [["GENERALE", "", "LUCI", "PRESE", "CUCINA", "FORNO", "LAVAT.", "BOX", "GIARD."],
                  ["CLIMA", "PdC", "BOLL.", "FV", "ACCUM.", "AUTO", "CALD.", "SPD", "RIS."],
                  ["SALA", "CAMERE", "BAGNI", "STUDIO", "CANT.", "SCALE", "TAPP.", "EST.", "RIS."]]
        for r in range(3):
            y0 = 52 + r * 136
            s += f'<rect x="66" y="{y0}" width="268" height="24" rx="3" fill="#b7bec7"/>'
            s += "".join(f'<rect x="{sx}" y="{y0 + 4}" width="5" height="16" rx="1" fill="#a1a9b3"/>' for sx in range(72, 330, 12))
            s += f'<rect x="62" y="{y0 + 70}" width="276" height="10" fill="#c3c9d0"/>'
            i = 0
            while i < 9:
                x = 70 + i * 29
                w = 56 if (r == 0 and i == 0) else 27
                for k in range(2 if w > 30 else 1):
                    cx = x + 13 + k * 29
                    s += f'<line x1="{cx}" y1="{y0 + 24}" x2="{cx}" y2="{y0 + 46}" stroke="{WIRES[(i + k + r) % 4]}" stroke-width="3.2"/>'
                s += f'<rect x="{x}" y="{y0 + 44}" width="{w}" height="70" rx="3" fill="#fbfcfd" stroke="#cfd5dc" stroke-width="1.5"/>'
                s += f'<circle cx="{x + w / 2:.1f}" cy="{y0 + 52}" r="3" fill="#9aa3ad"/><circle cx="{x + w / 2:.1f}" cy="{y0 + 106}" r="3" fill="#9aa3ad"/>'
                s += f'<rect x="{x + w / 2 - 5:.1f}" y="{y0 + 68}" width="10" height="20" rx="2" fill="{"#1d4ed8" if w > 30 else "#1f2937"}"/>'
                if w > 30:
                    s += f'<circle cx="{x + 44}" cy="{y0 + 96}" r="5" fill="#facc15"/>'
                i += 2 if w > 30 else 1
            s += f'<rect x="68" y="{y0 + 117}" width="264" height="14" fill="#fff" stroke="#e2e6ea"/>'
            for j, lab in enumerate(labels[r]):
                if lab:
                    cx = 70 + j * 29 + (28 if (r == 0 and j == 0) else 13.5)
                    s += (f'<text x="{cx}" y="{y0 + 127.5}" font-size="6.4" font-weight="700" text-anchor="middle" '
                          f'font-family="Instrument Sans" fill="#334155">{lab}</text>')
        s += f'<rect width="400" height="500" fill="url(#{u}l)"/>'
    else:
        for r, y0 in enumerate([118, 268]):
            s += f'<rect x="62" y="{y0 + 26}" width="276" height="10" fill="#b5ab95"/>'
            for i in range(9):
                if (r, i) in [(0, 3), (1, 6), (1, 7)]:
                    s += f'<rect x="{70 + i * 29}" y="{y0}" width="27" height="70" fill="#2f2a22" opacity=".85"/>'
                    continue
                dy = rnd.randint(-4, 4)
                col = rnd.choice(["#efe6cc", "#f4f1e8", "#e8dcbc"])
                x = 70 + i * 29
                s += f'<rect x="{x}" y="{y0 + dy}" width="27" height="70" rx="3" fill="{col}" stroke="#bcb09a" stroke-width="1.5"/>'
                s += f'<rect x="{x + 8}" y="{y0 + dy + 25}" width="10" height="20" rx="2" fill="#3a3530"/>'
        for _ in range(30):
            x1, y1 = rnd.randint(60, 340), rnd.choice([rnd.randint(100, 130), rnd.randint(250, 280), rnd.randint(330, 360)])
            x2, y2 = rnd.randint(30, 370), rnd.randint(40, 480)
            c1 = (rnd.randint(0, 400), rnd.randint(0, 500))
            c2 = (rnd.randint(0, 400), rnd.randint(0, 500))
            col = rnd.choice(WIRES + ["#a3a635", "#dc2626", "#7c4a1e"])
            s += (f'<path d="M{x1} {y1} C{c1[0]} {c1[1]}, {c2[0]} {c2[1]}, {x2} {y2}" stroke="{col}" stroke-width="{rnd.choice([3, 3.5, 4])}" '
                  f'fill="none" stroke-linecap="round"/>')
        s += '<g fill="#f8fafc" stroke="#9ca3af"><rect x="210" y="208" width="22" height="12" rx="2"/><rect x="120" y="380" width="22" height="12" rx="2"/></g>'
        s += '<path d="M300 420 q20 30 6 62" stroke="#111827" stroke-width="4" fill="none"/><circle cx="306" cy="482" r="4" fill="#f59e0b"/>'
        s += f'<rect width="400" height="500" fill="#6b4a16" opacity=".12"/><rect width="400" height="500" fill="url(#{u}v)"/>'
    return f'<svg viewBox="{vb}" preserveAspectRatio="xMidYMid slice">{d}{s}</svg>'


def svg_pompa(messy=False, u="p", vb="0 0 400 500"):
    """Unità esterna di una pompa di calore sul muro: pulita e in luce, o con scala, scatole e attrezzi in controluce."""
    d = (f'<defs><linearGradient id="{u}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1e7d6"/><stop offset="1" stop-color="#d8c8ac"/></linearGradient>'
         f'<linearGradient id="{u}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c4beb2"/><stop offset="1" stop-color="#a29b8f"/></linearGradient>'
         f'<linearGradient id="{u}c" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#bcd8ec"/><stop offset="1" stop-color="#eef6fb"/></linearGradient>'
         f'<linearGradient id="{u}l" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff8e6" stop-opacity=".45"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/></linearGradient>'
         f'<radialGradient id="{u}x" cx=".12" cy=".22" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
         f'<filter id="{u}s" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="7"/></filter></defs>')
    s = f'<rect width="400" height="412" fill="url(#{u}w)"/>'
    s += f'<rect x="-10" y="40" width="122" height="172" fill="#8a8f98"/><rect x="0" y="50" width="102" height="152" fill="url(#{u}c)"/>'
    s += '<line x1="51" y1="50" x2="51" y2="202" stroke="#8a8f98" stroke-width="5"/><rect x="-14" y="210" width="130" height="10" fill="#e7e5e4"/>'
    s += f'<rect y="404" width="400" height="8" fill="#c7b9a1"/><rect y="412" width="400" height="88" fill="url(#{u}g)"/>'
    s += '<g stroke="#9a9387" stroke-width="2"><line x1="0" y1="446" x2="400" y2="446"/><line x1="0" y1="478" x2="400" y2="478"/>'
    s += "".join(f'<line x1="{x}" y1="412" x2="{x - 14}" y2="500"/>' for x in (70, 150, 230, 310, 390)) + '</g>'
    s += '<rect x="338" y="0" width="24" height="300" fill="#f5f5f4" stroke="#d6d3d1" stroke-width="2"/><rect x="310" y="276" width="52" height="24" fill="#f5f5f4" stroke="#d6d3d1" stroke-width="2"/>'
    s += f'<rect x="90" y="240" width="244" height="164" rx="10" fill="#000" opacity=".22" filter="url(#{u}s)"/>'
    s += '<rect x="76" y="224" width="244" height="164" rx="10" fill="#f8f9fa" stroke="#d1d5db" stroke-width="2"/>'
    s += '<rect x="76" y="224" width="244" height="12" rx="6" fill="#eceef1"/>'
    s += '<circle cx="160" cy="306" r="64" fill="#e3e7ec" stroke="#a8b0ba" stroke-width="3"/>'
    s += "".join(f'<circle cx="160" cy="306" r="{r}" fill="none" stroke="#b8c0c9" stroke-width="2"/>' for r in (50, 36, 22))
    s += '<g stroke="#b8c0c9" stroke-width="2"><line x1="96" y1="306" x2="224" y2="306"/><line x1="160" y1="242" x2="160" y2="370"/></g><circle cx="160" cy="306" r="9" fill="#9aa3ad"/>'
    s += "".join(f'<line x1="248" y1="{y}" x2="304" y2="{y}" stroke="#d5dae0" stroke-width="4" stroke-linecap="round"/>' for y in range(252, 366, 11))
    s += '<rect x="252" y="372" width="40" height="8" rx="2" fill="#d1d5db"/><rect x="320" y="280" width="20" height="14" fill="#1f2937"/>'
    s += '<rect x="92" y="388" width="36" height="10" fill="#6b7280"/><rect x="268" y="388" width="36" height="10" fill="#6b7280"/>'
    if messy:
        s += '<g stroke="#8e959e" stroke-width="2" fill="#b8bec6"><polygon points="20,500 30,500 82,150 72,150"/><polygon points="70,500 80,500 132,150 122,150"/></g>'
        s += "".join(f'<line x1="{26 + (500 - y) * 0.148:.0f}" y1="{y}" x2="{76 + (500 - y) * 0.148:.0f}" y2="{y}" stroke="#8e959e" stroke-width="6"/>' for y in range(470, 160, -46))
        s += '<g transform="rotate(-5 310 380)"><rect x="268" y="338" width="84" height="54" fill="#c08d56" stroke="#8a5f33" stroke-width="2"/><rect x="268" y="360" width="84" height="8" fill="#ddb680"/></g>'
        s += '<rect x="246" y="396" width="128" height="94" fill="#b7834c" stroke="#8a5f33" stroke-width="2"/><rect x="246" y="432" width="128" height="10" fill="#d9b07a"/>'
        s += '<rect x="134" y="440" width="96" height="46" rx="6" fill="#dc2626"/><rect x="134" y="452" width="96" height="5" fill="#991b1b"/><path d="M162 440 v-10 h40 v10" stroke="#111827" stroke-width="5" fill="none"/>'
        s += '<circle cx="96" cy="472" r="24" stroke="#111" stroke-width="9" fill="none"/><circle cx="96" cy="472" r="9" stroke="#111" stroke-width="4" fill="none"/>'
        s += '<g fill="#fafaf9"><rect x="40" y="430" width="16" height="10" transform="rotate(20 48 435)"/><rect x="226" y="482" width="20" height="9"/><rect x="372" y="470" width="14" height="9"/></g>'
        s += f'<rect width="400" height="500" fill="#0f0a05" opacity=".46"/><rect width="400" height="500" fill="url(#{u}x)"/>'
    else:
        s += f'<rect width="400" height="500" fill="url(#{u}l)"/>'
    return f'<svg viewBox="{vb}" preserveAspectRatio="xMidYMid slice">{d}{s}</svg>'


def svg_casa(u="h", vb="0 0 480 340", marks=True):
    """Villetta con fotovoltaico, auto e passante: volto, targa e civico sfocati."""
    d = (f'<defs><linearGradient id="{u}k" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#86bdee"/><stop offset="1" stop-color="#dcefff"/></linearGradient>'
         f'<linearGradient id="{u}p" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a4aa8"/><stop offset="1" stop-color="#16296b"/></linearGradient>'
         f'<filter id="{u}b" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="2.6"/></filter></defs>')
    s = f'<rect width="480" height="294" fill="url(#{u}k)"/><circle cx="420" cy="50" r="20" fill="#fff3b0"/>'
    s += '<ellipse cx="34" cy="214" rx="46" ry="52" fill="#3f6b47"/><ellipse cx="452" cy="212" rx="48" ry="56" fill="#4f7d55"/><ellipse cx="404" cy="236" rx="30" ry="30" fill="#5b8a60"/>'
    s += '<rect x="110" y="140" width="260" height="136" fill="#efe3cf" stroke="#d8c7aa" stroke-width="2"/>'
    s += '<polygon points="90,146 140,78 340,78 390,146" fill="#9a3f2c"/><rect x="86" y="143" width="308" height="8" fill="#7d3021"/>'
    xl = lambda y: 90 + (146 - y) / 68 * 50
    xr = lambda y: 390 - (146 - y) / 68 * 50
    for r in range(2):
        yt, yb = 88 + r * 27, 88 + r * 27 + 24
        lt, rt, lb, rb = xl(yt) + 20, xr(yt) - 20, xl(yb) + 20, xr(yb) - 20
        for c in range(7):
            a, b = c / 7, (c + 1) / 7
            p = [(lt + (rt - lt) * a + 1, yt), (lt + (rt - lt) * b - 1, yt), (lb + (rb - lb) * b - 1, yb), (lb + (rb - lb) * a + 1, yb)]
            s += '<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="url(#{u}p)" stroke="#a9c7ff" stroke-width="1"/>'
            s += f'<line x1="{(p[0][0] + p[3][0]) / 2:.1f}" y1="{(yt + yb) / 2:.1f}" x2="{(p[1][0] + p[2][0]) / 2:.1f}" y2="{(yt + yb) / 2:.1f}" stroke="#3d5fc4" stroke-width=".8"/>'
    s += '<polygon points="150,88 205,88 175,139 120,139" fill="#fff" opacity=".13"/>'
    for x in (140, 288):
        s += (f'<rect x="{x - 14}" y="170" width="13" height="62" fill="#4d7c5a"/><rect x="{x + 53}" y="170" width="13" height="62" fill="#4d7c5a"/>'
              f'<rect x="{x}" y="170" width="52" height="62" fill="#fff"/><rect x="{x + 4}" y="174" width="44" height="54" fill="#cfe3f1"/>'
              f'<line x1="{x + 26}" y1="174" x2="{x + 26}" y2="228" stroke="#fff" stroke-width="3"/>')
    s += '<rect x="218" y="196" width="44" height="80" fill="#6b4226"/><circle cx="254" cy="238" r="3" fill="#e5c07b"/>'
    s += f'<g filter="url(#{u}b)"><rect x="270" y="206" width="24" height="17" rx="2" fill="#1d4ed8" stroke="#fff" stroke-width="1.5"/>'
    s += '<text x="282" y="219" font-size="11" font-weight="700" fill="#fff" text-anchor="middle" font-family="Instrument Sans">12</text></g>'
    s += '<rect x="60" y="262" width="360" height="18" fill="#d6d3d1"/><rect x="60" y="258" width="360" height="5" fill="#a8a29e"/>'
    s += '<rect y="280" width="480" height="14" fill="#cbd5e1"/><rect y="294" width="480" height="46" fill="#64748b"/>'
    s += '<line x1="0" y1="322" x2="480" y2="322" stroke="#f8fafc" stroke-width="3" stroke-dasharray="22 16"/>'
    # passante
    s += '<rect x="352" y="232" width="26" height="52" rx="10" fill="#334155"/><rect x="354" y="282" width="9" height="18" fill="#1e293b"/><rect x="367" y="282" width="9" height="18" fill="#1e293b"/>'
    s += f'<g filter="url(#{u}b)"><circle cx="365" cy="220" r="13" fill="#e0b48f"/><path d="M352 216 a13 13 0 0 1 26 0 z" fill="#3b2a1e"/></g>'
    # auto vista da dietro
    s += '<rect x="52" y="286" width="22" height="18" rx="3" fill="#111"/><rect x="138" y="286" width="22" height="18" rx="3" fill="#111"/>'
    s += '<polygon points="58,252 74,222 138,222 152,252" fill="#a11b1b"/><polygon points="66,249 78,227 134,227 145,249" fill="#9fb7c9"/>'
    s += '<rect x="40" y="248" width="132" height="42" rx="10" fill="#b91c1c"/><rect x="44" y="258" width="22" height="9" rx="2" fill="#fca5a5"/><rect x="146" y="258" width="22" height="9" rx="2" fill="#fca5a5"/>'
    s += '<rect x="40" y="284" width="132" height="8" rx="3" fill="#7f1d1d"/>'
    s += f'<g filter="url(#{u}b)"><rect x="82" y="266" width="48" height="13" fill="#fff" stroke="#111" stroke-width=".8"/><rect x="82" y="266" width="6" height="13" fill="#1d4ed8"/>'
    s += '<text x="109" y="276" font-size="8.5" font-weight="700" fill="#111" text-anchor="middle" font-family="Instrument Sans">AB123CD</text></g>'
    if marks:
        for x, y, w, h in [(76, 260, 60, 25), (264, 200, 36, 29), (346, 201, 38, 38)]:
            s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="none" stroke="{CORAL}" stroke-width="2.2" stroke-dasharray="5 4"/>'
        for x, y in [(78, 247), (258, 187), (338, 188)]:
            s += (f'<rect x="{x}" y="{y}" width="52" height="13" rx="6.5" fill="{CORAL}"/>'
                  f'<text x="{x + 26}" y="{y + 9.5}" font-size="8" font-weight="700" fill="#2a0e04" text-anchor="middle" font-family="Instrument Sans" letter-spacing=".6">SFOCATO</text>')
    return f'<svg viewBox="{vb}" preserveAspectRatio="xMidYMid slice">{d}{s}</svg>'


def photo(svg, w, h, tag="", tag_cls="", exif="", cls=""):
    t = f'<span class="tag {tag_cls}">{tag}</span>' if tag else ""
    e = f'<span class="exif">{exif}</span>' if exif else ""
    return f'<div class="ph {cls}" style="width:{w}px;height:{h}px">{svg}{t}{e}</div>'


FOLDER = ('<svg width="40" height="34" viewBox="0 0 40 34"><path d="M2 6a3 3 0 0 1 3-3h10l4 4h16a3 3 0 0 1 3 3v19a3 3 0 0 1-3 3H5a3 3 0 0 1-3-3z" fill="#f6b73c"/>'
          '<path d="M2 12h36v17a3 3 0 0 1-3 3H5a3 3 0 0 1-3-3z" fill="#fcd06b"/></svg>')


def v_cover_foto():
    flip = ('<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><path d="M4 9a8 8 0 0 1 14-3l2 2M20 15a8 8 0 0 1-14 3l-2-2"/>'
            '<path d="M20 4v4h-4M4 20v-4h4"/></svg>')
    inner = ('<div class="cam-top"><span>⚡ OFF</span><span class="hdr">HDR</span></div>'
             f'<div class="cam-vf">{svg_pompa(True, "pc")}<div class="grid"></div><div class="lvl"><i></i><b></b><i class="r"></i></div><div class="fbox"></div></div>'
             '<div class="cam-bot"><div class="cam-modes"><span>VIDEO</span><span class="on">FOTO</span><span>RITRATTO</span></div>'
             f'<div class="cam-row"><span class="th">{svg_quadro(True, "pt")}</span><span class="sh"><i></i></span><span class="fl">{flip}</span></div></div>')
    return (f'<div style="position:relative">{phone(inner, 330, 600)}'
            + chip("Storta", "bad", "left:-200px; top:110px", True)
            + chip("Poca luce", "bad", "right:-230px; top:230px", True)
            + chip("Piena di attrezzi", "bad", "left:-320px; top:380px", True) + '</div>')


def v_prima_dopo():
    a = photo(svg_quadro(True, "qa"), 400, 500, "PRIMA", "ko", "12 ott · 08:14")
    b = photo(svg_quadro(False, "qb"), 400, 500, "DOPO", "ok", "14 ott · 17:40")
    return (f'<div style="position:relative"><div class="pair" style="gap:36px;align-items:center">{a}{b}</div>'
            + chip("Stessa inquadratura", "good", "left:50%; transform:translateX(-50%); bottom:-66px", True) + '</div>')


def v_ordine():
    a = photo(svg_pompa(True, "oa"), 400, 500, "✕ COSÌ NO", "ko", cls="tilt")
    b = photo(svg_pompa(False, "ob"), 400, 500, "✓ COSÌ SÌ", "ok")
    return (f'<div style="position:relative"><div class="pair" style="gap:36px;align-items:center">{a}{b}</div>'
            + chip("Scala e scatoloni in vista", "bad", "left:-10px; bottom:-30px", True)
            + chip("Luce del giorno", "good", "right:-10px; bottom:-30px", True) + '</div>')


def v_dettaglio():
    ph = photo(svg_quadro(False, "da"), 420, 525, exif="dettaglio · 17:42")
    lens = f'<div class="lens" style="left:440px; top:70px">{svg_quadro(False, "dz", "118 86 112 112")}</div>'
    src = '<div class="zoomsrc" style="left:124px; top:90px; width:118px; height:118px"></div>'
    return (f'<div style="position:relative; width:800px; height:525px"><div style="position:absolute; left:0; top:0">{ph}</div>{src}'
            f'<div class="lens-h" style="left:735px; top:345px"></div>{lens}'
            + chip("Etichette leggibili", "good", "left:470px; top:440px", True) + '</div>')


def v_privacy():
    ph = photo(svg_casa("pv"), 860, 609)
    msg = ('<div class="okmsg" style="right:-24px; top:-60px"><div class="b">Posso mettere sul sito le foto del tuo impianto? Senza indirizzo né targhe.<small>18:02 ✓✓</small></div>'
           '<div class="b in">Certo, nessun problema!<small>18:05</small></div></div>')
    return f'<div style="position:relative">{ph}{msg}</div>'


def v_didascalia():
    c1 = (f'<div class="wk-card"><div class="pic">{svg_pompa(False, "g1", "40 170 340 190")}</div><div class="cp"><b>Pompa di calore 8 kW</b>'
          '<small>Villetta · Legnano · novembre 2026</small><div class="tags"><span>Riscaldamento</span><span>Clima</span></div></div></div>')
    c2 = (f'<div class="wk-card"><div class="pic">{svg_casa("g2", "70 60 340 190", False)}</div><div class="cp"><b>Fotovoltaico 6 kW con accumulo</b>'
          '<small>Casa singola · Busto Arsizio · ottobre 2026</small></div></div>')
    inner = imp_header() + '<div class="mtitle">Lavori realizzati</div>' + c1 + c2
    rows = [("01-prima.jpg", svg_pompa(True, "f1")), ("02-dopo.jpg", svg_pompa(False, "f2")), ("03-dettaglio.jpg", svg_pompa(False, "f3", "90 240 140 140"))]
    fold = (f'<div class="fold" style="left:-350px; top:70px"><div class="fh">{FOLDER}<span>2026-11 Legnano<br>pompa di calore</span></div>'
            + "".join(f'<div class="fr"><i>{sv}</i>{n}</div>' for n, sv in rows) + '</div>')
    return (f'<div style="position:relative">{phone(inner, 330, 620)}{fold}'
            + chip("Capisce subito cosa fai", "good", "right:-300px; top:330px", True) + '</div>')


def v_cta_foto():
    return todo(["Foto prima di iniziare", "Foto finale dallo stesso punto", "Zona di lavoro in ordine", "Luce del giorno, obiettivo pulito",
                 "Primo piano del dettaglio", "Niente volti, targhe, civici", "Permesso del cliente e didascalia"], CORAL)


VISUALS = {name[2:]: fn for name, fn in globals().items() if name.startswith("v_") and callable(fn)}
