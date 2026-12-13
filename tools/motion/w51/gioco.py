import math, subprocess, sys, wave
import numpy as np, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FD = '/home/claude/reagenta-social/tools/motion/fonts/'
NAVY, MAG, PAPER, BLUE = (10, 26, 87), (255, 46, 99), (244, 241, 234), (44, 98, 220)
OK, AMBER, GREY = (18, 150, 104), (246, 190, 60), (196, 201, 214)
INTRO, ROUND, OUTRO = 2.6, 4.6, 4.0
T = INTRO + 4 * ROUND + OUTRO

def font(size, mono=False, wt=b'Bold'):
    f = ImageFont.truetype(FD + ('plex.ttf' if mono else 'sg.ttf'), size)
    if not mono:
        try: f.set_variation_by_name(wt)
        except Exception: pass
    return f
F = {k: font(*v) for k, v in dict(h=(104,), h2=(76,), v=(120,), s=(46,), m=(40, True), t=(34, True), q=(170,)).items()}
logo = Image.open(FD + 'logo_dark.png').convert('RGBA')
LOGO_S = logo.resize((430, round(430 * logo.height / logo.width)), Image.LANCZOS)
LOGO_B = logo.resize((720, round(720 * logo.height / logo.width)), Image.LANCZOS)

clamp = lambda x: max(0.0, min(1.0, x))
out3 = lambda x: 1 - (1 - clamp(x)) ** 3
def back(x):
    x = clamp(x) - 1; return 1 + 2.7 * x ** 3 + 1.7 * x ** 2
def src(c, col, a=1): c.set_source_rgba(col[0] / 255, col[1] / 255, col[2] / 255, a)
def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    for cx, cy, a in ((x+w-r, y+r, -90), (x+w-r, y+h-r, 0), (x+r, y+h-r, 90), (x+r, y+r, 180)):
        c.arc(cx, cy, r, math.radians(a), math.radians(a + 90))
    c.close_path()
def box(c, x, y, w, h, r, col, a=1):
    rrect(c, x, y, w, h, r); src(c, col, a); c.fill()

def label(c, x, y, w, h, code):
    box(c, x, y, w, h, 12, (255, 255, 255)); rrect(c, x, y, w, h, 12); src(c, NAVY, .35); c.set_line_width(3); c.stroke()
    bx = x + 22
    for i in range(34):
        bw = 3 + (i * 7 + code) % 5
        if bx + bw > x + w - 22: break
        if i % 2 == 0: box(c, bx, y + h * .2, bw, h * .44, 0, NAVY)
        bx += bw + 2
    for i in range(3): box(c, x + 22 + i * (w - 44) / 3, y + h * .76, (w - 80) / 3, 9, 4, NAVY, .55)

def container(c, cx, base, t, kind, scale=1.0):
    """kind: 'tappo' etichetta sul tappo, 'storto' tappo chiuso male, 'ok', 'attesa'"""
    c.save(); c.translate(cx, base); c.scale(scale, scale)
    c.save(); c.scale(1, .12); c.arc(0, 0, 210, 0, 2 * math.pi); src(c, NAVY, .16); c.fill(); c.restore()
    # liquido con onda
    c.save(); rrect(c, -150, -430, 300, 430, 44); c.clip()
    src(c, AMBER, .92); c.move_to(-160, -250)
    for i in range(33):
        x = -160 + i * 10
        c.line_to(x, -250 + 9 * math.sin(x / 45 + t * 5))
    c.line_to(160, 0); c.line_to(-160, 0); c.close_path(); c.fill()
    for i in range(7):
        yy = -((t * 40 + i * 53) % 230); src(c, (255, 255, 255), .45); c.arc(-100 + i * 33, yy - 8, 4 + i % 3, 0, 7); c.fill()
    c.restore()
    rrect(c, -150, -430, 300, 430, 44); src(c, (255, 255, 255), .22); c.fill_preserve(); src(c, NAVY); c.set_line_width(9); c.stroke()
    for i in range(6):
        box(c, 92, -380 + i * 56, 40 if i % 2 == 0 else 24, 7, 3, NAVY, .5)
    box(c, -122, -400, 26, 360, 13, (255, 255, 255), .55)
    if kind != 'tappo': label(c, -112, -215, 190, 150, 3)
    # tappo
    c.save()
    if kind == 'storto': c.translate(14, -26); c.rotate(math.radians(13))
    box(c, -128, -462, 256, 40, 8, NAVY, .9)
    box(c, -168, -560, 336, 108, 24, MAG)
    for i in range(13): box(c, -148 + i * 24, -548, 8, 84, 4, (255, 255, 255), .28)
    if kind == 'tappo': label(c, -105, -590, 210, 104, 9)
    c.restore()
    if kind == 'storto':
        for i in range(3):
            p = (t * .9 + i / 3) % 1; x = 160 + 6 * i; y = -440 + 440 * p * p
            src(c, AMBER); c.arc(x, y, 14, 0, 7); c.fill(); c.move_to(x - 13, y - 5); c.line_to(x, y - 38); c.line_to(x + 13, y - 5); c.fill()
        c.save(); c.translate(190, -4); c.scale(1, .2); src(c, AMBER, .85); c.arc(0, 0, 62, 0, 7); c.fill(); c.restore()
    c.restore()

