import re, pathlib, json
D = pathlib.Path(__file__).parent
FONT = (D/'satoshi.b64').read_text().strip()
CSS = (D/'brand.css').read_text().replace('@@FONT@@', FONT)
LOGO = (D/'logo-white.svg').read_text()
G = json.loads((D/'graphics.json').read_text())

def strip_fonts(s):
    s = re.sub(r'<link[^>]+fonts\.googleapis\.com/css2[^>]*>\s*', '', s)
    s = re.sub(r'<link rel="preconnect" href="https://fonts\.(googleapis|gstatic)\.com"[^>]*>\s*', '', s)
    return s

def add_css(s, extra=''):
    tag = '<style id="pace-brand">' + CSS + extra + '</style>'
    if 'id="pace-brand"' in s:
        return re.sub(r'<style id="pace-brand">.*?</style>', lambda m: tag, s, flags=re.S)
    i = s.find('<script')
    return s[:i] + tag + s[i:]

def name(s):
    return s.replace('PACE Health', 'Pace Health').replace('PACE HEALTH', 'PACE HEALTH')

def workshop(s):
    s = strip_fonts(s)
    s = add_css(s)
    s = s.replace('<div class="brand"><span class="eyebrow">PACE Health · ',
                  '<span class="ph-logo">' + LOGO + '</span><div class="brand"><span class="eyebrow">', 1)
    return name(s)

def strip_bridge(s):
    return re.sub(r'<script>window\.PACE_WORKSHOP=.*?</script><script>/\* PACE Learning bridge.*?</script>', '', s, count=1, flags=re.S)

def figure(key, cls='', fill='currentColor', h=None):
    g = G[key]
    return f'<svg class="ph-fig {cls}" viewBox="0 0 {g["w"]} {g["h"]}" aria-hidden="true" focusable="false"><path fill="{fill}" d="{g["d"]}"/></svg>'
