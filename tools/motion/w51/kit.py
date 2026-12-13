import math, subprocess, wave
import numpy as np, cairocffi as cairo
from PIL import Image, ImageDraw
from gioco import font, logo, rrect, box, src, clamp, out3, back, W, H, FPS
NAVY, MAG, WHITE = (10,26,87), (255,46,99), (255,255,255)
FD='/home/claude/reagenta-social/tools/motion/fonts/'
_F={}
def f(s, mono=False):
    k=(s,mono)
    if k not in _F: _F[k]=font(s,mono)
    return _F[k]
LD=logo; LL=Image.open(FD+'logo_light.png').convert('RGBA')
def lg(light, w): 
    l=LL if light else LD; return l.resize((w, round(w*l.height/l.width)), Image.LANCZOS)
class Scene:
    def __init__(s, bg):
        s.surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); s.c=cairo.Context(s.surf); src(s.c,bg); s.c.paint(); s.T=[]
    def text(s, x,y, t, size, col, a=1, mono=False, anchor='mm'):
        if a>.01: s.T.append((x,y,t,size,col,clamp(a),mono,anchor))
    def flat(s):
        s.surf.flush()
        im=Image.frombuffer('RGBA',(W,H),bytes(s.surf.get_data()),'raw','BGRA',0,1).convert('RGBA')
        d=ImageDraw.Draw(im,'RGBA')
        for x,y,t,size,col,a,mono,an in s.T: d.text((x,y),t,font=f(size,mono),fill=col+(int(255*a),),anchor=an)
        s.T=[]; return im
    def done(s, light=False, y=190, w=430, im=None):
        im=im or s.flat(); l=lg(light,w); im.alpha_composite(l,((W-w)//2,y)); return im.convert('RGB')

SR=44100
class Audio:
    def __init__(s,T,seed=1): s.m=np.zeros(int(SR*T)); s.r=np.random.default_rng(seed)
    def put(s,at,x,g=1.0):
        i=int(at*SR); n=min(len(x),len(s.m)-i)
        if n>0: s.m[i:i+n]+=x[:n]*g
    def t(s,d): return np.arange(int(SR*d))/SR
    def tone(s,fr,d,dec,h=((1,1),)):
        t=s.t(d); return sum(a*np.sin(2*np.pi*fr*k*t) for k,a in h)*np.exp(-t/dec)*np.minimum(1,t/.003)
    def sweep(s,f0,f1,d,dec):
        t=s.t(d); return np.sin(2*np.pi*np.cumsum(np.linspace(f0,f1,len(t)))/SR)*np.exp(-t/dec)*np.minimum(1,t/.003)
    def noise(s,d,k,dec):
        x=s.r.standard_normal(int(SR*d)); x=np.convolve(x,np.ones(k)/k,'same'); return x*np.exp(-s.t(d)/dec)
    def save(s,p):
        pcm=(s.m/(np.abs(s.m).max()+1e-9)*.85*32767).astype(np.int16)
        with wave.open(p,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

def render(name, T, frame, audio):
    audio.save(name+'.wav')
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',name+'.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',name+'.mp4'],stdin=subprocess.PIPE)
    for n in range(int(T*FPS)): p.stdin.write(frame(n/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0