def clockface(c, x, y, hours):
    src(c, (255, 255, 255)); c.arc(x, y, 112, 0, 7); c.fill_preserve(); src(c, NAVY); c.set_line_width(12); c.stroke()
    for i in range(12):
        a = i * math.pi / 6; src(c, NAVY); c.set_line_width(5)
        c.move_to(x + 86 * math.sin(a), y - 86 * math.cos(a)); c.line_to(x + 98 * math.sin(a), y - 98 * math.cos(a)); c.stroke()
    for ang, L, wd, col in ((hours / 12, 58, 13, NAVY), (hours % 1, 86, 8, MAG)):
        a = ang * 2 * math.pi; src(c, col); c.set_line_width(wd); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x, y); c.line_to(x + L * math.sin(a), y - L * math.cos(a)); c.stroke()

def conveyor(c, offset):
    box(c, -20, 1300, 1120, 74, 20, NAVY)
    c.save(); c.rectangle(0, 1310, W, 26); c.clip()
    for i in range(-2, 22):
        x = i * 64 + offset % 64; src(c, (255, 255, 255), .22); c.move_to(x, 1310); c.line_to(x + 26, 1310); c.line_to(x + 8, 1336); c.line_to(x - 18, 1336); c.fill()
    c.restore()
    for i in range(9):
        x = 60 + i * 120; src(c, GREY); c.arc(x, 1400, 30, 0, 7); c.fill(); src(c, NAVY); c.set_line_width(7)
        a = offset / 30
        c.move_to(x - 20 * math.cos(a), 1400 - 20 * math.sin(a)); c.line_to(x + 20 * math.cos(a), 1400 + 20 * math.sin(a)); c.stroke()

def text(d, xy, s, f, col, a=1, anchor='mm'):
    if a > .01: d.text(xy, s, font=F[f], fill=col + (int(255 * clamp(a)),), anchor=anchor)

KINDS = ['tappo', 'storto', 'ok', 'attesa']
VERD = [('DA RIFARE', MAG, 'Etichetta sul tappo:', 'va sul contenitore'),
        ('DA RIFARE', MAG, 'Tappo chiuso male:', 'il campione perde'),
        ('IDONEO', OK, 'Tappo chiuso,', 'etichetta al posto giusto'),
        ('DA RIFARE', MAG, 'In attesa oltre i tempi', 'della procedura')]
