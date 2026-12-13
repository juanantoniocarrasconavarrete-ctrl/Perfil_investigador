"""Genera los dos productos del taller a partir del JSON de analizar.py:
  python3 -I productos.py informe.json DIRECTORIO_SALIDA
Crea Taller-de-Skills.xlsx (inventario, hallazgos, solapes) e Infografia-Skills.png/.pdf."""
import json,sys,os,html,subprocess,tempfile
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
d=json.load(open(sys.argv[1],encoding='utf8')); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
CRIT={'P1':'Qué hace (≥8 palabras)','P2':'Cuándo usarla','P3':'Cuándo no + derivación','P4':'Secuencia visible (≥3 encabezados)','P5':'Encabezado de modo','P6':'Descripción ≤90 palabras'}
n=d['evaluadas']; inv=d['inventario']
cumple={c:sum(1 for i in inv if c not in i['incumple']) for c in CRIT}
for x in inv:
    if x['palabras']>90 and 'P6' not in x['incumple']: x['incumple'].append('P6')
cumple['P6']=sum(1 for x in inv if 'P6' not in x['incumple'])
claras=sum(1 for i in inv if not i['incumple'])
# ---------- EXCEL
wb=Workbook(); H=PatternFill('solid',fgColor='1C5FBF'); W=Font(color='FFFFFF',bold=True)
def hoja(ws,cab,filas,anchos):
    ws.append(cab)
    for c in ws[1]: c.fill=H;c.font=W;c.alignment=Alignment(wrap_text=True,vertical='center')
    for f in filas: ws.append(f)
    for i,a in enumerate(anchos,1): ws.column_dimensions[get_column_letter(i)].width=a
    for r in ws.iter_rows(min_row=2):
        for c in r: c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.freeze_panes='A2'
r=wb.active; r.title='Resumen'
hoja(r,['Indicador','Valor'],[['Skills evaluadas',n],['Skills que cumplen P1–P6',claras],['% claras',f'=ROUND(B3/B2*100,1)'],['Fallos estructurales',len(d['fallos'])],['Incumplimientos pedagógicos',len(d['ped'])]]+[[f'{c} · {t}',f'=COUNTA(Inventario!A2:A{n+1})-COUNTIF(Inventario!{get_column_letter(7+i)}2:{get_column_letter(7+i)}{n+1},"NO")'] for i,(c,t) in enumerate(CRIT.items())],[34,14])
i=wb.create_sheet('Inventario')
hoja(i,['Skill','Función','Cuándo usar','No usar para','Encabezados','Palabras descr.']+list(CRIT),[[x['skill'],x['funcion'],x['usar'],x['no_usar'],x['encabezados'],x['palabras']]+[('NO' if c in x['incumple'] else 'sí') for c in CRIT] for x in inv],[30,50,40,40,12,12]+[10]*6)
for row in i.iter_rows(min_row=2,min_col=7,max_col=12):
    for c in row: c.fill=PatternFill('solid',fgColor='FFD6D6' if c.value=='NO' else 'D8F3DC')
