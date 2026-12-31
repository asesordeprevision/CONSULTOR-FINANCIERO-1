# Reels de autoridad enero 2027: fotos reales + texto (1080x1920, sin música). Uso: python3 mk_reels.py
import os, subprocess, textwrap
from PIL import Image, ImageFilter, ImageDraw, ImageFont, ImageOps
F='../../../fotos_nogalar/'
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
W,H=1080,1920; GOLD=(243,210,122); GREEN=(15,42,28); OLIVE=(123,138,60)
def font(p,s): return ImageFont.truetype(p,s)
def base(photo):
    im=ImageOps.exif_transpose(Image.open(F+photo)).convert('RGB')
    if im.width>im.height:
        bg=ImageOps.fit(im,(W,H)).filter(ImageFilter.GaussianBlur(40))
        bg=Image.blend(bg,Image.new('RGB',(W,H),GREEN),0.45)
        fg=im.resize((W,int(im.height*W/im.width)))
        bg.paste(fg,(0,300)); return bg
    return ImageOps.fit(im,(W,H),centering=(0.5,0.4))
def overlay(lines,big=False):
    o=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(o)
    # firma arriba (debajo de la zona segura de 250 px)
    d.rounded_rectangle((60,250,1020,330),20,fill=(15,42,28,215))
    d.text((W//2,290),"ABRAHAM CUTIPA · Especialista en Previsión Familiar",font=font(B,30),fill=GOLD,anchor='mm')
    f=font(B,66 if big else 56); wrap=22 if big else 26
    txt=[]
    for l in lines: txt+=textwrap.wrap(l,wrap)
    lh=int(f.size*1.25); h=len(txt)*lh+80; y0=1560-h
    d.rounded_rectangle((50,y0,1030,1560),34,fill=(15,42,28,225))
    y=y0+40
    for t in txt:
        d.text((W//2,y+lh//2),t,font=f,fill=(255,255,255),anchor='mm'); y+=lh
    return o
def closing(word,line):
    im=Image.new('RGB',(W,H),GREEN); d=ImageDraw.Draw(im)
    lg=Image.open('../../carrusel_dic/logo_pf_blanco.png').convert('RGBA'); lg.thumbnail((520,300)); im.paste(lg,((W-lg.width)//2,300),lg)
    d.text((W//2,760),"Comente",font=font(R,64),fill=(255,255,255),anchor='mm')
    d.rounded_rectangle((170,830,910,1010),40,fill=OLIVE,outline=GOLD,width=6)
    s=110
    while d.textlength(word,font=font(B,s))>680: s-=4
    d.text((W//2,920),word,font=font(B,s),fill=(255,255,255),anchor='mm')
    y=1090
    for t in textwrap.wrap(line,28):
        d.text((W//2,y),t,font=font(R,50),fill=(255,255,255),anchor='mm'); y+=66
    d.text((W//2,1420),"ABRAHAM CUTIPA",font=font(B,52),fill=GOLD,anchor='mm')
    d.text((W//2,1485),"Especialista en Previsión Familiar · Grupo Gayosso MTY",font=font(R,32),fill=(255,255,255),anchor='mm')
    d.text((W//2,1555),"WhatsApp 81 1627 6206",font=font(B,46),fill=(255,255,255),anchor='mm')
    return im
REELS={
 'reel1_plan':('PLAN',"y le explico cómo funciona, sin compromiso.",[
  ('sala_velacion_vacia_amplia.jpg',["Cuando fallece alguien sin plan, la familia tiene unas horas para decidir lo que nunca habló."],True),
  ('pasillo_salas_luz.jpg',["Qué funeraria. Qué sala. ¿Inhumación o cremación?"],False),
  ('sala_catafalco_helechos_2.jpg',["Ataúd, urna, traslado y dónde van a descansar."],False),
  ('recepcion_logo_g.jpg',["Y pagarlo todo esa misma noche."],False),
  ('abraham_sala_velacion_nogalar.jpg',["Un plan de previsión deja esas decisiones tomadas, con precio congelado desde hoy."],False)]),
 'reel2_ambivalente':('AMBIVALENTE',"y le mando la comparación de las 3 categorías.",[
  ('capilla_ecumenica_bancas_techo.jpg',["La pregunta que más frena a las familias: ¿y si luego cambiamos de opinión?"],True),
  ('sala_catafalco_vertical_2.jpg',["Los planes Gayosso son AMBIVALENTES."],False),
  ('capilla_ecumenica_altar_cruz.jpg',["Contrata hoy y la familia elige al momento: inhumación o cremación."],False),
  ('nichos_ventanal_sierra.jpg',["Si es cremación, incluye urna y ataúd de presentación para la velación."],False),
  ('abraham_capilla_ecumenica_2.jpg',["Y es 100% transferible: usted decide quién lo usa."],False)]),
 'reel3_nicho':('NICHO',"y le mando opciones y niveles.",[
  ('nichos_pasillo_largo.jpg',["Antes de comprar un nicho, pregunte esto."],True),
  ('nichos_columna_madera_cristal.jpg',["1. ¿Es a perpetuidad? En Gayosso sí: al liquidar recibe su título de derecho de uso."],False),
  ('nichos_detalle_cristal.jpg',["2. ¿Hay cuota anual? Sí: se paga desde los 6 meses o el primer uso."],False),
  ('nichos_sala_olivo.jpg',["3. Al corriente, el lugar es de su familia para siempre."],False),
  ('nichos_ventanal_sierra.jpg',["4. ¿Cuántas urnas caben? Hay nichos para 2, 4 y familiares."],False),
  ('abraham_fachada_cielo.jpg',["Se lo explico todo antes de firmar, no después."],False)]),
 'reel4_papas':('PAPÁS',"y le explico cómo armarlo para su familia.",[
  ('abraham_recepcion.jpg',["Un detalle del contrato que casi nadie conoce y que protege a su familia."],True),
  ('lobby_ventanal_duela.jpg',["Si el titular fallece antes de terminar de pagar, Gayosso condona su propio servicio."],False),
  ('pasillo_olivo_luz.jpg',["Condiciones: al corriente, 25% pagado, 90 días desde la firma y de 18 a 60 años al firmar."],False),
  ('sala_amplia_olivo.jpg',["Si sus papás pasan de 60, conviene que el titular sea usted y ellos los usuarios."],False),
  ('abraham_letras_gayosso.jpg',["Usted contrata. Ellos quedan protegidos."],False)]),
}
os.makedirs('tmp',exist_ok=True)
for name,(word,line,slides) in REELS.items():
    parts=[]
    for i,(ph,lines,big) in enumerate(slides):
        dur=3.5 if i==0 else 5
        b=base(ph); b.save(f'tmp/{name}_{i}_bg.jpg',quality=92); overlay(lines,big).save(f'tmp/{name}_{i}_ov.png')
        fr=int(dur*30); out=f'tmp/{name}_{i}.mp4'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i',f'tmp/{name}_{i}_bg.jpg','-i',f'tmp/{name}_{i}_ov.png','-filter_complex',
          f"[0]scale=1188:2112,zoompan=z='1+0.0008*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s={W}x{H}:fps=30[b];[b][1]overlay,fade=in:st=0:d=0.3,fade=out:st={dur-0.3}:d=0.3,format=yuv420p",
          '-t',str(dur),'-c:v','libx264','-crf','23','-preset','medium',out],check=True); parts.append(out)
    closing(word,line).save(f'tmp/{name}_end.png')
    out=f'tmp/{name}_end.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i',f'tmp/{name}_end.png','-vf','fade=in:st=0:d=0.3,format=yuv420p','-t','4.5','-r','30','-c:v','libx264','-crf','23',out],check=True); parts.append(out)
    open('tmp/list.txt','w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','tmp/list.txt','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','copy','-c:a','aac','-movflags','+faststart',f'{name}.mp4'],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','1.5','-i',f'{name}.mp4','-frames:v','1',f'{name}_portada.jpg'],check=True)
    print(name)
