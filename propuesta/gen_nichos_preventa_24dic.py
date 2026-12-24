s=open('nichos_preventa_150_nogalar_22dic.html').read()
def R(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
R('Previsión Familiar · Martes 22 de diciembre','Previsión Familiar · Diciembre 2026')
R('quedan 9 días · hasta el jueves 31','quedan 7 días · hasta el jueves 31')
R('Mié 23 9:00–16:00 · <b>jue 24 9:00–13:00</b> · sáb 26 9:00–13:00, con folio y cita','<b>Sáb 26 9:00–13:00</b> · 28 al 31 9:00–16:00, con folio y cita')
R('WhatsApp 81 1627 6206','WhatsApp 81 8113 0365')
R('QUEDAN 9 DÍAS','QUEDAN 7 DÍAS')
open('nichos_preventa_150_nogalar_24dic.html','w').write(s)