h=wb.create_sheet('Hallazgos')
hoja(h,['Skill','Criterio','Evidencia','Corrección propuesta (requiere aprobación)'],[[a,b,c,{'P1':'Ampliar la primera oración: qué hace la skill','P2':'Agregar «Usar para/al/cuando…»','P3':'Agregar «No usar para … (→ skill)»','P4':'Estructurar el modo de trabajo en ≥3 encabezados','P5':'Declarar encabezado de modo o convenciones comunes'}.get(b,'')] for a,b,c in d['ped']]+[[a,'T',f,'Corregir antes de publicar'] for a,f in [(x.split(' ')[1].rstrip(':'),x) for x in d['fallos']]],[30,10,60,50])
s=wb.create_sheet('Solapes')
hoja(s,['Skill A','Skill B','Jaccard'],[list(x) for x in d['solapes']],[30,30,10])
wb.save(out+'/Taller-de-Skills.xlsx')
# ---------- INFOGRAFÍA
pal=['#0E7C86','#7B3FA0','#D9480F','#2B8A3E','#C2255C','#1C5FBF']
barras=''.join(f'<div class="b"><div class="l"><b style="color:{pal[k]}">{c}</b> {html.escape(t)}</div><div class="t"><div style="width:{cumple[c]/n*100:.0f}%;background:{pal[k]}"></div></div><div class="v">{cumple[c]}/{n}</div></div>' for k,(c,t) in enumerate(CRIT.items()))
peores=sorted(inv,key=lambda x:-len(x['incumple']))[:5]
pe=''.join(f'<li><b>{x["skill"]}</b> <span>{", ".join(x["incumple"]) or "—"}</span></li>' for x in peores if x['incumple']) or '<li>Ninguna</li>'
pasos=''.join(f'<div class="p" style="background:{pal[k]}"><b>{k+1}</b>{t}</div>' for k,t in enumerate(['Auditar estructura','Medir claridad P1–P6','Proponer correcciones','Re-probar enrutamiento','Sincronizar Drive']))
page=f'''<!doctype html><meta charset="utf-8"><style>*{{box-sizing:border-box}}body{{margin:0;width:1200px;font-family:'Segoe UI',Arial,sans-serif;background:#F6F3FF;color:#222}}
.h{{background:linear-gradient(120deg,#1C5FBF,#7B3FA0,#C2255C);color:#fff;padding:36px 44px}}.h h1{{margin:0;font-size:44px}}.h p{{margin:6px 0 0;font-size:18px}}
.k{{display:flex;gap:18px;padding:24px 44px 0}}.k div{{flex:1;background:#fff;border-radius:18px;padding:18px;text-align:center;box-shadow:0 3px 10px #0002}}.k b{{display:block;font-size:46px}}
.s{{padding:20px 44px}}.s h2{{margin:0 0 10px;color:#1C5FBF}}.b{{display:flex;align-items:center;gap:12px;margin:9px 0}}.l{{width:330px;font-size:16px}}.t{{flex:1;background:#E4E0F2;height:22px;border-radius:11px;overflow:hidden}}.t div{{height:100%}}.v{{width:60px;font-weight:bold}}
.two{{display:flex;gap:24px;padding:0 44px 18px}}.two>div{{flex:1;background:#fff;border-radius:18px;padding:18px;box-shadow:0 3px 10px #0002}}li{{margin:6px 0}}li span{{color:#C2255C;font-weight:bold;float:right}}ul{{padding-left:18px}}
.f{{display:flex;gap:10px;padding:0 44px 28px}}.p{{flex:1;color:#fff;border-radius:16px;padding:16px;font-size:16px;text-align:center}}.p b{{display:block;font-size:30px}}</style>
<div class="h"><h1>Salud de mis skills</h1><p>Auditoría de estructura y claridad pedagógica · rúbrica P1–P6</p></div>
<div class="k"><div><b style="color:#1C5FBF">{n}</b>skills evaluadas</div><div><b style="color:#2B8A3E">{claras}</b>cumplen P1–P6</div><div><b style="color:#C2255C">{len(d["ped"])}</b>incumplimientos</div><div><b style="color:#D9480F">{len(d["fallos"])}</b>fallos estructurales</div></div>
<div class="s"><h2>Cumplimiento por criterio</h2>{barras}</div>
<div class="two"><div><h2 style="margin-top:0;color:#7B3FA0">Skills con más incumplimientos</h2><ul>{pe}</ul></div><div><h2 style="margin-top:0;color:#0E7C86">Solapes léxicos ≥ 0,25</h2><ul>{''.join(f'<li>{a} ↔ {b} <span>{j}</span></li>' for a,b,j in d["solapes"]) or '<li>Ninguno</li>'}</ul></div></div>
<div class="f">{pasos}</div>'''
open(out+'/infografia.html','w',encoding='utf8').write(page)
js="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:900},deviceScaleFactor:2});await p.goto('file://'+process.argv[2]);const h=await p.evaluate(()=>document.body.scrollHeight);await p.screenshot({path:process.argv[3],clip:{x:0,y:0,width:1200,height:h}});await b.close()})()"
open(out+'/_shot.js','w').write(js)
subprocess.run(['node',out+'/_shot.js',out+'/infografia.html',out+'/Infografia-Skills.png'],check=True)
os.remove(out+'/_shot.js'); os.remove(out+'/infografia.html')
print('OK',out)
