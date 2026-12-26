# Tablero CEO de previsión: genera tablero_ceo_prevision.xlsx (muestra con datos ficticios en Prospectos).
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from datetime import date

VERDE="1F4D3A"; DORADO="C9A646"; CLARO="EEF4F0"
hdr_font=Font(bold=True,color="FFFFFF"); hdr_fill=PatternFill("solid",fgColor=VERDE)
gold_fill=PatternFill("solid",fgColor=DORADO); light=PatternFill("solid",fgColor=CLARO)
thin=Side(style="thin",color="BBBBBB"); box=Border(left=thin,right=thin,top=thin,bottom=thin)
N=400  # filas preparadas

ETIQ=["0 Nuevo","1 Contestó","2 Calificado","3 Folio","4 Cita","5 Firmó","X No interesado"]
ANUNCIOS=["A Nogalar 2026","B Últimos días","A2 Nogalar 2026","B2 Últimos días","Otro / orgánico"]
CANAL=["WhatsApp","Messenger","Llamada"]
PIDIO=["2 Esencial + nicho","Universal 2+1","Premier 2+1","Nicho solo","1 servicio","3 Esencial","Otro"]
SEDE=["Nogalar","Capillas Marianas","Jardines del Descanso"]
PRODUCTO=PIDIO
PAGO=["TDC 48","TDC 36","Débito 36","Enganche 35 m","12 meses","3 exhibiciones","Contado","Contado diferido"]

wb=Workbook()

# ---------- Listas ----------
L=wb.active; L.title="Listas"
cols={"A":("Etiqueta",ETIQ),"B":("Anuncio",ANUNCIOS),"C":("Canal",CANAL),"D":("Qué pidió / producto",PIDIO),"E":("Sede",SEDE),"F":("Forma de pago",PAGO)}
for c,(t,vals) in cols.items():
    L[f"{c}1"]=t; L[f"{c}1"].font=hdr_font; L[f"{c}1"].fill=hdr_fill
    for i,v in enumerate(vals,2): L[f"{c}{i}"]=v
    L.column_dimensions[c].width=24
L["H1"]="Puedes agregar anuncios o productos al final de cada columna."; L["H1"].font=Font(italic=True,color="666666")

# ---------- Prospectos ----------
P=wb.create_sheet("Prospectos",0)
heads=["Fecha","Prospecto (nombre corto o últimos 4 dígitos)","Anuncio","Canal","Qué pidió","Sede","Etiqueta","Nivel","Siguiente acción","Fecha siguiente","Producto cerrado","Forma de pago","Notas"]
widths=[11,26,18,11,20,14,15,7,30,13,20,16,34]
for i,(h,w) in enumerate(zip(heads,widths),1):
    c=P.cell(1,i,h); c.font=hdr_font; c.fill=hdr_fill; c.alignment=Alignment(wrap_text=True,vertical="center"); c.border=box
    P.column_dimensions[c.column_letter].width=w
P.row_dimensions[1].height=32; P.freeze_panes="C2"

