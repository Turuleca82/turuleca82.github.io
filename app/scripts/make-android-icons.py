# Genera los iconos de lanzador de Android a partir del icono de la web.
# Uso (desde app/): python3 scripts/make-android-icons.py public/icons android-icons
import sys, os
from PIL import Image, ImageDraw
src_dir, out = sys.argv[1], sys.argv[2]
mask = Image.open(os.path.join(src_dir, 'icon-maskable-512.png')).convert('RGBA')
square = Image.open(os.path.join(src_dir, 'icon-512.png')).convert('RGBA')
bg = mask.getpixel((5, 5))
dens = {'mdpi': 1, 'hdpi': 1.5, 'xhdpi': 2, 'xxhdpi': 3, 'xxxhdpi': 4}
for d, f in dens.items():
    p = os.path.join(out, 'res', f'mipmap-{d}'); os.makedirs(p, exist_ok=True)
    legacy = round(48 * f)
    sq = square.resize((legacy, legacy), Image.LANCZOS)
    sq.save(os.path.join(p, 'ic_launcher.png'))
    m = Image.new('L', (legacy, legacy), 0); ImageDraw.Draw(m).ellipse((0, 0, legacy - 1, legacy - 1), fill=255)
    rnd = Image.new('RGBA', (legacy, legacy), (0, 0, 0, 0)); rnd.paste(mask.resize((legacy, legacy), Image.LANCZOS), (0, 0), m)
    rnd.save(os.path.join(p, 'ic_launcher_round.png'))
    layer = round(108 * f)
    # Capa de adelante: el icono "maskable" ocupa 82,5 de 108 dp, asi su zona
    # segura (80%) queda dentro de la zona segura de Android (66 dp).
    inner = round(82.5 * f)
    fg = Image.new('RGBA', (layer, layer), (0, 0, 0, 0))
    off = (layer - inner) // 2
    fg.paste(mask.resize((inner, inner), Image.LANCZOS), (off, off))
    fg.save(os.path.join(p, 'ic_launcher_foreground.png'))
    Image.new('RGBA', (layer, layer), bg).save(os.path.join(p, 'ic_launcher_background.png'))
a = os.path.join(out, 'res', 'mipmap-anydpi-v26'); os.makedirs(a, exist_ok=True)
xml = '''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@mipmap/ic_launcher_background"/>
    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>
</adaptive-icon>
'''
for n in ('ic_launcher.xml', 'ic_launcher_round.xml'):
    open(os.path.join(a, n), 'w').write(xml)
print('ok', bg)
