"""Profil animasyonu. Yazilari degistir, sonra:  pip install pillow && python make_banner.py"""
import math, random
from PIL import Image, ImageDraw

# --- Degistirebilecegin kisim (satir basina en fazla 13 karakter, en fazla 3 satir) ---
SCREEN_1 = [("HI! I'M OZAN", "w"), ("WELCOME TO", "w"), ("MY GITHUB", "y")]
SCREEN_2 = [("I BUILD", "w"), ("WEBSITES", "y"), ("& ROBOTS", "m")]
NAME = "OZAN"                      # masanin onunde yazan isim
HAIR, SKIN = "#17161c", "#dda283"  # sac ve ten rengi
SHIRT, FOLD = "#2a2d3a", "#4a5066" # tisort ve kivrim rengi
STUBBLE = "#5a4038"                # kisa sakal rengi
GLASSES, BEARD = False, True       # gozluk / biyik-sakal
OUT = "banner.gif"
# ---------------------------------------------------------------------------------------

W, H, SCALE, FPS = 200, 156, 5, 20
G = 146  # masa cizgisi
C = dict(o="#1c1830", body="#3f8efc", hi="#8cc4ff", sh="#2a5fc4", dk="#1f4391",
         scr="#0b1b2e", scr2="#10263d", w="#e8f4ff", y="#ffd166", m="#7cf5c4",
         r="#ff5d73", g1="#8892a6", g2="#5b647a", g3="#3a4154")
F = {
"A":"01110 10001 10001 11111 10001 10001 10001","B":"11110 10001 10001 11110 10001 10001 11110",
"C":"01110 10001 10000 10000 10000 10001 01110","D":"11110 10001 10001 10001 10001 10001 11110",
"E":"11111 10000 10000 11110 10000 10000 11111","F":"11111 10000 10000 11110 10000 10000 10000",
"G":"01110 10001 10000 10111 10001 10001 01110","H":"10001 10001 10001 11111 10001 10001 10001",
"I":"01110 00100 00100 00100 00100 00100 01110","J":"00111 00010 00010 00010 00010 10010 01100",
"K":"10001 10010 10100 11000 10100 10010 10001","L":"10000 10000 10000 10000 10000 10000 11111",
"M":"10001 11011 10101 10101 10001 10001 10001","N":"10001 11001 10101 10011 10001 10001 10001",
"O":"01110 10001 10001 10001 10001 10001 01110","P":"11110 10001 10001 11110 10000 10000 10000",
"Q":"01110 10001 10001 10001 10101 10010 01101","R":"11110 10001 10001 11110 10100 10010 10001",
"S":"01111 10000 10000 01110 00001 00001 11110","T":"11111 00100 00100 00100 00100 00100 00100",
"U":"10001 10001 10001 10001 10001 10001 01110","V":"10001 10001 10001 10001 10001 01010 00100",
"W":"10001 10001 10001 10101 10101 11011 10001","X":"10001 10001 01010 00100 01010 10001 10001",
"Y":"10001 10001 01010 00100 00100 00100 00100","Z":"11111 00001 00010 00100 01000 10000 11111",
"0":"01110 10001 10011 10101 11001 10001 01110","1":"00100 01100 00100 00100 00100 00100 01110",
"2":"01110 10001 00001 00110 01000 10000 11111","3":"11110 00001 00001 01110 00001 00001 11110",
"4":"00010 00110 01010 10010 11111 00010 00010","5":"11111 10000 11110 00001 00001 10001 01110",
"6":"01110 10000 10000 11110 10001 10001 01110","7":"11111 00001 00010 00100 01000 01000 01000",
"8":"01110 10001 10001 01110 10001 10001 01110","9":"01110 10001 10001 01111 00001 00001 01110",
"!":"00100 00100 00100 00100 00100 00000 00100","?":"01110 10001 00001 00110 00100 00000 00100",
"'":"00100 00100 01000 00000 00000 00000 00000","&":"01100 10010 10100 01000 10101 10010 01101",
".":"00000 00000 00000 00000 00000 01100 01100",",":"00000 00000 00000 00000 00100 00100 01000",
"-":"00000 00000 00000 11111 00000 00000 00000","+":"00000 00100 00100 11111 00100 00100 00000",
"/":"00001 00001 00010 00100 01000 10000 10000"," ":"00000 "*7}

def box(d, x0, y0, x1, y1, fill, cut=2):
    """Koseleri basamakli kutu."""
    for i in range(cut + 1):
        d.rectangle([x0 + cut - i, y0 + i, x1 - cut + i, y1 - i], fill=fill)

