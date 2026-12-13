import sys
from kit import *
import stories, reels
ALL={k:(T,fn,None) for k,(T,fn,a) in reels.R.items()}
if sys.argv[1]=='sheet':
    names=list(stories.V)+list(reels.R); cells=[]
    for k in names:
        if k in stories.V: T,fn,_=stories.V[k]; cells.append(fn(T-.3))
        else:
            T,fn,_=reels.R[k]; cells+= [fn(T*.55), fn(T-4.8 if k=='reel_contratto' else T-4.0), fn(T-.3)]
    sheet=Image.new('RGB',(2160,((len(cells)+7)//8)*480),(128,128,128))
    for i,c in enumerate(cells): sheet.paste(c.resize((270,480)),(i%8*270,i//8*480))
    sheet.save('sheet.png'); sys.exit()
for k in sys.argv[1:]:
    if k in stories.V:
        T,fn,cues=stories.V[k]; a=Audio(T,sum(map(ord,k))); cues(a)
    else: T,fn,a=reels.R[k]
    render(k,T,fn,a); print(k,flush=True)