ej=[ # fecha, anuncio, canal, pidió, sede, etiqueta, acción, días a sig, producto, pago
 (date(2026,12,14),"A Nogalar 2026","WhatsApp","2 Esencial + nicho","Nogalar","5 Firmó","Bienvenida + kit",None,"2 Esencial + nicho","TDC 48"),
 (date(2026,12,15),"A Nogalar 2026","WhatsApp","Universal 2+1","Nogalar","4 Cita","Cierre en mesa",date(2026,12,28),"",""),
 (date(2026,12,15),"A Nogalar 2026","WhatsApp","2 Esencial + nicho","Nogalar","3 Folio","Confirmar cita sáb 26",date(2026,12,26),"",""),
 (date(2026,12,16),"B Últimos días","Messenger","Nicho solo","Nogalar","3 Folio","Mandar INE pendiente",date(2026,12,26),"",""),
 (date(2026,12,17),"A Nogalar 2026","WhatsApp","Premier 2+1","Nogalar","2 Calificado","Pedir correo para cita",date(2026,12,26),"",""),
 (date(2026,12,18),"A Nogalar 2026","WhatsApp","2 Esencial + nicho","Nogalar","2 Calificado","Toque 2 Legado",date(2026,12,27),"",""),
 (date(2026,12,19),"A Nogalar 2026","WhatsApp","1 servicio","Nogalar","2 Calificado","Enviar 3 categorías",date(2026,12,28),"",""),
 (date(2026,12,21),"A Nogalar 2026","WhatsApp","2 Esencial + nicho","Nogalar","1 Contestó","Calificar con menú 1–4",date(2026,12,26),"",""),
 (date(2026,12,21),"A Nogalar 2026","Messenger","Universal 2+1","Capillas Marianas","1 Contestó","Pasar a WhatsApp",date(2026,12,27),"",""),
 (date(2026,12,22),"A Nogalar 2026","WhatsApp","Nicho solo","Nogalar","1 Contestó","Enviar catálogo nichos",date(2026,12,26),"",""),
 (date(2026,12,22),"A Nogalar 2026","WhatsApp","2 Esencial + nicho","Nogalar","0 Nuevo","Toque 1 Día D",date(2026,12,26),"",""),
 (date(2026,12,22),"A Nogalar 2026","WhatsApp","Otro","Nogalar","X No interesado","Cerrar ciclo",None,"",""),
]
for r,(f,an,ca,pi,se,et,ac,fs,pr,pa) in enumerate(ej,2):
    P.cell(r,1,f).number_format="dd-mmm"
    P.cell(r,2,f"EJEMPLO {r-1:02d}")
    for col,v in zip([3,4,5,6,7,9,11,12],[an,ca,pi,se,et,ac,pr,pa]): P.cell(r,col,v)
    if fs: P.cell(r,10,fs).number_format="dd-mmm"
for r in range(2,N+2):
    P.cell(r,8,f'=IF(G{r}="","",IF(LEFT(G{r},1)="X",-1,VALUE(LEFT(G{r},1))))')
    for c in (1,10): P.cell(r,c).number_format="dd-mmm"
    for c in range(1,14): P.cell(r,c).border=box

def dv(col,ref):
    d=DataValidation(type="list",formula1=ref,allow_blank=True); P.add_data_validation(d); d.add(f"{col}2:{col}{N+1}")
dv("C",f"=Listas!$B$2:$B$30"); dv("D",f"=Listas!$C$2:$C$10"); dv("E",f"=Listas!$D$2:$D$30")
dv("F",f"=Listas!$E$2:$E$10"); dv("G",f"=Listas!$A$2:$A$8"); dv("K",f"=Listas!$D$2:$D$30"); dv("L",f"=Listas!$F$2:$F$20")
rng=f"A2:M{N+1}"
P.conditional_formatting.add(rng,FormulaRule(formula=['$H2=5'],fill=PatternFill("solid",fgColor="CDEBD6")))
P.conditional_formatting.add(rng,FormulaRule(formula=['$H2=-1'],font=Font(color="999999"),fill=PatternFill("solid",fgColor="F2F2F2")))
P.conditional_formatting.add(rng,FormulaRule(formula=['AND($J2<>"",$J2<=TODAY(),$H2>=0,$H2<5)'],fill=PatternFill("solid",fgColor="FFF1B8")))

# ---------- Inversión ----------
I=wb.create_sheet("Inversión",1)
for i,(h,w) in enumerate(zip(["Fecha","Anuncio","Gasto Meta ($)","Conversaciones Meta","Costo por conversación"],[11,20,15,18,20]),1):
    c=I.cell(1,i,h); c.font=hdr_font; c.fill=hdr_fill; c.border=box; c.alignment=Alignment(wrap_text=True)
    I.column_dimensions[c.column_letter].width=w
