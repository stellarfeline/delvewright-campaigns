"""vox.py: a small voxel painter for the title (title.py). One voxel is one texture pixel; x right, y down, z away from the reader (0 is the letters' face)."""
import numpy as np, math
from PIL import Image, ImageDraw
def hsh(*a):
    h=2166136261
    for v in a: h=((h^(int(v)&0xffffffff))*16777619)&0xffffffff; h^=h>>13
    return h
def rnd(*a): return (hsh(*a)%9973)/9973
def hx(s): return [tuple(int(c[i:i+2],16) for i in (0,2,4)) for c in s.split()]
INK=(24,19,34)
class V:
    def __init__(s,W,H,D,z0): s.W,s.H,s.D,s.z0=W,H,D,z0; s.c=np.zeros((D,H,W,3),np.float32); s.o=np.zeros((D,H,W),bool); s.g=np.zeros((D,H,W),bool); s.rim=np.zeros((H,W),bool)
    def set(s,x,y,z,c,glow=False):
        x,y,z=int(x),int(y),int(z)+s.z0
        if 0<=x<s.W and 0<=y<s.H and 0<=z<s.D: s.c[z,y,x]=c; s.o[z,y,x]=True; s.g[z,y,x]=glow
    def cut(s,x,y,z):
        s.o[int(z)+s.z0,int(y),int(x)]=False
def render(v,scale=8,cam=dict(d=620,up=-.34,cy=.5),ss=2,ink=.95):
    """perspective from a little below; every open face is one quad, far ones first"""
    o=v.o; P=np.pad(o,1); S=scale*ss
    n=dict(f=~P[:-2,1:-1,1:-1],b=~P[1:-1,2:,1:-1],t=~P[1:-1,:-2,1:-1],l=~P[1:-1,1:-1,:-2],r=~P[1:-1,1:-1,2:])
    ys,xs=np.nonzero(o.any(0)); cx=(xs.min()+xs.max()+1)/2; cy=ys.min()+(ys.max()-ys.min())*cam['cy']
    a=cam['up']; ca,sa=math.cos(a),math.sin(a); d=cam['d']; Wp=int((v.W+30)*S); Hp=int((v.H+30)*S)
    def pj(x,y,z):
        X=x-cx; Y=y-cy; Z=z-v.z0; y2=Y*ca+Z*sa; z2=-Y*sa+Z*ca
        k=d/(d+z2); return (Wp/2+X*k*S,Hp/2+y2*k*S)
    # light from the upper left in front: a face in shadow of something nearer the reader is darker and cooler
    def occ(z,y,x):
        h=0
        for q in range(1,13):
            X,Y,Z=x-int(q*.55),y-int(q*.95),z-q
            if Z<0: break
            if X>=0 and Y>=0 and o[Z,Y,X]: return 1
        return 0
    im=Image.new('RGBA',(Wp,Hp)); dr=ImageDraw.Draw(im)
    for z in range(v.D-1,-1,-1):
        L=np.argwhere(o[z]); fr=[]
        for y,x in L:
            c=v.c[z,y,x]; g=v.g[z,y,x]
            for k,sh in (('b',.40),('r',.56),('l',.72),('t',1.1)):
                if n[k][z,y,x]:
                    if k=='b': q=[(x,y+1,z),(x+1,y+1,z),(x+1,y+1,z+1),(x,y+1,z+1)]
                    elif k=='t': q=[(x,y,z),(x+1,y,z),(x+1,y,z+1),(x,y,z+1)]
                    elif k=='l': q=[(x,y,z),(x,y+1,z),(x,y+1,z+1),(x,y,z+1)]
                    else: q=[(x+1,y,z),(x+1,y+1,z),(x+1,y+1,z+1),(x+1,y,z+1)]
                    e=max(sh,.92) if g else sh*(1-.028*max(0,z-v.z0))
                    q=[pj(*p) for p in q]; dr.polygon(q,fill=tuple(int(min(255,w*e+u*(1-min(1,e))*.35)) for w,u in zip(c,(40,40,90))))
            if n['f'][z,y,x]: fr.append((y,x))
        for y,x in fr:
            c=v.c[z,y,x]; e=1.0
            if not v.g[z,y,x]:
                if n['t'][z,y,x]: e*=1.20
                elif n['l'][z,y,x]: e*=1.09
                if n['b'][z,y,x]: e*=.80
                elif n['r'][z,y,x]: e*=.88
                if occ(z,y,x): e*=.66
                elif z>0:
                    w=o[z-1,max(0,y-1):y+2,max(0,x-1):x+2].sum(); e*=1-.045*min(w,5)
            q=[pj(*p) for p in ((x,y,z),(x+1,y,z),(x+1,y+1,z),(x,y+1,z))]
            dr.polygon(q,fill=tuple(int(min(255,w*e+u*(1-min(1,e))*.45)) for w,u in zip(c,(40,46,110))))
            if z==v.z0 and v.rim[y,x]:              # the thin lit rim round a letter's face
                a4=[(0,1,'t',.62),(3,2,'b',.40),(0,3,'l',.5),(1,2,'r',.36)]
                for i,j,k,f in a4:
                    if n[k][z,y,x]:
                        t=.34; mx=lambda A,B:(A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t)
                        o1={0:3,1:2} if k=='t' else {3:0,2:1} if k=='b' else {0:1,3:2} if k=='l' else {1:0,2:3}
                        dr.polygon([q[i],q[j],mx(q[j],q[o1[j]]),mx(q[i],q[o1[i]])],fill=tuple(int(w*(1-f)+255*f) for w in c))
    r=ink*S; A=im.getchannel('A')
    if r>0:
        B=np.array(A)>0; H2,W2=B.shape; q=np.zeros_like(B)
        for i in range(32):
            t=i/32*2*math.pi; dx,dy=int(round(r*math.cos(t))),int(round(r*math.sin(t)))
            q|=np.roll(np.roll(B,dy,0),dx,1)
        for f in(.35,.7):
            for i in range(16):
                t=i/16*2*math.pi; q|=np.roll(np.roll(B,int(round(f*r*math.sin(t))),0),int(round(f*r*math.cos(t))),1)
        base=Image.new('RGBA',im.size); base.paste(INK+(255,),mask=Image.fromarray((q*255).astype(np.uint8))); im=Image.alpha_composite(base,im)
    im=im.resize((Wp//ss,Hp//ss),Image.BOX); return im.crop(im.getbbox())
