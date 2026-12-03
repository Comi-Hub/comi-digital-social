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


VISUALS = {name[2:]: fn for name, fn in globals().items() if name.startswith("v_") and callable(fn)}
