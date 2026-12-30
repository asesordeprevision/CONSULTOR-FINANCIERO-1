from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np
rng=np.random.default_rng(7)
S='/tmp/claude-0/s/236460744095/scratchpad/silla'
o=Image.open(S+'/../silla_in/orig.jpg').convert('RGB')
a=np.array(o).astype(float)
x0,x1,y0,y1=650,1080,30,195
ys,xs=np.mgrid[0:300,520:1080]
reg=a[0:300,520:1080]
lum=reg.mean(2)
inbox=(xs>=x0-10)&(ys>=y0-10)&(ys<=y1+10)
ok=(~inbox)&(lum>185)
X=np.stack([np.ones(ok.sum()),xs[ok],ys[ok],xs[ok]**2,ys[ok]**2,xs[ok]*ys[ok],ys[ok]**3],1).astype(float)
X[:,1:]/=1000.0
coef=np.linalg.lstsq(X,reg[ok],rcond=None)[0]
gy,gx=np.mgrid[0:300,520:1080]
G=np.stack([np.ones(gx.size),gx.ravel(),gy.ravel(),gx.ravel()**2,gy.ravel()**2,gx.ravel()*gy.ravel(),gy.ravel()**3],1).astype(float);G[:,1:]/=1000.0
fit=(G@coef).reshape(300,560,3)
w=np.zeros((300,560));
for yy in range(300):
  for xx in range(560):
    X0=xx+520
    dx=min(X0-(x0-25),1e9);dy=min(yy-(y0-25),(y1+25)-yy)
    w[yy,xx]=np.clip(min(dx,dy)/25,0,1)
fit+=np.random.default_rng(1).normal(0,0.8,fit.shape)
a[0:300,520:1080]=reg*(1-w[...,None])+fit*w[...,None]
bg=Image.fromarray(np.clip(a,0,255).astype('uint8'))
W,Hh=1080,1350
def ridge(ctrl,rough,seed):
    r=np.random.default_rng(seed)
    xs=np.arange(W);cx=[c[0] for c in ctrl];cy=[c[1] for c in ctrl]
    y=np.interp(xs,cx,cy)
    n=np.zeros(W)
    for f,amp in [(6,1),(14,.55),(40,.3),(120,.15)]:
        ph=r.uniform(0,6.28);k=r.uniform(0.5,1.5,size=f+2)
        n+=amp*np.interp(xs,np.linspace(0,W,f+2),r.uniform(-1,1,f+2))
    return y+n*rough
def layer(yline,top_col,bot_col,haze,sky):
    m=np.zeros((Hh,W));yy=np.arange(Hh)[:,None]
    m=np.clip((yy-yline[None,:])+0.5,0,1)*np.clip((800-yy)/60,0,1)
    col=np.zeros((Hh,W,3))
    for i in range(3):
        t=np.clip((yy-yline[None,:])/220,0,1)
        col[...,i]=top_col[i]*(1-t)+bot_col[i]*t
    col=col*(1-haze)+sky*haze
    return m,col
sky=np.array(bg).astype(float)
comp=sky.copy()
# sierra lejana (muy brumosa)
y_far=ridge([(0,600),(200,575),(420,590),(700,560),(900,585),(1080,570)],10,3)
m,c=layer(y_far,(205,160,150),(185,145,140),0.55,sky);comp=comp*(1-m[...,None])+c*m[...,None]
# Cerro de la Silla: masivo ancho, Pico Norte (izq) y Pico de la Silla (der, más alto) con la silla al centro
ctrl=[(-10,650),(90,628),(180,596),(260,548),(318,500),(360,462),(392,438),(414,430),(432,438),(456,458),(486,486),(516,500),(546,502),(574,490),(600,466),(626,432),(650,400),(670,380),(688,374),(704,382),(728,404),(760,428),(800,450),(860,474),(930,500),(1010,530),(1090,556)]
y_s=ridge(ctrl,7,11)
m,c=layer(y_s,(170,118,116),(118,86,92),0.28,sky)
# textura de cañadas: bandas verticales de ruido
tex=rng.normal(0,1,(Hh//6+2,W//3+2));tex=np.array(Image.fromarray(((tex+3)*40).clip(0,255).astype('uint8')).resize((W,Hh),Image.BICUBIC)).astype(float)/255-0.5
tex=np.array(Image.fromarray(((tex+.5)*255).astype('uint8')).filter(ImageFilter.GaussianBlur((3)))).astype(float)/255-.5
c=c*(1+tex[...,None]*0.18)
# luz de atardecer en crestas
yy=np.arange(Hh)[:,None];d=yy-y_s[None,:]
rim=np.exp(-np.clip(d,0,None)/5)*m
c=c+rim[...,None]*np.array([70,45,25])
comp=comp*(1-m[...,None])+c*m[...,None]
comp=np.clip(comp,0,255)
out=Image.fromarray(comp.astype('uint8'))
# sol asomando en la silla
glow=Image.new('L',(W,Hh),0);ImageDraw.Draw(glow).ellipse((450,430,610,590),fill=255);glow=glow.filter(ImageFilter.GaussianBlur(34))
mm=Image.fromarray((m*255).astype('uint8'))
g=np.array(glow).astype(float)*0.5*(1-0.75*m);out=Image.composite(Image.new('RGB',(W,Hh),(255,232,186)),out,Image.fromarray(g.astype('uint8')))
disk=Image.new('L',(W,Hh),0);ImageDraw.Draw(disk).ellipse((500,462,560,522),fill=255);disk=ImageChops.subtract(disk,mm).filter(ImageFilter.GaussianBlur(1.5))
out=Image.composite(Image.new('RGB',(W,Hh),(255,246,220)),out,disk)
out=out.filter(ImageFilter.GaussianBlur(0.4))
mask=Image.open(S+'/mask.png').convert('L').filter(ImageFilter.GaussianBlur(0.8))
out=Image.composite(o,out,mask)
out.save(S+'/fondo_silla.jpg',quality=93);out.resize((540,675)).save(S+'/fchk.jpg')