STAMP = 2.55

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    src(c, PAPER); c.paint()
    for gx in range(0, W + 1, 90): box(c, gx, 0, 2, H, 0, NAVY, .05)
    for gy in range(0, H + 1, 90): box(c, 0, gy, W, 2, 0, NAVY, .05)
    texts = []; i = int((t - INTRO) // ROUND) if t >= INTRO else -1; u = t - INTRO - i * ROUND if i >= 0 else t
    shake = 0
    if 0 <= i < 4 and 0 <= u - STAMP < .3: shake = math.sin((u - STAMP) * 90) * 16 * (1 - (u - STAMP) / .3)
    c.save(); c.translate(shake, shake * .6)
    if i < 0:
        conveyor(c, t * 90)
        for k, kd in enumerate(KINDS):
            p = back((t - .15 - k * .18) / .5)
            if p > 0: container(c, 165 + k * 250, 1300 - (1 - p) * 500, t + k, kd if kd != 'attesa' else 'ok', .52)
        texts += [((540, 470), '4 campioni.', 'h', NAVY, out3(t / .3)), ((540, 600), 'Quanti ne rifai?', 'h', MAG, out3((t - .5) / .3)),
                  ((540, 1600), 'Sei in accettazione.', 's', NAVY, out3((t - 1) / .3))]
    elif i < 4:
        x = 540 - (1 - out3(u / .65)) * 900 + (clamp((u - 4.15) / .45) ** 3) * 900
        conveyor(c, x * 1.0 + i * 900)
        kind = KINDS[i]
        container(c, x, 1300, t, kind)
        if kind == 'attesa':
            a = out3((u - .5) / .4)
            if a > 0:
                hrs = 7 + 1 / 6 + 6.5 * out3((u - .7) / 1.6)
                clockface(c, 885, 830, hrs)
                box(c, 60, 770, 270, 120, 18, (255, 255, 255)); texts += [((195, 808), 'RACCOLTO', 't', NAVY, a), ((195, 854), '07:10', 'm', MAG, a)]
                texts += [((885, 985), '%02d:%02d' % (int(hrs), int((hrs % 1) * 60)), 'm', NAVY, a)]
        # laser di scansione
        if .7 < u < STAMP:
            yy = 720 + 560 * (.5 - .5 * math.cos((u - .7) * 4.2))
            box(c, 300, yy - 10, 480, 20, 10, MAG, .18); box(c, 300, yy - 2, 480, 5, 2, MAG)
            for bx, by, sx, sy in ((300, 700, 1, 1), (780, 700, -1, 1), (300, 1290, 1, -1), (780, 1290, -1, -1)):
                box(c, bx - (0 if sx > 0 else 70), by - 5, 70, 10, 5, NAVY); box(c, bx - 5, by - (0 if sy > 0 else 70), 10, 70, 5, NAVY)
        # conto alla rovescia
        if .75 < u < STAMP:
            left = clamp((STAMP - u) / 1.8); box(c, 190, 1480, 700, 26, 13, NAVY, .12); box(c, 190, 1480, max(26, 700 * left), 26, 13, MAG)
            texts += [((540, 1565), 'idoneo o da rifare?', 's', NAVY, 1)]
        texts += [((540, 420), 'Campione ' + 'ABCD'[i], 'h', NAVY, out3((u - .1) / .25) * (1 - clamp((u - 4.2) / .3)))]
    # gettoni punteggio
    if 0 <= i < 4:
        for k in range(4):
            done = k < i or (k == i and u >= STAMP); col = VERD[k][1] if done else GREY
            r = 30 + (14 * (1 - out3((u - STAMP) / .4)) if k == i and done else 0)
            src(c, col); c.arc(375 + k * 110, 560, r, 0, 7); c.fill()
            if done:
                src(c, (255, 255, 255)); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); px = 375 + k * 110
                if VERD[k][0] == 'IDONEO': c.move_to(px - 13, 561); c.line_to(px - 3, 572); c.line_to(px + 15, 549)
                else: c.move_to(px - 11, 549); c.line_to(px + 11, 571); c.move_to(px + 11, 549); c.line_to(px - 11, 571)
                c.stroke()
    if i >= 4:
        v = t - INTRO - 4 * ROUND
        conveyor(c, 0)
        for k, kd in enumerate(KINDS):
            container(c, 165 + k * 250, 1300, t + k, kd if kd != 'attesa' else 'ok', .5)
            p = back((v - .2 - k * .2) / .4)
            if p > 0:
                src(c, VERD[k][1]); c.arc(165 + k * 250, 900, 48 * p, 0, 7); c.fill()
                texts.append(((165 + k * 250, 900), 'ABCD'[k], 's', (255, 255, 255), clamp(p)))
        texts += [((540, 430), '3 su 4 da rifare.', 'h', NAVY, out3(v / .3)), ((540, 590), 'Quanti ne avevi presi?', 'h2', MAG, out3((v - 1) / .3)),
                  ((540, 690), 'Scrivilo nei commenti.', 's', NAVY, out3((v - 1.5) / .3))]
    c.restore()
    surf.flush()
    im = Image.frombuffer('RGBA', (W, H), bytes(surf.get_data()), 'raw', 'BGRA', 0, 1).convert('RGBA')
    d = ImageDraw.Draw(im, 'RGBA')
    for xy, s, f, col, a in texts: text(d, xy, s, f, col, a)
    # timbro
    if 0 <= i < 4 and STAMP <= u < 4.35:
        word, col, l1, l2 = VERD[i]; p = out3((u - STAMP) / .16); fade = 1 - clamp((u - 4.1) / .25)
        st = Image.new('RGBA', (880, 240), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([10, 10, 870, 230], 34, fill=PAPER + (238,), outline=col, width=16)
        sd.text((440, 118), word, font=F['v'], fill=col, anchor='mm')
        sc = 1 + 1.4 * (1 - p); st = st.resize((int(880 * sc), int(240 * sc)), Image.BILINEAR).rotate(7, expand=True, resample=Image.BICUBIC)
        st.putalpha(st.getchannel('A').point(lambda v: int(v * p * fade)))
        im.alpha_composite(st, (540 - st.width // 2, 1110 - st.height // 2))
        a = out3((u - STAMP - .25) / .3) * fade
        if a > 0:
            panel = Image.new('RGBA', (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(panel)
            pd.rounded_rectangle([90, 1462, 990, 1640], 30, fill=NAVY + (int(255 * a),))
            im.alpha_composite(panel)
            d = ImageDraw.Draw(im, 'RGBA'); text(d, (540, 1520), l1, 's', (255, 255, 255), a); text(d, (540, 1583), l2, 's', (255, 255, 255), a)
    lg = LOGO_B if i >= 4 else LOGO_S
    im.alpha_composite(lg, ((W - lg.width) // 2, 1500 if i >= 4 else 190))
    return im.convert('RGB')

# ---------- suoni creati per questo reel ----------
SR = 44100; rng = np.random.default_rng(13)
mix = np.zeros(int(SR * (T + 1)))
def put(at, x, g=1.0):
    s = int(at * SR); n = min(len(x), len(mix) - s); mix[s:s + n] += x[:n] * g
def tt(d): return np.arange(int(SR * d)) / SR
def tone(f, d, decay, h=((1, 1),)):
    t = tt(d); return sum(a * np.sin(2 * np.pi * f * k * t) for k, a in h) * np.exp(-t / decay) * np.minimum(1, t / .003)
def noise(d, k):
    x = rng.standard_normal(int(SR * d)); return np.convolve(x, np.ones(k) / k, 'same')
def motor(d):
    t = tt(d); x = .5 * np.sin(2 * np.pi * 58 * t) + .25 * np.sin(2 * np.pi * 116 * t) + noise(d, 60) * 1.2
    clack = ((t * 11) % 1 < .12) * noise(d, 8) * 1.5
    return (x + clack) * np.minimum(1, t / .08) * np.minimum(1, (d - t) / .12)
def stamp():
    t = tt(.5); return np.sin(2 * np.pi * (52 * t + 9 * (1 - np.exp(-t * 30)))) * np.exp(-t / .1) + noise(.5, 14) * np.exp(-t / .035) * 1.6
marimba = lambda f: tone(f, .35, .07, ((1, 1), (3.9, .35), (9.2, .08)))
for k in range(4): put(.15 + k * .18 + .25, tone(1500 + k * 260, .2, .03, ((1, 1), (2.76, .5))), .35)   # vetro
put(.5, marimba(392), .5); put(.65, marimba(523), .5)
for i in range(4):
    s = INTRO + i * ROUND
    put(s, motor(.68), .22)
    put(s + .7, tone(2350, .07, .2), .16); put(s + .8, tone(2350, .07, .2), .16)      # lettore
    for n, dt in enumerate((.95, 1.35, 1.72, 2.02, 2.25, 2.42)): put(s + dt, marimba(330 * 2 ** (n * 2 / 12)), .42)
    put(s + STAMP, stamp(), .8)
    if VERD[i][0] == 'IDONEO':
        for n, f in enumerate((659, 831, 988, 1319)): put(s + STAMP + .18 + n * .08, marimba(f), .55)
    else:
        t = tt(.34); bz = np.tanh(3 * np.sin(2 * np.pi * 147 * t)) * np.minimum(1, t / .01) * np.minimum(1, (.34 - t) / .05)
        put(s + STAMP + .18, bz, .16)
    if KINDS[i] == 'storto':
        for n in range(4): put(s + .9 + n * .38, np.sin(2 * np.pi * np.cumsum(np.linspace(500, 1300, int(SR * .09))) / SR) * np.exp(-tt(.09) / .03), .3)
    if KINDS[i] == 'attesa':
        for n in range(16): put(s + .7 + 1.6 * (n / 16) ** 1.5, noise(.02, 3) * np.exp(-tt(.02) / .004), .5)
    put(s + 4.15, motor(.45), .22)
o = INTRO + 4 * ROUND
for k in range(4): put(o + .25 + k * .2, marimba((523, 587, 784, 659)[k]), .5)
for f in (523, 659, 784): put(o + 1.15, tone(f, 1.6, .5, ((1, 1), (2, .2))), .18)

if __name__ == '__main__':
    if sys.argv[1:] == ['stills']:
        sheet = Image.new('RGB', (1620, 960))
        for n, s in enumerate((1.8, INTRO + 1.7, INTRO + ROUND + 3.3, INTRO + 2 * ROUND + 3.3, INTRO + 3 * ROUND + 1.9, T - .5)):
            sheet.paste(frame(s).resize((270, 480), Image.LANCZOS), (n % 6 * 270, 0))
        sheet.crop((0, 0, 1620, 480)).resize((2160, 640)).save('stills.png'); sys.exit()
    pcm = (mix[:int(SR * T)] / np.abs(mix).max() * .89 * 32767).astype(np.int16)
    with wave.open('audio.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-i', 'audio.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', 'Reel pilota campioni.mp4'], stdin=subprocess.PIPE)
    for n in range(int(T * FPS)): p.stdin.write(frame(n / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
