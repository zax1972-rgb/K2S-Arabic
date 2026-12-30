"""Makes this site from the Arabic section of SchoolTilaawah (zax1972-rgb/tilaawah-web, folder learn/).
Same topics, recaps, games, quizzes, pictures and recordings, but on its own: every year and every topic open,
progress kept only on the device, and nothing linked to a school, a class or the behaviour tracker.
Usage: python3 build.py <path to the learn folder> <path to the fonts folder>"""
import os, re, shutil, sys
src, fonts = sys.argv[1], sys.argv[2]
out = os.path.dirname(os.path.abspath(__file__))
h = open(os.path.join(src, 'index.html'), encoding='utf-8').read()

def rep(a, b, n=1):
    global h
    if h.count(a) != n: sys.exit(f'build: expected {n}x {a[:60]!r}, found {h.count(a)} — the school version changed; update build.py')
    h = h.replace(a, b)

rep('<title>SchoolTilaawah · Learn</title>', '<title>Arabic · Learn</title>')
rep('href="../img/icon-192.png"', 'href="icon.png"')
rep('url(../fonts/Amiri-Regular.ttf)', 'url(fonts/Amiri-Regular.ttf)')
rep('src="../img/stamp.png"', 'src="stamp.png"')
rep("new URLSearchParams(location.search).get('s') === 'is' ? 'is' : 'ar'", "'ar'")          # Arabic only
rep('const ALL = TEACHER || EX;', 'const ALL = true;')                                         # every year, every topic open
rep("else location.href = '../index.html';", 'else history.back();')
rep('your teacher will add them soon', 'more are coming soon')
rep('<script src="rec.js" defer></script>\n', '')                                  # the teacher's recording studio stays in the school app
rep('</body>', open(os.path.join(out, 'visitors.html'), encoding='utf-8').read() + '</body>')     # this site's own visitor count
# progress under its own names on this device, never shared with the school app
h, n = re.subn(r"(['\"])qr\.(\w+)", r"\1arl.\2", h)
if not n: sys.exit('build: no storage names found')
# the notes about the school app at the top of the script
h = re.sub(r'/\* SchoolTilaawah · Arabic and Islamic Studies\..*?\*/', '/* Arabic: every topic has a one-page recap, then games and quizzes. Progress is kept on this device only. */', h, count=1, flags=re.S)
for bad in ('SchoolTilaawah', 'Fruitful', 'Noor'):
    if bad.lower() in h.lower(): sys.exit(f'build: {bad!r} is still in the page')
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(h)
for f in ('arabic.json', 'pics.json'): shutil.copy(os.path.join(src, f), os.path.join(out, f))
for d in ('pics', 'audio'):
    shutil.rmtree(os.path.join(out, d), ignore_errors=True); shutil.copytree(os.path.join(src, d), os.path.join(out, d))
os.makedirs(os.path.join(out, 'fonts'), exist_ok=True)
shutil.copy(os.path.join(fonts, 'Amiri-Regular.ttf'), os.path.join(out, 'fonts', 'Amiri-Regular.ttf'))
print('built')
