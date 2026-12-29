"""title.py: the title of the campaign, HOMETIDE and 归潮节, each letter a window on one place of the festival.
Every picture is drawn here pixel by pixel; no font and no other artwork goes in, and the same script gives the same bytes.
Needs numpy and Pillow:  python title.py <output folder> [scale, 16 by default]   ->  title.png, title.zh-cn.png"""
import os, sys
from vox import *
G=dict(sky=hx('4fa9e0 6dbdea 93d3f1 bce6f6 e4f5f8'),wood=hx('3c2415 5b371e 7c4e2a 9c683a b98450 d3a56b'),cob=hx('4c4f5a 666a75 80848d 9b9ea4 b7b9bb'),
 grass=hx('24552a 33722f 4b9138 6cb043 97cc55'),sea=hx('0f4f8c 1673b5 2196cf 38bfd6 74dcd8 b4f1e2'),sand=hx('c79a5b dcb573 ebcb8c f6dfa8 fff0c8'),
 white=hx('a9afc4 cfd2dc e8e6e2 f8f3e8 ffffff'),red=hx('75121f 9d1c27 c62f30 e2503f f47f5c'),roof=hx('222c4a 2f3f66 405686 5870a4 7b93c0'),iron=hx('20232b 343944 4e5563 727b8b a4adba'),
 yel=hx('b8641c e08e22 f7b733 ffd75a ffefa0'),pink=hx('b93a72 e2609a f79ac0'),wine=hx('3a0c22 5c1433 851f45'),slate=hx('272d3d 3b4459 566178 7b879d a6b0c2'))
INKD=(22,18,36)
class P:
    """a little picture, painted by the pixel"""
    def __init__(s,w,h): s.w,s.h=w,h; s.a=np.zeros((h,w,3),np.float32)
    def px(s,x,y,c):
        if 0<=x<s.w and 0<=y<s.h: s.a[y,x]=c
    def box(s,x,y,w,h,c):
        for j in range(y,y+h):
            for i in range(x,x+w): s.px(i,j,c(i,j) if callable(c) else c)
    def art(s,x,y,t,key):
        for j,l in enumerate(t.strip().split('\n')):
            for i,ch in enumerate(l.strip()):
                if ch in key: s.px(x+i,y+j,key[ch])
