import sys, pathlib, shutil
sys.path.insert(0, '/home/claude/rebrand'); import brand
H = pathlib.Path('/home/claude'); O = H/'rebrand'/'out'
if O.exists(): shutil.rmtree(O)
for slug in ['s1-bps','s2-pain','s3-symptoms','s4-mi','s5-exercise','s6-together']:
    s = (H/'pace-learning-m1'/slug/'index.html').read_text()
    (O/'m1'/slug).mkdir(parents=True); (O/'m1'/slug/'index.html').write_text(brand.workshop(s))
for r in ['pace-tendinopathy-workshop','pace-diabetes-workshop']:
    s = (H/r/'index.html').read_text()
    (O/r).mkdir(parents=True); (O/r/'index.html').write_text(brand.workshop(s))
print('ok')

# ---------- hub ----------
import json
LOGO_NAVY = brand.LOGO.replace('fill="#FFFFFF"', 'fill="currentColor"').replace('role="img" aria-label="Pace Health"', 'role="img" aria-label="Pace Health"')
figs = ''.join(brand.figure(k, 'f'+str(i)) for i, k in enumerate(['reach', 'balance', 'cheer']))
HUB_CSS = """
.top .brand{gap:0}
.top .brand .ph-logo svg{height:19px}
.ph-prod{font-family:var(--f-display);font-weight:700;font-size:19px;letter-spacing:-.02em;color:#fff}
@media (max-width:760px){.ph-prod{font-size:17px;padding-left:10px;border-left:1px solid rgba(255,255,255,.28)}}
.top .avatar{background:#DAF1FF;color:#0C144F;font-family:var(--f-body);font-weight:700}
.mod .num{color:var(--head)}
.btn.onnavy{background:#FFFFFF;color:#0C144F}
.person .avatar{color:var(--on-accent)}
.next{border-left-color:var(--bblue)}
.principles .n{color:var(--orange-ink);font-weight:700}
.hero .ph-figs{position:absolute;right:clamp(12px,4vw,56px);bottom:0;display:flex;align-items:flex-end;gap:clamp(10px,2vw,26px);color:#DAF1FF;pointer-events:none}
.hero .ph-fig{height:clamp(84px,13vw,170px);width:auto}
.hero .ph-fig.f1{height:clamp(92px,14vw,184px)}
.hero h1,.hero p,.hero .row,.hero .eyebrow{position:relative;z-index:1}
@media (min-width:901px){.hero h1,.hero p{max-width:min(58%,620px)}.hero .ph-fig{height:clamp(84px,11vw,150px)}.hero .ph-fig.f1{height:clamp(92px,12vw,162px)}}
@media (max-width:900px){.hero{padding-bottom:140px}.hero .ph-figs{right:16px;bottom:16px}.hero .ph-fig,.hero .ph-fig.f1{height:96px}}
.cert .ph-cert-logo{color:var(--head);display:block;margin:0 auto}
.cert .ph-cert-logo svg{height:26px;width:auto}
"""
def hub(s, trial):
    s = brand.strip_fonts(s)
    s = brand.add_css(s, HUB_CSS)
    s = s.replace('<a class="brand" href="#journey" aria-label="PACE Learning home"><span><b>PACE Learning</b><span>PACE Health</span></span></a>',
                  '<a class="brand" href="#journey" aria-label="Pace Health · PACE Learning home"><span class="ph-logo">' + brand.LOGO.replace(' role="img" aria-label="Pace Health"', ' aria-hidden="true"') + '</span><b class="ph-prod">Learning</b></a>')
    s = s.replace("document.querySelector('.brand').insertAdjacentHTML('afterbegin', MARK);", '')
    i = s.find('<svg class="arc"'); j = s.find('</svg>', i) + 6
    s = s[:i] + '<span class="ph-figs" aria-hidden="true">' + figs + '</span>' + s[j:]
    s = s.replace('class="seal">${I.seal}</span><span class="eyebrow">PACE Health · PACE Learning</span>',
                  'class="ph-cert-logo">' + LOGO_NAVY + '</span><span class="eyebrow">PACE Learning</span>')
    s = brand.name(s)
    if not trial:
        s = s.replace('<script>window.PACE_TRIAL=true;</script>', '').replace('<title>PACE Learning · Module 1</title>', '<title>PACE Learning</title>')
    return s
src = (H/'pace-learning-m1'/'index.html').read_text()
(O/'hub-trial').mkdir(); (O/'hub-trial'/'index.html').write_text(hub(src, True))
(O/'hub-artifact').mkdir(); (O/'hub-artifact'/'index.html').write_text(hub(src, False))
print('hub ok')
