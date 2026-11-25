import pathlib, shutil, re
H = pathlib.Path('/home/claude')
out = pathlib.Path(__file__).parent / 'site'
if out.exists(): shutil.rmtree(out)
out.mkdir()
bridge = (pathlib.Path(__file__).parent / 'bridge.js').read_text()
W = [('s1-bps','m1s1','m1-s1-bps','m1-s1','quiz','Session 1'),('s2-pain','m1s2','m1-s2-pain','m1-s2','quiz','Session 2'),
     ('s3-symptoms','m1s3','m1-s3-symptoms','m1-s3','quiz','Session 3'),('s4-mi','m1s4','m1-s4-mi','m1-s4','quiz','Session 4'),
     ('s5-exercise','m1s5','m1-s5-exercise','m1-s5','tt','Session 5'),('s6-together','m1s6','m1-s6-together','m1-s6','c6','Session 6')]
for slug, src, wid, pid, rule, title in W:
    html = (H/src/'index-standalone.html').read_text()
    cfg = f'<script>window.PACE_WORKSHOP={{id:"{wid}",prefix:"pace-{pid}-",rule:"{rule}",min:2,title:"{title}"}};</script><script>{bridge}</script>'
    # run before the workshop's own script so its saves are seen
    i = html.find('<script')
    html = html[:i] + cfg + html[i:]
    (out/slug).mkdir(); (out/slug/'index.html').write_text(html)
hub = (H/'pace-hub'/'index.html').read_text()
hub = hub.replace('<title>PACE Learning</title>', '<title>PACE Learning · Module 1</title>')
hub = hub.replace('<body>', '<body><script>window.PACE_TRIAL=true;</script>', 1)
(out/'index.html').write_text(hub)
(out/'.nojekyll').write_text('')
shutil.copy(pathlib.Path(__file__).parent/'README.md', out/'README.md')
print(sorted(p.relative_to(out).as_posix() for p in out.rglob('*') if p.is_file()))