def glyph(d, x, y, ch, col):
    for r, row in enumerate(F.get(ch, F["?"]).split()):
        for c, b in enumerate(row):
            if b == "1": d.point((x + c, y + r), fill=col)

def wheel(d, cx, cy, a):
    d.ellipse([cx-11, cy-11, cx+11, cy+11], fill=C["o"])
    d.ellipse([cx-9, cy-9, cx+9, cy+9], fill=C["g3"])
    d.ellipse([cx-6, cy-6, cx+6, cy+6], fill=C["g1"])
    for k in range(3):
        t = a + k * math.pi / 3
        dx, dy = round(5*math.cos(t)), round(5*math.sin(t))
        d.line([cx-dx, cy-dy, cx+dx, cy+dy], fill=C["g3"])
    d.rectangle([cx-1, cy-1, cx+1, cy+1], fill=C["y"])

def arm(d, sx, sy, hx, hy):
    d.line([sx, sy, hx, hy], fill=C["o"], width=7)
    d.line([sx, sy, hx, hy], fill=C["g1"], width=3)
    box(d, hx-5, hy-5, hx+5, hy+5, C["o"], 2)
    box(d, hx-3, hy-3, hx+3, hy+3, C["y"], 1)

def face(d, cx, cy, mode, look=0):
    m = C["m"]
    for s in (-1, 1):
        x = cx + s*17 + look
        if mode == "blink": d.rectangle([x-4, cy-3, x+4, cy-2], fill=m)
        elif mode == "happy":
            for i in range(6):
                for q in (-1, 1): d.rectangle([x+q*i, cy-9+i, x+q*i, cy-7+i], fill=m)
        elif mode == "wow": box(d, x-5, cy-11, x+5, cy+1, m, 2)
        else:
            box(d, x-4, cy-10, x+4, cy+2, m, 1)
            d.rectangle([x+1, cy-8, x+2, cy-6], fill=C["w"])
    x = cx + look
    if mode == "wow": box(d, x-3, cy+7, x+3, cy+13, m, 1)
    else:
        d.rectangle([x-5, cy+10, x+5, cy+11], fill=m)
        d.rectangle([x-7, cy+8, x-6, cy+9], fill=m); d.rectangle([x+6, cy+8, x+7, cy+9], fill=m)
        if mode == "happy": d.rectangle([x-3, cy+12, x+3, cy+13], fill=C["r"])

CODE = [(0,[(5,"r"),(8,"y")]), (3,[(4,"hi"),(9,"w")]), (3,[(7,"m"),(3,"w"),(5,"y")]),
        (6,[(5,"r"),(7,"w")]), (6,[(9,"m")]), (3,[(6,"hi"),(8,"y")]), (0,[(4,"r")])]