I.freeze_panes="A2"
real=[(14,"A Nogalar 2026",175.69,11),(15,"A Nogalar 2026",249,28),(16,"A Nogalar 2026",256,20),(17,"A Nogalar 2026",201,12),
      (18,"A Nogalar 2026",244,18),(19,"A Nogalar 2026",163,10),(20,"A Nogalar 2026",35.96,4),(21,"A Nogalar 2026",373.90,37),
      (22,"A Nogalar 2026",262.37,24),(23,"A2 Nogalar 2026",None,None),(24,"A2 Nogalar 2026",None,None),(25,"A2 Nogalar 2026",None,None),(26,"A2 Nogalar 2026",None,None)]
for r,(d,an,g,cv) in enumerate(real,2):
    I.cell(r,1,date(2026,12,d)).number_format="dd-mmm"; I.cell(r,2,an)
    if g is not None: I.cell(r,3,g); I.cell(r,4,cv)
for r in range(2,N+2):
    I.cell(r,3).number_format='"$"#,##0.00'; I.cell(r,1).number_format="dd-mmm"
    I.cell(r,5,f'=IF(OR(C{r}="",D{r}="",D{r}=0),"",C{r}/D{r})').number_format='"$"#,##0.00'
    for c in range(1,6): I.cell(r,c).border=box
d=DataValidation(type="list",formula1="=Listas!$B$2:$B$30",allow_blank=True); I.add_data_validation(d); d.add(f"B2:B{N+1}")
I["G1"]="Cifras reales del anuncio A (14–22 dic, día de Meta). Del 23 en adelante llena A2 / B2."; I["G1"].font=Font(italic=True,color="666666")

# ---------- Tablero ----------
T=wb.create_sheet("Tablero",0)
T.column_dimensions["A"].width=34
for c in "BCDEF": T.column_dimensions[c].width=17
def title(cell,text):
    T[cell]=text; T[cell].font=Font(bold=True,size=13,color="FFFFFF"); T[cell].fill=hdr_fill
def hdr(row,vals):
    for i,v in enumerate(vals):
        c=T.cell(row,1+i,v); c.font=Font(bold=True); c.fill=gold_fill; c.border=box; c.alignment=Alignment(wrap_text=True,horizontal="center")
T["A1"]="TABLERO CEO · PREVISIÓN GAYOSSO MONTERREY"; T["A1"].font=Font(bold=True,size=16,color=VERDE)
T["A2"]="Se calcula solo con las pestañas Prospectos e Inversión. Muestra con prospectos de EJEMPLO: bórralos y empieza a llenar."
T["A2"].font=Font(italic=True,color="666666")
PR=f"Prospectos!$H$2:$H${N+1}"; GA=f"Inversión!$C$2:$C${N+1}"; CV=f"Inversión!$D$2:$D${N+1}"

title("A4","1 · EMBUDO (¿dónde se cae la venta?)")
hdr(5,["Etapa","Acumulado","% vs etapa anterior","Mínimo","Estado"])
emb=[("Conversaciones (Meta)",f"=SUM({CV})",None,None),
     ("Registradas en la hoja",f'=COUNTA(Prospectos!$B$2:$B${N+1})',None,None),
     ("1 Contestó la 1ª pregunta",f'=COUNTIF({PR},">=1")',"B7",0.5),
     ("2 Calificado",f'=COUNTIF({PR},">=2")',"B8",0.6),
     ("3 Folio (correo)",f'=COUNTIF({PR},">=3")',"B9",0.25),
     ("4 Cita / presentación",f'=COUNTIF({PR},">=4")',"B10",0.5),
     ("5 Firmó",f'=COUNTIF({PR},">=5")',"B11",0.5)]
