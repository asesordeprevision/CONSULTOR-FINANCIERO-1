from PIL import Image, ImageDraw, ImageFont, ImageFilter
S='/tmp/claude-0/s/236460744095/scratchpad/jd'
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
W,H=720,1280
im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
# top pill covering GAYOSSO logo (x220-500, y150-212)
d.rounded_rectangle((130,128,590,232),radius=52,fill=(15,42,28,235),outline=(217,180,90,255),width=3)
f1=ImageFont.truetype(B,30);f2=ImageFont.truetype(R,19)
def c(y,t,f,fill):
    w=d.textlength(t,font=f);d.text(((W-w)/2,y),t,font=f,fill=fill)
c(146,'ABRAHAM CUTIPA',f1,(255,255,255,255))
c(190,'Asesor de Previsión Gayosso · MTY',f2,(243,210,122,255))
# bottom band covering *247/800 (y1040-1090)
d.rectangle((0,1022,W,1118),fill=(123,138,60,245))
d.line((0,1022,W,1022),fill=(217,180,90,255),width=3)
f3=ImageFont.truetype(B,17);f4=ImageFont.truetype(B,36);f5=ImageFont.truetype(R,17)
c(1034,'INFORMES Y VISITAS POR WHATSAPP',f3,(255,255,255,235))
c(1058,'81 1627 6206',f4,(255,255,255,255))
im.save(S+'/overlay.png')