def coder(d, X, Y, i):
    """Ekranin icindeki sahne: bilgisayarda kod yazan kisi (84x39 piksel)."""
    def R(x0, y0, x1, y1, c): d.rectangle([X+x0, Y+y0, X+x1, Y+y1], fill=c)
    # arkada ahsap dolap
    R(1, 0, 83, 38, "#8f6038"); R(0, 1, 84, 37, "#8f6038")
    for x in (2, 29, 56):
        R(x, 0, x, 30, "#6b4426"); R(x+25, 0, x+25, 30, "#6b4426"); R(x+3, 2, x+22, 2, "#6b4426")
        R(x+3, 2, x+3, 28, "#6b4426"); R(x+22, 2, x+22, 28, "#b07c4b")
    # monitor ve yazilan kod
    R(64, 25, 68, 29, C["g2"]); R(59, 28, 73, 29, C["g1"])
    R(51, 1, 82, 25, C["o"]); R(52, 2, 81, 24, C["g2"]); R(53, 3, 80, 23, C["scr"])
    left = i * 2.2; px = py = None
    for k, (ind, segs) in enumerate(CODE):
        x, y = 55 + ind, 4 + k*3 - (k > 5)*0
        for ln, col in segs:
            w = int(min(ln, left))
            if w > 0: R(x, y, x+w-1, y, C[col]); px, py = x+w, y
            left -= ln; x += ln + 1
            if left <= 0: break
        if left <= 0: break
    if px and (i//4) % 2 == 0: R(px+1, py-1, px+1, py+1, C["w"])
    # oyuncu koltugu ve govde
    R(1, 12, 8, 30, C["o"]); R(2, 13, 6, 30, C["g3"]); R(3, 15, 3, 28, C["g2"])
    R(8, 21, 27, 30, C["o"]); R(10, 20, 25, 20, C["o"])
    R(9, 22, 26, 30, SHIRT); R(11, 21, 24, 21, SHIRT)
    b = 1 if (i//10) % 2 else 0
    # kafa
    def P(x0, y0, x1, y1, c): R(x0, y0+b, x1, y1+b, c)
    P(14, 17, 21, 20, SKIN); P(14, 19, 20, 20, "#b97f64")
    if i >= 40:   # kameraya doner, goz kirpar
        P(10, 3, 26, 14, C["o"]); P(11, 1, 25, 18, C["o"]); P(9, 9, 27, 13, C["o"])
        P(10, 10, 26, 12, SKIN); P(12, 5, 24, 17, SKIN)
        P(12, 2, 24, 5, HAIR); P(11, 3, 12, 8, HAIR); P(24, 3, 25, 8, HAIR)
        P(13, 6, 14, 6, HAIR); P(16, 6, 18, 6, HAIR); P(17, 7, 17, 7, HAIR); P(23, 6, 23, 6, HAIR)
        for x, y in ((13, 2), (16, 3), (19, 2), (22, 3), (14, 4), (20, 4)): P(x, y, x+1, y, "#565a68")
        P(14, 8, 16, 8, HAIR); P(20, 8, 22, 8, HAIR); P(13, 9, 13, 9, HAIR); P(23, 9, 23, 9, HAIR)
        P(14, 10, 14, 11, C["w"]); P(15, 10, 16, 11, C["o"])
        if 49 <= i < 55: P(20, 11, 22, 11, C["o"])
        else: P(20, 10, 21, 11, C["o"]); P(22, 10, 22, 11, C["w"])
        P(18, 10, 18, 12, "#efbea2"); P(17, 13, 19, 13, "#b97f64")
        if BEARD:
            P(12, 13, 12, 15, STUBBLE); P(24, 13, 24, 15, STUBBLE); P(13, 15, 13, 17, STUBBLE); P(23, 15, 23, 17, STUBBLE)
            P(14, 17, 22, 17, HAIR); P(17, 16, 19, 16, STUBBLE)
            P(15, 14, 21, 14, HAIR); P(14, 15, 14, 15, HAIR); P(22, 15, 22, 15, HAIR)
        P(16, 15, 20, 15, "#b5605a")
        if GLASSES:
            for q in (13, 19): P(q, 9, q+4, 9, C["g1"]); P(q, 12, q+4, 12, C["g1"]); P(q, 9, q, 12, C["g1"]); P(q+4, 9, q+4, 12, C["g1"])
        P(10, 12, 11, 12, "#ffffff"); P(11, 13, 11, 13, "#ffffff"); P(25, 12, 26, 12, "#ffffff"); P(25, 13, 25, 13, "#ffffff")
    else:         # yandan, monitore bakar
        P(10, 3, 26, 15, C["o"]); P(12, 1, 24, 18, C["o"]); P(26, 10, 27, 14, C["o"]); P(28, 12, 28, 13, C["o"])
        P(14, 6, 25, 17, SKIN); P(26, 11, 26, 13, SKIN); P(27, 12, 27, 13, SKIN); P(26, 7, 26, 9, C["o"])
        # kisa sac: ustu dolgun, yanlari kisa
        P(12, 2, 24, 5, HAIR); P(11, 3, 25, 5, HAIR); P(11, 6, 15, 9, HAIR); P(11, 10, 13, 12, HAIR)
        P(16, 6, 18, 6, HAIR); P(21, 6, 24, 6, HAIR); P(22, 7, 23, 7, HAIR)
        for x, y in ((14, 2), (17, 3), (20, 2), (22, 3), (13, 4), (18, 5)): P(x, y, x+1, y, "#565a68")
        P(20, 9, 24, 9, HAIR)
        if BEARD:
            P(14, 13, 15, 15, STUBBLE); P(14, 16, 24, 17, STUBBLE); P(19, 17, 24, 17, HAIR)
            P(23, 16, 25, 16, STUBBLE); P(21, 14, 25, 14, HAIR); P(21, 15, 21, 15, HAIR)
        P(23, 15, 25, 15, "#b5605a")
        if i % 30 in (20, 21): P(22, 11, 24, 11, C["o"])
        else: P(22, 11, 22, 12, C["w"]); P(23, 11, 24, 12, C["o"])
        if GLASSES:
            P(20, 10, 25, 10, C["g1"]); P(20, 13, 25, 13, C["g1"]); P(17, 11, 20, 11, C["g1"]); P(20, 10, 20, 13, C["g1"]); P(25, 10, 25, 13, C["g1"])
        P(15, 9, 17, 13, "#b97f64"); P(15, 9, 16, 12, SKIN); P(16, 11, 17, 12, "#ffffff"); P(17, 13, 17, 14, "#ffffff")  # kulak, kablosuz kulaklik
    # masa, klavye, kollar
    R(0, 30, 84, 37, "#4b3a52"); R(1, 38, 83, 38, "#4b3a52"); R(0, 30, 84, 30, "#7a6484")
    R(33, 28, 49, 29, C["o"]); R(34, 28, 48, 28, C["g1"])
    u, v = ((0, 1), (1, 0), (0, 0), (1, 1))[(i//2) % 4]
    for hx, up in ((44, v), (37, u)):
        d.line([X+23, Y+27, X+hx-1, Y+27-up], fill=C["o"], width=5)
        d.line([X+23, Y+27, X+hx-1, Y+27-up], fill=SKIN, width=3)
        R(hx-1, 25-up, hx+2, 27-up, SKIN)
    d.line([X+16, Y+24, X+24, Y+27], fill=C["o"], width=7); d.line([X+16, Y+24, X+24, Y+27], fill=SHIRT, width=5)
    d.line([X+14, Y+22, X+23, Y+25], fill=FOLD)
    x = X + 42 - (len(NAME)*6-1)//2
    for ch in NAME: glyph(d, x, Y+31, ch, C["w"]); x += 6

def static(d, X, Y, i):
    """Kanal degistirme efekti."""
    rnd = random.Random(i)
    for y in range(1, 38):
        for x in range(1, 84, 3):
            q = rnd.randrange(11)
            if q < 5: d.rectangle([X+x, Y+y, X+x+2, Y+y], fill=C[("g3","g2","g1","m","w")[q]])

def mug(d, x):
    d.rectangle([x+11, G-12, x+16, G-4], fill=C["o"]); d.rectangle([x+12, G-10, x+14, G-6], fill=C["r"])
    d.rectangle([x+12, G-9, x+12, G-7], fill=C["o"])
    d.rectangle([x-1, G-16, x+12, G-1], fill=C["o"]); d.rectangle([x, G-14, x+11, G-2], fill=C["r"])
    d.rectangle([x, G-14, x+1, G-2], fill="#ff97a5"); d.rectangle([x+1, G-15, x+10, G-15], fill=C["g2"])

def frame(i, hop=0, tilt=0, roll=0.0, mode="open", text=None, n=0, cursor=False, wave=None, scroll=0, items=(), look=0, scene=None):
    im = Image.new("RGB", (W, H), KEY); d = ImageDraw.Draw(im)
    d.rectangle([12, G, W-13, G+1], fill=C["g2"])
    for k in range(-1, 9):                       # masa dokusu, surerken kayar
        x = 12 + k*24 - scroll % 24
        a, b = max(12, x), min(W-13, x+7)
        if a <= b: d.rectangle([a, G+4, b, G+4], fill=C["g3"])
    for fn, x in items:
        if -40 < x < W: fn(d, x)
    d.rectangle([0, 0, 11, H], fill=KEY); d.rectangle([W-12, 0, W, H], fill=KEY)
    cx, y = 100, G - hop
    if text is None and mode == "happy" and scroll and hop == 0:
        for k, yy in enumerate((y-60, y-40, y-22)):
            x = 26 - (scroll*2 + k*9) % 14; d.rectangle([x, yy, x+9, yy], fill=C["g1"])
    # kollar
    lh = (cx-40, y-18) if not hop else (cx-46, y-34)
    rh = (cx+40, y-18) if not hop else (cx+46, y-34)
    if wave is not None: rh = (cx+58 + round(4*math.sin(wave)), y-50 + round(2*abs(math.cos(wave))))
    arm(d, cx-24, y-29, *lh); arm(d, cx+24, y-29, *rh)
    # govde
    box(d, cx-28, y-38, cx+28, y-9, C["o"], 3); box(d, cx-26, y-36, cx+26, y-11, C["body"], 2)
    d.rectangle([cx-24, y-15, cx+24, y-12], fill=C["sh"]); d.rectangle([cx-24, y-35, cx-23, y-16], fill=C["hi"])
    box(d, cx-13, y-31, cx+13, y-21, C["o"], 1)
    for k, col in enumerate(("r", "y", "m")):
        on = (i // 5) % 3 == k
        d.rectangle([cx-9+k*7, y-28, cx-6+k*7, y-24], fill=C[col] if on else C["g3"])
    wheel(d, cx-19, y-11, roll); wheel(d, cx+19, y-11, roll)
    # kafa
    hy = y + tilt; t, b = hy-98, hy-39
    d.rectangle([cx-7, b, cx+7, b+3], fill=C["g3"])
    for s in (-1, 1):
        a = sorted((cx+s*50, cx+s*58)); box(d, a[0], t+19, a[1], t+40, C["o"], 2)
        a = sorted((cx+s*51, cx+s*56)); box(d, a[0], t+21, a[1], t+38, C["y"], 1)
    d.rectangle([cx+27, t-9, cx+30, t], fill=C["o"]); d.rectangle([cx+28, t-9, cx+29, t], fill=C["g1"])
    box(d, cx+24, t-15, cx+33, t-7, C["o"], 2); box(d, cx+26, t-13, cx+31, t-9, C["r"] if (i//10) % 2 else "#8f3346", 1)
    box(d, cx-52, t, cx+52, b, C["o"], 5); box(d, cx-50, t+2, cx+50, b-2, C["body"], 4)
    d.rectangle([cx-45, t+3, cx+45, t+4], fill=C["hi"]); d.rectangle([cx-49, t+7, cx-48, b-8], fill=C["hi"])
    d.rectangle([cx-45, b-5, cx+45, b-3], fill=C["sh"]); d.rectangle([cx+48, t+7, cx+49, b-8], fill=C["sh"])
    st, sb = t+8, b-8
    box(d, cx-44, st, cx+44, sb, C["dk"], 3); box(d, cx-42, st+2, cx+42, sb-2, C["scr"], 2)
    for yy in range(st+4, sb-3, 3): d.rectangle([cx-41, yy, cx+41, yy], fill=C["scr2"])
    if scene: scene[0](d, cx-42, st+2, scene[1])
    elif text is None: face(d, cx, (st+sb)//2, mode, look)
    else:
        left = n; x = yy = None
        y0 = (st+sb)//2 - (len(text)*12-5)//2
        for r, (line, col) in enumerate(text):
            yy = y0 + r*12; x = cx - (len(line)*6-1)//2
            for ch in line[:left]: glyph(d, x, yy, ch, C[col]); x += 6
            if left <= len(line): break
            left -= len(line)
        if cursor: d.rectangle([x, yy, x+4, yy+6], fill=C["w"])
    return im

KEY = "#ff00ff"
def build():
    fr = []; add = lambda **k: fr.append(frame(len(fr), **k))
    for i in range(46):                                   # selam
        add(mode="blink" if i in (8, 9, 10) else "happy" if i > 16 else "open", wave=i*.55 if i > 12 else None)
    for T in (SCREEN_1, SCREEN_2):                        # yazi
        total = sum(len(l) for l, _ in T)
        for i in range(4): add(text=T, n=0, cursor=True)
        for n in range(1, total+1): add(text=T, n=n, cursor=True)
        for i in range(30): add(text=T, n=total, cursor=(i//6) % 2 == 0)
    for i in range(3): add(scene=(static, i))
    for i in range(64): add(scene=(coder, i))             # 3 saniye kod yazma
    for i in range(3): add(scene=(static, i+3))
    N = 97; sp = 4; s = 0                                 # surus: fincanin ustunden atlar
    for i in range(N):
        v = round(sp * min(1, i/12, (N-1-i)/12)); s += v
        mx = 250 - s
        p = (i - 32) / 25; hop = round(26*4*p*(1-p)) if 0 < p < 1 else 0
        mode = "wow" if 24 <= i < 44 else "happy"
        add(hop=hop, tilt=2 if i in (57, 58, 59) else (i//3) % 2 if v and not hop else 0, roll=s/9, mode=mode,
            scroll=s, items=((mug, mx),), look=3 if 12 < i < 24 else 0)
    for i in range(12): add(mode="blink" if i in (5, 6) else "open", scroll=s)
    return fr  # kayma toplami 24'un kati olunca dongu puruzsuz: s % 24 = 0

if __name__ == "__main__":
    fr = build()
    strip = Image.new("RGB", (W, H*len(fr)))
    for k, f in enumerate(fr): strip.paste(f, (0, k*H))
    cols = [c for _, c in strip.getcolors(256) if c != (255, 0, 255)]
    pal = Image.new("P", (1, 1)); flat = [255, 0, 255] + [v for c in cols for v in c]
    pal.putpalette(flat + flat[3:6]*(256 - len(flat)//3))
    out = [f.quantize(palette=pal, dither=0).resize((W*SCALE, H*SCALE), 0) for f in fr]
    out[0].save(OUT, save_all=True, append_images=out[1:], duration=1000//FPS, loop=0, transparency=0, disposal=2, optimize=False)
    print(len(fr), "kare")