for r,(et,f,prev,mn) in enumerate(emb,6):
    T.cell(r,1,et).border=box; T.cell(r,2,f).border=box
    if prev:
        c=T.cell(r,3,f'=IFERROR(B{r}/{prev},"")'); c.number_format="0%"; c.border=box
        m=T.cell(r,4,mn); m.number_format="0%"; m.border=box
        T.cell(r,5,f'=IF(C{r}="","",IF(C{r}>=D{r},"✔ bien","⚠ revisar"))').border=box
T["A13"]="Nota: el % de 'Contestó' se mide contra las registradas en la hoja. Firma en línea sin cita: márcala 5 igual."
T["A13"].font=Font(italic=True,color="666666")

title("A15","2 · COSTOS (lo que de verdad cuesta cada paso)")
hdr(16,["Concepto","Monto"])
cost=[("Inversión total en Meta",f"=SUM({GA})"),("Costo por conversación",'=IFERROR(B17/B6,"")'),
      ("Costo por folio",'=IFERROR(B17/B10,"")'),("Costo por cita",'=IFERROR(B17/B11,"")'),
      ("COSTO POR CONTRATO",'=IFERROR(B17/B12,"")')]
for r,(k,f) in enumerate(cost,17):
    T.cell(r,1,k).border=box; c=T.cell(r,2,f); c.number_format='"$"#,##0'; c.border=box
T["A21"].font=Font(bold=True); T["B21"].font=Font(bold=True,size=12); T["B21"].fill=light

title("A23","3 · POR ANUNCIO (cuál trae contratos, no solo conversaciones)")
hdr(24,["Anuncio","Gasto","Conversaciones","Folios","Contratos","Costo por contrato"])
for r,an in enumerate(ANUNCIOS[:4],25):
    T.cell(r,1,an).border=box
    T.cell(r,2,f'=SUMIF(Inversión!$B$2:$B${N+1},A{r},{GA})').number_format='"$"#,##0'
    T.cell(r,3,f'=SUMIF(Inversión!$B$2:$B${N+1},A{r},{CV})')
    T.cell(r,4,f'=COUNTIFS(Prospectos!$C$2:$C${N+1},A{r},{PR},">=3")')
    T.cell(r,5,f'=COUNTIFS(Prospectos!$C$2:$C${N+1},A{r},{PR},">=5")')
    T.cell(r,6,f'=IFERROR(B{r}/E{r},"sin contrato")').number_format='"$"#,##0'
    for c in range(1,7): T.cell(r,c).border=box

title("A30","4 · QUÉ CIERRA (para decidir el próximo anuncio)")
hdr(31,["Lo que pidió","Prospectos","Firmaron","% cierre"])
for r,p in enumerate(PIDIO,32):
    T.cell(r,1,p).border=box
    T.cell(r,2,f'=COUNTIF(Prospectos!$E$2:$E${N+1},A{r})').border=box
    T.cell(r,3,f'=COUNTIF(Prospectos!$K$2:$K${N+1},A{r})').border=box
    c=T.cell(r,4,f'=IFERROR(C{r}/B{r},"")'); c.number_format="0%"; c.border=box
hdr(40,["Forma de pago (firmados)","Contratos"])
for r,p in enumerate(PAGO,41):
    T.cell(r,1,p).border=box; T.cell(r,2,f'=COUNTIF(Prospectos!$L$2:$L${N+1},A{r})').border=box

title("A50","5 · HOY")
T["A51"]="Seguimientos que tocan hoy o están atrasados"; T["A51"].border=box
T["B51"]=f'=COUNTIFS(Prospectos!$J$2:$J${N+1},"<="&TODAY(),{PR},">=0",{PR},"<5")'
T["B51"].font=Font(bold=True,size=14,color="B00020"); T["B51"].border=box
T["A52"]="En Prospectos se marcan en amarillo. Verde = firmó. Gris = no interesado."; T["A52"].font=Font(italic=True,color="666666")

out="/home/user/CONSULTOR-FINANCIERO-1/propuesta/tablero/tablero_ceo_prevision.xlsx"
wb.save(out); print(out)