def noise(r,lo,hi,sx=2,sy=1,k=0): return lambda x,y:r[lo+int(rnd(x//sx+97,y//sy+31,k)*(hi-lo+1))]
def sky(p,h,clouds=()):
    for y in range(h):
        for x in range(p.w):
            f=y/max(1,h-1)*4+(rnd(x//3,y,5)-.5)*.7; p.px(x,y,G['sky'][int(max(0,min(4,f)))])
    for x,y,w in clouds: p.box(x+2,y-1,w-4,1,(255,255,255)); p.box(x,y,w,1,(255,255,255)); p.box(x+1,y+1,w-1,1,(226,240,248))
def planks(x,y,k=0,bh=4):
    r=y//bh; j=(x+hsh(r,k)%17)%15
    if y%bh==bh-1: return G['wood'][1]
    if j==0: return G['wood'][1]
    t=3+(rnd(r,(x+hsh(r,k)%17)//15,k)>.5)-(rnd(x//4,y,k,8)<.22)+(y%bh==0 and rnd(x//5,y,4)<.6)
    return G['wood'][min(5,t)]
STONES={}
def cobble(x,y,r='cob',k=0):
    best=[]
    for j in range(y//4-1,y//4+2):
        for i in range(x//5-1,x//5+2):
            sx=i*5+(2 if j%2 else 0)+int(rnd(i+50,j+50,k)*3); sy=j*4+int(rnd(i+50,j+50,k+1)*2)+1
            best.append(((x-sx)**2+1.5*(y-sy)**2,i,j,sx,sy))
    best.sort(); a,b=best[0],best[1]
    if b[0]-a[0]<2.2: return G[r][0 if rnd(x,y,3)<.5 else 1]
    t=2+(rnd(a[1]+9,a[2]+9,k+2)>.45)+(y<a[4] or x<a[3]-1)
    return G[r][min(4,t)]
def dirt(x,y): return noise(hx('4d3423 63452d 7b583a'),0,2)(x,y)
LANT='''
..jj..
.kkkk.
kIIIIk
kyYYok
kYwwyk
kYwwyk
kyYYok
koyyOk
kIiiik
.kkkk.
'''
LK=dict(j=G['iron'][3],k=G['iron'][0],I=G['iron'][3],i=G['iron'][2],y=G['yel'][3],Y=G['yel'][4],w=(255,255,240),o=G['yel'][2],O=G['yel'][1])
FL=[G['red'],G['yel'],G['sea'],G['white'],G['grass']]
# ---- the pictures; 30 by 34
def pH(p):
    sky(p,17,[(-2,6,9),(20,4,10)])
    p.box(0,16,p.w,8,noise(G['sea'],1,3,3,1)); 
    # a boat under sail in the right leg
    p.box(24,2,1,19,G['wood'][1]); 
    for j in range(13):
        n=min(4,1+j//3)
        for i in range(n): p.px(23-i,4+j,G['red'][3] if (j//3)%2 else G['white'][4-(i==n-1)])
        for i in range(min(5,1+j//2)): p.px(25+i,3+j,G['red'][2] if (j//3)%2 else G['white'][3])
    p.box(18,18,12,1,G['wood'][5]); p.box(19,19,11,2,G['wood'][2]); p.box(18,21,12,1,(255,255,255))
    # the quay, a mooring post, its rope
    p.box(0,24,p.w,10,lambda x,y:planks(x,y-24))
    p.box(3,11,5,16,lambda x,y:G['wood'][{3:4,4:3,5:3,6:2,7:1}[x]]); p.box(2,10,7,2,lambda x,y:G['wood'][5 if y==10 else 3])
    for j in range(5): p.box(2,15+j,7,1,lambda x,y:G['sand'][(1,3,4,2)[(x+2*y)%4]] if j%2==0 or 1 else 0)
def orad(x,y,w): return ((abs(x-(w-1)/2)/(w/2))**2.7+(abs(y-(HH-1)/2)/(HH/2))**2.7)**(1/2.7)
def pO(p):
    for y in range(p.h):
        for x in range(p.w):
            e=(1-orad(x,y,p.w))*p.w/2; b=x//5
            t=3+(rnd(b,3)>.5)-(rnd(x,y//5,6)<.2)
            col=G['wood'][1] if x%5==4 else G['wood'][t]
            if e<2.3: col=G['iron'][3 if e<1.1 else 2]
            elif e<3.1: col=G['wood'][0]
            elif 5.2<=e<6.3: col=G['iron'][3 if x+y<p.w else 2]
            if e<1.6 and (x*3+y*5)%17==0: col=G['iron'][4]
            p.px(x,y,col)
    # the tap and a drop of wine
    p.art(p.w//2-4,p.h-10,'''
..kYYk..
...yo...
.kyYYyk.
..kyok..
...oo...
...rr...
...rr...''',dict(k=G['yel'][0],Y=G['yel'][4],y=G['yel'][3],o=G['yel'][1],r=G['wine'][2]))
def pM(p):
    sky(p,20,[(12,3,12)])
    # the hill and the castle on it
    for x in range(p.w):
        t=int(9+6*abs(math.sin((x-6)*.19)))
        for y in range(t,26): p.px(x,y,G['grass'][min(4,max(0,3-(y-t)//4+(rnd(x//2,y//2,7)>.6)))] if rnd(x//3,y//2,3)>.18 else G['cob'][2])
    for x0,w,t in ((1,7,3),(29,7,5)):
        p.box(x0,t+2,w,9,lambda x,y:G['cob'][3-(x-x0>w*.6)+(rnd(x//2,y,2)>.75)]); 
        for i in range(0,w,2): p.box(x0+i,t,1,2,G['cob'][4])
        p.box(x0+w//2,t+5,1,3,INKD)
    p.box(0,25,p.w,9,lambda x,y:cobble(x,y))
    for x in range(p.w): 
        if rnd(x//2,1,44)<.8: p.px(x,25,G['grass'][3]); 
        if rnd(x//2,2,44)<.5: p.px(x,26,G['grass'][2])
    for x,y,c in ((2,22,'red'),(6,23,'yel'),(30,22,'pink'),(34,23,'white'),(9,22,'pink'),(27,23,'yel')):
        k=G[c]; t=k[min(3,len(k)-1)]; p.px(x,y-1,t); p.px(x-1,y,t); p.px(x+1,y,t); p.px(x,y+1,t); p.px(x,y,G['yel'][4]); p.px(x,y+2,G['grass'][1])
def pE(p):
    p.box(0,0,p.w,p.h,noise(G['white'],2,3,2,2))
    for y in range(9):                                   # roof
        for x in range(p.w): p.px(x,y,G['roof'][0] if y%3==2 else G['roof'][(2,3)[(x+(y//3)*2)%4<2]] if y%3 else G['roof'][4 if (x+(y//3)*2)%4 else 1])
    for x,y,w,h in ((0,9,p.w,2),(0,9,2,18),(p.w-7,9,2,18),(0,20,p.w,2)): p.box(x,y,w,h,lambda i,j:G['wood'][1+(rnd(i//3,j,1)>.6)])
    p.box(p.w-15,9,2,13,G['wood'][2]); p.box(p.w-13,14,6,5,G['wood'][1]); p.box(p.w-12,15,4,3,lambda x,y:G['yel'][4 if y<16 else 3]); p.box(p.w-10,15,1,3,G['wood'][2])
    p.box(2,12,7,7,G['wood'][1]); p.box(3,13,5,5,lambda x,y:G['yel'][4 if y<15 else 3]); p.box(5,13,1,5,G['wood'][2]); p.box(3,15,5,1,G['wood'][2])
    p.box(0,22,p.w,3,noise(G['white'],2,3,2,2)); p.box(0,24,p.w,10,lambda x,y:cobble(x,y,'cob',4))
    for x in range(p.w):
        if rnd(x//2,71)<.75: p.px(x,25,G['grass'][3]); p.px(x,26,G['grass'][2] if rnd(x,72)<.6 else G['grass'][3])
    for x,c in ((12,'red'),(17,'yel'),(22,'pink')): 
        t=G[c][2]; p.px(x,25,t); p.px(x-1,26,t); p.px(x+1,26,t); p.px(x,27,t); p.px(x,26,G['yel'][4]); p.px(x,28,G['grass'][1])
    p.box(1,19,9,2,lambda x,y:G['grass'][3-(rnd(x,y)>.5)]); 
    for x,c in ((2,'red'),(4,'yel'),(6,'pink'),(8,'red')): p.px(x,19,G[c][2])
def pT(p):
    for y in range(p.h):                                 # late gold light behind the lamp
        for x in range(p.w): p.px(x,y,hx('58a8d8 7fc0dd b2d9d8 f0dcae f7c37e ee9f62')[int(max(0,min(5,y/p.h*6.4+(rnd(x//3,y,5)-.5)*.8)))])
    for x,y,w in((-3,6,11),(19,4,9)): p.box(x+2,y-1,w-4,1,(255,250,236)); p.box(x,y,w,1,(255,244,222)); p.box(x+1,y+1,w-2,1,(250,226,190))
    x0=p.w//2-1; p.box(x0,10,2,1,G['iron'][1])
    p.art(x0-3,9,'''
...jj...
..kkkk..
.kkIIkk.
kkIIIikk
.kyYYok.
.kYwwyk.
.kYwwyk.
.kYwwyk.
.kyYYok.
.koyyOk.
kkIiiikk
..kkkk..''',LK)
    p.box(x0-1,21,4,13,lambda x,y:G['wood'][(4,3,2,1)[x-x0+1]]); p.box(x0-2,31,6,3,lambda x,y:G['cob'][3 if y==31 else 2])
    for y in(23,24): p.box(x0-1,y,4,1,G['sand'][3 if y==23 else 1])
def pD(p):
    sky(p,14,[(10,3,11)])
    p.box(0,10,p.w,16,lambda x,y:G['grass'][int(max(0,min(4,2+(rnd(x//2,y//2,17)-.4)*3-(y>18))))])
    for x,y in((25,9),(29,13),(2,12),(23,15)): p.box(x,y,3,2,G['pink'][2]); p.px(x+1,y,G['pink'][1])
    # the cloth, blue checks, scalloped hem; candle, cake, jug
    p.box(0,24,p.w,10,lambda x,y:G['white'][4 if y==24 else 3])
    p.box(0,27,p.w,2,lambda x,y:G['sea'][1 if (x//2+y)%2 else 3]); 
    for x in range(p.w): p.px(x,33,G['white'][1] if x%4 else G['sea'][1]); p.px(x,31,G['white'][2] if x%5 else G['sea'][2])
    p.art(1,10,'''
...o....
..yYo...
..yYy...
...k....
..www...
..wwv...
..wwv...
..wvv...
..www...
..wwv...
..wwv...
..wvv...
.kwwvk..
kkkkkkk.''',dict(o=G['yel'][1],y=G['yel'][3],Y=G['yel'][4],k=G['iron'][2],w=G['white'][4],v=G['white'][1]))
    p.art(20,15,'''
...rr....
.wwrrwww.
wwwwwwwwv
rwwrwwrwv
bbbbbbbbn
yyyyyyyyo
bbbbbbbbn
iiiiiiiii
...ii....
..iiii...''',dict(r=G['red'][3],w=(255,255,255),v=G['white'][1],b=G['wood'][4],n=G['wood'][3],y=G['yel'][4],o=G['yel'][2],i=G['slate'][4]))
def pS(p):
    sky(p,13,[(4,4,14),(18,9,10)])
    p.art(12,1,'''
w...w
.w.w.
..w..''',dict(w=(255,255,255)))
    p.box(0,12,p.w,12,lambda x,y:G['sea'][min(4,(y-12)//3+1+(rnd(x//3,y,8)>.7))]); p.box(0,12,p.w,1,G['sea'][1])
    for x,y,w in((1,15,5),(12,16,7),(4,18,6),(17,19,6),(9,14,3)): p.box(x,y,w,1,G['sea'][5])
    for x in range(p.w):
        f=22+int(round(1.4*math.sin(x*.55))); p.px(x,f-1,G['sea'][5]); p.box(x,f,1,2,(255,255,255)); p.box(x,f+2,1,1,G['sand'][1]); p.box(x,f+3,1,12,lambda i,j:G['sand'][2+(rnd(i//2,j,9)>.45)+(rnd(i,j,10)>.9)])
    p.art(13,24,'''
....r....
...rRr...
...rRr...
rrrRSRrrr
.rRSwSRr.
..rRSRr..
..rRRRr..
.rRr.rRr.
.rr...rr.''',dict(r=G['red'][3],R=hx('ff9a4c')[0],S=hx('ffc070')[0],w=G['yel'][4]))
    p.art(3,28,'''
.wpw.
wpwpw
pwpwp
.pwp.''',dict(p=G['pink'][1],w=(255,240,240)))
# ---- letters: rectangles x,y,w,h
S=10; HH=34
def glyph(ch,H=HH):
    s=S; q=lambda *r:list(r)
    return {'H':(30,q((0,0,s,H),(20,0,s,H),(8,12,14,s))),
     'O':(31,q((0,4,s,H-8),(20,4,s,H-8),(2,2,26,8),(4,0,22,9),(2,H-10,26,8),(4,H-9,22,9))),
     'M':(37,q((0,0,s,H),(27,0,s,H),(8,3,6,11),(23,3,6,11),(12,7,5,12),(20,7,5,12),(15,11,7,12))),
     'E':(26,q((0,0,s+1,H),(0,0,26,9),(0,13,22,8),(0,H-9,26,9))),
     'T':(30,q((0,0,30,9),(9,0,12,H))),
     'D':(30,q((0,0,s,H),(0,0,25,9),(0,H-9,25,9),(20,4,s,H-8),(18,2,10,8),(18,H-10,10,8)))}[ch]
def und(ch):
    return {'H':lambda x,z:planks(x,z+1,3),'O':lambda x,z:G['wood'][1 if x%5==4 else 3] if z not in(3,4,9,10) else G['iron'][2],'M':lambda x,z:cobble(x,z+40),
     'E':lambda x,z:cobble(x,z+60,'cob',4),'T':lambda x,z:noise(G['grass'],1,3)(x,z) if z<6 else dirt(x,z),'D':lambda x,z:G['white'][3-(x%5==0)] if z<3 else planks(x,z,5),
     'S':lambda x,z:G['sand'][2-(rnd(x//2,z)>.5)] if z<8 else dirt(x,z)}[ch]
def letter(v,ch,pic,gkey,x0,y0,D=13):
    w,rs=glyph(ch); p=P(w,HH); pic(p); g=und(gkey); m=np.zeros((HH,w),bool)
    for x,y,a,b in rs: m[max(0,y):y+b,max(0,x):x+a]=True
    if ch=='O': m=np.array([[orad(x,y,w)<=1 and not(abs(x-(w-1)/2)<5 and abs(y-(HH-1)/2)<7 and abs(x-(w-1)/2)+abs(y-(HH-1)/2)<10) for x in range(w)] for y in range(HH)])
    for y,x in np.argwhere(m):
        v.set(x0+x,y0+y,0,p.a[y,x]); v.rim[y0+y,x0+x]=True
        for z in range(1,D): v.set(x0+x,y0+y,z,g(x,z) if y>=HH-3 else INKD)
    return w
def tower(v,cx,top,foot,r0,r1,zc,lit=True):
    """the red and white lighthouse, round, in voxels"""
    n=foot-top; band=n/7
    for y in range(top,foot):
        f=(y-top)/n; r=r0+(r1-r0)*f
        red=int((y-top)/band)%2==1
        for z in range(-12,14):
            for x in range(-12,13):
                if x*x+z*z<=r*r+.3:
                    c=G['red' if red else 'white'][3 if red else 4]
                    a=x/r; e=1.0 if a<-.35 else .97 if a<.2 else .84 if a<.6 else .68
                    if (y-top)%4==3 and rnd(x//3,y,z//3,3)<.35: e*=.92
                    v.set(cx+x,y,zc+z,[k*e for k in c])
    def disc(y,r,c,glow=False):
        for z in range(-12,14):
            for x in range(-12,13):
                if x*x+z*z<=r*r+.3:
                    a=x/max(1,r); e=1.1 if a<-.35 else 1 if a<.3 else .8
                    v.set(cx+x,y,zc+z,[min(255,k*e) for k in c],glow)
    disc(top-1,r0+2.3,G['slate'][1]); disc(top-2,r0+2.3,G['slate'][3])
    for j in range(3,9):
        disc(top-j,r0-.6,G['yel'][4 if j<7 else 3],True)
        for x in(-1,0,1):
            pass
        R=int(r0)
        for x in(-R+1,0,R-1): v.set(cx+x,top-j,zc-int(math.sqrt(max(0,(r0-.6)**2-x*x)))-1,G['slate'][1])
    for i,r in enumerate((r0+1.4,r0+1.2,r0,r0-1.4,r0-2.8,.4,.3)): disc(top-9-i,max(.3,r),G['red'][3 if i else 1])
def bunting(v,x0,y0,x1,y1,sag,z,k=0,step=7,start=2):
    n=abs(x1-x0); s=1 if x1>x0 else -1
    Y=lambda i:int(round(y0+(y1-y0)*i/n+4*sag*(i/n)*(1-i/n)))
    for i in range(n+1): v.set(x0+s*i,Y(i),z,G['wood'][4])
    q=0
    for i in range(start,n-5,step):
        c=FL[(q+k)%5]; q+=1; b=Y(i+2)
        for j,(a,w) in enumerate(((0,5),(1,3),(1,3),(2,1))):
            for t in range(w): 
                yy=b+1+j; v.set(x0+s*(i+a+t),yy,z,c[3] if t<w/2-.4 else c[2])
def word():
    v=V(300,100,40,14); x=14; gap=4; pos=[]
    F=[('H',pH,'H'),('O',pO,'O'),('M',pM,'M'),('E',pE,'E'),('T',pT,'T'),('I',None,'I'),('D',pD,'D'),('E',pS,'S')]
    for i,(ch,f,g) in enumerate(F):
        a=(i-3.5)/3.5; y=40+int(round(5*a*a))
        if ch=='I': w=13; tower(v,x+6,y-2,y+HH,4.5,6.2,6); pos.append((x,y,w))
        else: w=letter(v,ch,f,g,x,y); pos.append((x,y,w))
        x+=w+gap
    v.pos=pos; return v
# ---- 归潮节: strokes as polygons on a 66-high grid, checked against Noto Serif/Sans SC
def zg():
    gui=[(35,6,31,9),(57,6,9,56),(38,29,20,8),(33,53,33,9),[(20,1),(29,1),(29,38),(27,49),(18,64),(7,64),(18,47),(20,37)]]
    chao=[[(3,2),(10,2),(17,10),(17,16),(11,16),(3,8)],[(0,22),(7,22),(14,30),(14,36),(8,36),(0,28)],[(11,42),(18,42),(18,48),(10,64),(2,64),(2,59)],
          (30,0,8,19),(21,5,26,7),(21,18,7,27),(40,18,7,27),(21,18,26,6),(21,28,26,6),(21,39,26,6),(30,44,8,21),(20,50,28,7),
          [(52,2),(60,2),(60,46),(57,57),(53,64),(45,64),(51,54),(52,45)],(70,2,8,62),(52,2,26,7),(58,20,14,6),(58,36,14,6),(63,57,12,7)]
    k=chao[3:]; chao=chao[:3]+[(r[0]+3,)+r[1:] if isinstance(r,tuple) else [(x+3,y) for x,y in r] for r in k]
    jie=[(16,0,9,25),(43,0,9,25),(0,8,68,9),(6,30,54,9),(51,30,9,25),(42,47,14,8),(25,30,10,36)]
    return gui,chao,jie
def zmask(rs,w,h=66):
    im=Image.new('1',(w,h)); d=ImageDraw.Draw(im)
    for r in rs:
        if isinstance(r,tuple): d.rectangle((r[0],r[1],r[0]+r[2]-1,r[1]+r[3]-1),fill=1)
        else: d.polygon([(x-(x>r[0][0]+99),y) for x,y in r],fill=1)
    return np.array(im)
def zq(p):      # quay: sky, a boat, the sea, planks
    sky(p,30,[(18,5,13),(40,9,16),(36,18,10)])
    p.box(0,29,p.w,21,lambda x,y:G['sea'][min(4,(y-29)//6+1+(rnd(x//4,y,8)>.75))]); p.box(0,29,p.w,1,G['sea'][0])
    for x,y,w in((38,31,6),(47,33,7),(18,34,6),(22,40,6),(57,41,6),(19,45,5)): p.box(x,y,w,1,G['sea'][5])
    p.box(61,10,1,29,G['wood'][1])
    for j in range(20):
        for i in range(min(4,1+j//4)): p.px(60-i,13+j,G['red'][3] if (j//4)%2 else G['white'][4 if i<3 else 2])
        for i in range(min(4,1+j//3)): p.px(62+i,12+j,G['red'][2] if (j//4)%2 else G['white'][3])
    p.box(56,38,10,1,G['wood'][5]); p.box(56,39,10,3,G['wood'][2]); p.box(56,42,10,1,(255,255,255))
    p.box(0,50,p.w,16,lambda x,y:planks(x,y-50,2)); 
def zs(p):      # sea and beach under a high sky, bunting on the moon-shaped side
    sky(p,26,[(24,6,16),(56,5,14),(20,20,12)])
    p.box(0,24,p.w,24,lambda x,y:G['sea'][min(4,(y-24)//6+1+(rnd(x//4,y,8)>.7))]); p.box(18,24,p.w,1,G['sea'][0])
    for k in range(16):
        x,y=18+hsh(k,1)%60,26+hsh(k,2)%19; p.box(x,y,4+hsh(k,3)%4,1,G['sea'][5])
    for x in range(18,p.w):
        f=48+int(round(1.5*math.sin(x*.4))); p.px(x,f-1,G['sea'][5]); p.box(x,f,1,2,(255,255,255)); p.px(x,f+2,G['sand'][1]); p.box(x,f+3,1,20,lambda i,j:G['sand'][2+(rnd(i//2,j,9)>.45)+(rnd(i,j,10)>.9)])
    for x in range(0,19):                                 # the three drops are water throughout, foam on their heads
        for y in range(p.h):
            loc=y if y<18 else y-22 if y<38 else y-42; n=(1.4*math.sin(x*.9)+x*.35+ (0 if y<38 else -5))
            p.px(x,y,(255,255,255) if loc<n+1 else G['sea'][5] if loc<n+2 else G['sea'][max(1,3-int((loc-n)//5))+(rnd(x//3,y,8)>.75)])
    p.art(33,50,"""
...rr...
...RR...
rRRSSRRr
.rRwSRr.
..RSSR..
.rRrrRr.
.rr..rr.""",dict(r=G['red'][3],R=hx('ff9a4c')[0],S=hx('ffc070')[0],w=G['yel'][4]))
    p.art(69,58,"""
.wpw.
wpwpw
pwpwp
.pwp.""",dict(p=G['pink'][1],w=(255,240,240)))
def zj(p):      # flowering hedge above, the timber street below, the lamp on the long upright
    sky(p,30,[(0,3,12),(28,3,13)])
    p.box(0,6,p.w,20,lambda x,y:G['grass'][int(max(0,min(4,2+(rnd(x//2,y//2,17)-.4)*3+(y<10)-(y>18))))])
    for k in range(26):
        x,y=1+hsh(k,5)%66,8+hsh(k,6)%16; c=G[('pink','red','yel','white')[k%4]][2 if k%4!=3 else 4]
        p.px(x,y,c); p.px(x+1,y,c); p.px(x,y+1,c); p.px(x+1,y+1,G['yel'][4] if k%4!=2 else G['red'][3])
    for y in range(29,39):
        for x in range(p.w): j=y-29; p.px(x,y,G['roof'][0] if j%3==2 else G['roof'][(2,3)[(x+(j//3)*2)%4<2]] if j%3 else G['roof'][4 if (x+(j//3)*2)%4 else 1])
    p.box(36,39,p.w,28,noise(G['white'],2,3,2,2)); p.box(50,39,1,16,G['wood'][2]); p.box(51,39,1,16,G['wood'][2]); p.box(59,39,1,16,G['wood'][1]); p.box(36,53,p.w,2,lambda x,y:G['wood'][2])
    p.box(52,41,7,8,G['wood'][1]); p.box(53,42,5,6,lambda x,y:G['yel'][4 if y<45 else 3]); p.box(55,42,1,6,G['wood'][2]); p.box(53,44,5,1,G['wood'][2])
    p.box(42,49,9,4,lambda x,y:G['grass'][3-(rnd(x,y)>.5)]); 
    for x,c in((43,'red'),(46,'yel'),(48,'pink')): p.px(x,49,G[c][2]); p.px(x,50,G[c][2])
    p.box(25,39,10,30,lambda x,y:cobble(x,y,'cob',4)); 
    p.box(25,39,10,18,lambda x,y:hx('7fc0dd b2d9d8 f0dcae f7c37e')[min(3,(y-39)//5)])
    p.art(26,40,"""
...jj...
..kkkk..
.kkIIkk.
kkIIIikk
.kyYYok.
.kYwwyk.
.kYwwyk.
.kYwwyk.
.kyYYok.
.koyyOk.
kkIiiikk""",LK)
    p.box(28,51,4,7,lambda x,y:G['wood'][(4,3,2,1)[x-28]]); p.box(25,57,10,1,G['grass'][3]); p.box(25,58,10,1,G['grass'][2])
def wordz():
    v=V(260,120,40,14); x=16; pos=[]; Y0=32; D=12
    gui,chao,jie=zg()
    for rs,w,f,gk,dy in((gui,66,zq,'H',3),(chao,81,zs,'S',0),(jie,68,zj,'M',3)):
        p=P(w,66); f(p); m=zmask(rs,w); g=und(gk); low=np.array([max(np.nonzero(m[:,i])[0],default=-1) for i in range(w)])
        for yy,xx in np.argwhere(m):
            c=p.a[yy,xx]; v.set(x+xx,Y0+dy+yy,0,c); v.rim[Y0+dy+yy,x+xx]=True
            for z in range(1,D): v.set(x+xx,Y0+dy+yy,z,(g(xx,z) if not(gk=='S' and xx<19) else G['sea'][1]) if yy>=60 else INKD)
        pos.append((x,Y0+dy,w)); x+=w+7
    v.pos=pos; X,Y,_=pos[0]
    tower(v,X+6,Y+4,Y+49,4.2,5.8,4)                       # the short upright of 归
    bunting(v,X+11,Y-5,X+65,Y+3,.4,-1,0)
    bunting(v,pos[1][0]+80,pos[1][1]+1,pos[2][0]+17,pos[2][1]-1,.8,-1,2)
    return v
CAM=dict(en=dict(d=330,up=.42,cy=.5),zh=dict(d=330,up=.34,cy=.5))
def build(lang,scale=8):
    if lang=='zh': v=wordz()
    else:
        v=word(); x,y,w=v.pos[5]; t=y-2
        bunting(v,x+1,t-9,v.pos[4][0]+2,v.pos[4][1]-3,.5,-1,0); bunting(v,x+11,t-9,v.pos[7][0]+3,v.pos[7][1]-2,.8,-1,2)
    return render(v,scale,CAM[lang])
if __name__=='__main__':
    for lang,name in(('en','title.png'),('zh','title.zh-cn.png')):
        im=build(lang,int(sys.argv[2]) if len(sys.argv)>2 else 16); im.save(os.path.join(sys.argv[1],name),optimize=True); print(name,*im.size)
