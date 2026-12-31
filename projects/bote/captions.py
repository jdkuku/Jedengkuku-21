# python3 captions.py <out.ass> [end seconds]
# captions in the reference's style: 1-2 words, Lilita One, white, thick black outline, 68% down; quoted dialogue in CAPS
import json,re,os,sys
W=os.environ.get('PROJ') or os.path.dirname(os.path.abspath(__file__)); D=json.load(open(W+'/web/timing.json'))['words']; lim=float(sys.argv[2]) if len(sys.argv)>2 else 1e9
q=False; I=[]
for w in D:
    if w['w'].startswith('"'): q=True
    I.append({**w,'q':q})
    if w['w'].endswith('"'): q=False
cl=lambda s: re.sub(r'["—,();]','',s).rstrip('.') if not s.endswith('…') else s.replace('"','')
stop=lambda s: bool(re.search(r'[.!?…—,;][")]?$',s)); G=[];i=0
P={'ang','ng','sa','si','ni','na','at','ay','nang','may','mga','o','pa','ba','ka','mo'} - {'ka','mo','ba','pa'}
base=lambda w: re.sub(r"[^a-z'-]",'',w.lower())
while i<len(I):
    g=[I[i]]
    while i+len(g)<len(I) and not stop(g[-1]['w']) and g[-1]['q']==I[i+len(g)]['q']:
        n=I[i+len(g)]; t=' '.join(cl(x['w']) for x in g+[n]); last=base(g[-1]['w'])
        if last in P and len(t)<=17 and len(g)<3 or last=='mang' or last not in P and len(g)==1 and base(n['w']) not in P and len(t)<=13 and base(n['w'])!='mang': g.append(n)
        else: break
    G.append(g); i+=len(g)
j=0
while j<len(G):   # nothing shorter than 0.22 s on screen
    s=G[j][0]['s']; e=G[j+1][0]['s'] if j+1<len(G) else G[j][-1]['e']
    if e-s<.22 and j and G[j-1][0]['q']==G[j][0]['q'] and not stop(G[j-1][-1]['w']): G[j-1]+=G[j]; del G[j]; continue
    j+=1
ts=lambda t:f'{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}'
H='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: W,Lilita One,100,&H00FFFFFF,&H00FFFFFF,&H00100C0C,&H78000000,0,0,0,0,100,100,1,0,1,9,4,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
yf=W+'/captions_y.json'; Y=json.load(open(yf)) if os.path.exists(yf) else []  # [[from s, to s, y], ...]: other heights where a face or the thing itself is in the way
L=[]
for k,g in enumerate(G):
    a=g[0]['s']; b=g[-1]['e']+.08; n=G[k+1][0]['s'] if k+1<len(G) else 1e9
    if n-b<.4: b=n
    if a>=lim: break
    t=' '.join(cl(x['w']) for x in g); t=t.upper() if g[0]['q'] else t
    y=next((v for p,q,v in Y if p<=a+.01<q),1312)
    L.append(f"Dialogue: 0,{ts(a)},{ts(min(b,lim))},W,,0,0,0,,{{\\pos(540,{y})\\fscx86\\fscy86\\t(0,80,\\fscx100\\fscy100)}}{t}")
open(sys.argv[1],'w',encoding='utf8').write(H+'\n'.join(L)+'\n'); print(len(L),'captions; widest',max((len(' '.join(cl(x['w']) for x in g)),' '.join(cl(x['w']) for x in g)) for g in G)); print(' | '.join(l.split('}')[-1] for l in L[:40]))
