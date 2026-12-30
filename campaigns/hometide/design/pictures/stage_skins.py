"""Four guests, painted for the pictures: travellers in coats. No real person's skin, no name.
stage_skins.py <folder>: writes the four files of design/stage-skins/, the same bytes every time. Needs Pillow."""
from PIL import Image; import random,os,sys
def boxes(u,v,w,h,d): # face -> rect
    return dict(top=(u+d,v,w,d),bottom=(u+d+w,v,w,d),right=(u,v+d,d,h),front=(u+d,v+d,w,h),left=(u+d+w,v+d,d,h),back=(u+2*d+w,v+d,w,h))
def sh(c,k): return tuple(max(0,min(255,int(x*k))) for x in c)
class S:
    def __init__(s,seed,slim): s.i=Image.new('RGBA',(64,64)); s.r=random.Random(seed); s.aw=3 if slim else 4
    def fill(s,r,c,grain=.06,shade=.16):
        x,y,w,h=r
        for j in range(h):
            for i in range(w):
                k=1+shade*(.5-j/max(1,h-1))+s.r.uniform(-grain,grain)
                if i in(0,w-1): k*=.93
                s.i.putpixel((x+i,y+j),sh(c,k)+(255,))
    def part(s,b,c,rows=None,faces=('top','bottom','right','front','left','back')):
        for f in faces:
            x,y,w,h=b[f]
            if rows and f not in('top','bottom'): s.fill((x,y+rows[0],w,rows[1]-rows[0]),c)
            elif not rows or f=='top' and rows[0]==0 or f=='bottom' and rows[1]>=12: s.fill((x,y,w,h),c)
    def px(s,x,y,c): s.i.putpixel((x,y),tuple(c)+(255,))
def guest(seed,slim,skin,hair,coat,trim,scarf,trousers,boots,long,beard=False,hood=False):
    s=S(seed,slim); H=boxes(0,0,8,8,8); HO=boxes(32,0,8,8,8); B=boxes(16,16,8,12,4); BO=boxes(16,32,8,12,4)
    A=[boxes(40,16,s.aw,12,4),boxes(32,48,s.aw,12,4)]; AO=[boxes(40,32,s.aw,12,4),boxes(48,48,s.aw,12,4)]
    L=[boxes(0,16,4,12,4),boxes(16,48,4,12,4)]; LO=[boxes(0,32,4,12,4),boxes(0,48,4,12,4)]
    s.part(H,skin); s.part(H,hair,(0,2)); s.fill((24,8,8,8 if long else 6),hair)
    for x0 in(0,16):
        for x in range(8):
            n=(7 if long else 5) if (x<5 if x0==0 else x>2) else 3
            for y in range(n): s.px(x0+x,8+y,sh(hair,1-.03*y+s.r.uniform(-.06,.06)))
    for x in(8,15): s.px(x,10,hair); s.px(x,11,sh(hair,.9))
    s.px(9,10,sh(hair,.95)); s.px(12+seed%2,10,sh(hair,1.05))
    # face: white, iris, brow, nose, mouth
    iris=[(62,92,128),(84,62,40),(66,104,72),(70,60,52)][seed%4]
    for x,w in((9,10),(14,13)): s.px(x,12,(238,238,234)); s.px(w,12,iris); 
    for x in(9,10,13,14): s.px(x,11,sh(hair,.8))
    for x in(11,12): s.px(x,13,sh(skin,.88))
    for x in(11,12): s.px(x,14,sh(skin,.66))
    if beard:
        for x in range(8,16):
            for y in(14,15):
                if not(y==14 and x in(11,12)): s.px(x,y,sh(hair,.92+s.r.uniform(-.06,.06)))
    s.part(B,coat); s.part(B,trim,(9,10))
    for y in range(20,32): s.px(23,y,sh(coat,.72)); 
    for y in(23,26): s.px(24,y,(208,180,96))
    s.px(23,29,(214,186,98)); s.px(24,29,(214,186,98))
    # scarf over the coat, one end down the front
    s.part(BO,scarf,(0,2),('right','front','left','back'))
    for y in range(38,43): s.px(25,y,sh(scarf,1-.04*(y-38))); s.px(26,y,sh(scarf,.94-.04*(y-38)))
    for a in A: s.part(a,coat,(0,10)); s.part(a,skin,(10,12)); s.fill(a['bottom'],skin)
    for a in AO: s.part(a,trim,(8,10),('right','front','left','back'))
    for l in L: s.part(l,trousers,(0,7)); s.part(l,boots,(7,12)); s.fill(l['bottom'],sh(boots,.7))
    for l in LO:
        s.part(l,sh(coat,.93),(0,3),('right','front','left','back')); s.part(l,sh(boots,1.25),(7,8),('right','front','left','back'))
    if hood:
        s.part(HO,sh(coat,.9),(0,2)); s.fill(HO['back'],sh(coat,.9)); 
        for f in('right','left'):
            x,y,w,h=HO[f]; s.fill((x if f=='right' else x+2,y,6,8),sh(coat,.9))
    return s.i
G={'guest-1':(guest(1,False,(222,178,142),(92,58,34),(184,132,44),(96,62,36),(44,104,112),(70,66,72),(66,44,30),False),0),
 'guest-2':(guest(2,True,(148,98,68),(38,28,26),(152,52,46),(224,206,170),(226,196,120),(62,56,60),(54,38,30),True),1),
 'guest-3':(guest(3,False,(236,196,166),(176,150,112),(58,98,78),(204,188,150),(168,60,48),(92,78,62),(58,42,32),False,True),0),
 'guest-4':(guest(4,True,(240,204,176),(158,82,44),(72,92,142),(230,222,204),(214,142,60),(78,70,66),(74,48,34),True,False,True),1)}
for n,(i,_) in G.items(): i.save(os.path.join(sys.argv[1],n+'.png'))
