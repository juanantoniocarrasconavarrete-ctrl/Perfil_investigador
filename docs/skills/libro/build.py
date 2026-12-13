import glob,re,html,json,sys
sys.path.insert(0,'/home/user/Perfil_investigador/docs/skills/libro')
import visuales as V
R='/home/user/Perfil_investigador/.claude/skills/'
def info(n):
    s=open(R+n+'/SKILL.md',encoding='utf8').read()
    m=re.search(r'description:\s*(.*?)\n---',s,re.S)
    d=re.sub(r'\s+',' ',m.group(1)).strip().strip('"') if m else ''
    heads=[h for h in re.findall(r'^#{2,3} (.+)$',s,re.M) if not re.match(r'(?i)(rol|cuándo|interacciones|reglas?|rutas|parámetros|modos absorbidos|propósito|formato de salida|salida|cierre|recursos|identidad|objetivo)',h)][:6]
    if not heads:
        import os
        pc=R+n+'/references/cuerpo.md'
        if os.path.exists(pc):
            heads=[h for h in re.findall(r'^#{2,3} (.+)$',open(pc,encoding='utf8').read(),re.M)][:6]
    heads=[re.sub(r'\*|`','',h) for h in heads]
    nousar=re.search(r'No usar para (.*?)(?:\.\s|\.$|$)',d)
    usar=re.search(r'Usar (?:para|al|cuando|ante|tras|antes de|sobre|en)(.*?)(?:\. No usar|\.$|$)',d)
    base=re.split(r'\. ?Usar |\. ?No usar',d)[0].rstrip('.')
    return dict(n=n,base=base,usar=re.sub(r'\. ?No usar.*$','',usar.group(0)).rstrip('. ') if usar else '',no=nousar.group(1).rstrip('.') if nousar else '',heads=heads)
caps=[
('1','Investigar y vigilar','#0E7C86','#D9F2F1','lupa',['investigador-pro','brechas-nuevas-investigativas','detector-de-brechas','vigilancia-tecnologica','prompt-investigacion','segundo-cerebro','disenador-de-estudios','analista-de-estudios','sintesis-de-evidencia','asistente-prisma'],'Buscan, verifican y ordenan conocimiento: literatura, brechas, tecnología y mercado.'),
('2','Analizar y auditar','#7B3FA0','#EBDDF5','balanza',['analisis-critico','analisis-semiotico-arei','evaluador-academico-metodologico-pro','revision-bloom-forense','ingenieria-inversa-documental'],'Examinan textos, estudios y material docente con criterio explícito.'),
('3','Revisar trabajos y pruebas','#D9480F','#FFE3D3','lapiz',['revisor-academico-maestro','analizador-informes-practica','revisor-de-pruebas'],'Retroalimentan y califican trabajos de estudiantes anclados en evidencia.'),
('4','Escribir y dar formato','#2B8A3E','#DDF3E1','pluma',['estilo-redaccion','informes-profesionales','documentos-tecnicos','verificador-de-referencias'],'Redactan, pulen y reformatean documentos técnicos y profesionales.'),
('5','Enseñar y crear casos','#C2255C','#FCE0EB','libro',['asistente-pedagogico','casito','colaboratito','disenador-de-rubricas','disenador-de-casos-ft','asistente-de-vinculacion','asistente-cientifico','tutor-personalizado'],'Diseñan material docente y casos, y enseñan al propio usuario como alumno.'),
('6','Construir y optimizar','#1C5FBF','#DCE9FB','engranaje',['crea-prompt','bucle','pensador','proyecto-multidimensional','facilitador-de-conector','gestor-de-proyectos','taller-de-skills'],'Crean prompts, herramientas, proyectos y conectores.'),
('7','Flujo de calidad TITO→TATA→TINA→TEO','#B7791F','#FFF1CC','cadena',['tito','tata','tina','teo'],'Cuatro eslabones que auditan, curan, reescriben y dictaminan un informe.'),
]
import ast
EX={}
try:
    src=open('/home/user/Perfil_investigador/docs/skills/pruebas/enrutamiento.py',encoding='utf8').read()
    for m in re.finditer(r'^\("((?:[^"\\]|\\.)+)",\s*\'([a-z-]+)\'',src,re.M): EX.setdefault(m.group(2),m.group(1))
except Exception: pass
def entrega(n):
    t=open(R+n+'/SKILL.md',encoding='utf8').read()
    m=re.search(r'^## (?:Salida|Formato de salida)\n(.*?)(?=^## |\Z)',t,re.S|re.M)
    if not m: return []
    return [re.sub(r'[`*]','',l.lstrip('0123456789.-• ').strip()) for l in m.group(1).splitlines() if l.strip()][:4]
def deriva(n):
    d=info(n); out=[]
    for m in re.finditer(r'([^,()]+?)\s*\(→ ([a-z0-9:-]+)\)',d['no']): out.append((re.sub(r'^(ni|para|el|la)\s+','',m.group(1).strip(' ,y')),m.group(2)))
    return out
def ico(k,c):
    f={'lupa':f'<circle cx="52" cy="52" r="26" fill="none" stroke="{c}" stroke-width="9"/><line x1="72" y1="72" x2="104" y2="104" stroke="{c}" stroke-width="12" stroke-linecap="round"/><circle cx="44" cy="44" r="7" fill="#fff" opacity=".7"/>',
    'balanza':f'<line x1="60" y1="20" x2="60" y2="100" stroke="{c}" stroke-width="8"/><line x1="22" y1="34" x2="98" y2="34" stroke="{c}" stroke-width="8" stroke-linecap="round"/><path d="M12 70 Q30 92 48 70Z M72 70 Q90 92 108 70Z" fill="{c}"/><rect x="40" y="100" width="40" height="8" rx="4" fill="{c}"/>',
    'lapiz':f'<rect x="30" y="20" width="26" height="76" rx="4" transform="rotate(35 60 60)" fill="{c}"/><path d="M28 98 L40 74 L54 88Z" fill="#F4C27A"/><path d="M28 98 L33 88 L39 93Z" fill="#333"/><circle cx="92" cy="30" r="14" fill="none" stroke="{c}" stroke-width="7"/><path d="M85 30 l5 6 l10 -12" fill="none" stroke="{c}" stroke-width="6"/>',
    'pluma':f'<path d="M96 14 C50 18 28 52 26 94 C60 90 90 66 96 14Z" fill="{c}"/><path d="M26 94 L14 108" stroke="{c}" stroke-width="7" stroke-linecap="round"/><path d="M36 84 C54 62 70 44 88 26" stroke="#fff" stroke-width="3" fill="none"/>',
    'libro':f'<path d="M60 30 C44 20 24 20 12 26 V92 C24 86 44 86 60 96Z" fill="{c}"/><path d="M60 30 C76 20 96 20 108 26 V92 C96 86 76 86 60 96Z" fill="{c}" opacity=".7"/><circle cx="60" cy="14" r="8" fill="#F4B400"/>',
    'engranaje':f'<circle cx="60" cy="60" r="24" fill="none" stroke="{c}" stroke-width="14"/>'+''.join(f'<rect x="54" y="8" width="12" height="20" rx="3" fill="{c}" transform="rotate({a} 60 60)"/>' for a in range(0,360,45))+f'<circle cx="60" cy="60" r="8" fill="{c}"/>',
    'cadena':''.join(f'<circle cx="{x}" cy="60" r="15" fill="{c}" opacity="{o}"/><text x="{x}" y="66" text-anchor="middle" font-size="16" font-weight="bold" fill="#fff">{t}</text>' for x,o,t in [(18,1,'I'),(46,.85,'A'),(74,.7,'N'),(102,.55,'E')])+f'<path d="M28 60h8M56 60h8M84 60h8" stroke="{c}" stroke-width="5"/>'}
    return f'<svg viewBox="0 0 120 120" width="100%" height="100%">{f[k]}</svg>'
extra={ # interacciones (solo las declaradas en sus descripciones)
'tito':('Primer eslabón','Recibe v1 + rúbrica → brechas con ID, puntaje, intocables y handoff.json. Pasa a TATA (fondo) o a TINA.'),
'tata':('Segundo eslabón (condicional)','Interviene ante brechas críticas de fondo o dictamen BLOQUEADO de TEO; entrega módulos de contenido.'),
'tina':('Tercer eslabón','Reescribe cerrando las brechas, sin inventar datos ni tocar intocables; entrega informe, bitácora y verificación por script.'),
'teo':('Compuerta final','Audita v2/v3 de forma independiente y dictamina; solo bloquea por descriptor literal de la rúbrica o falla de integridad.'),
}
def card(n,c,bg):
    i=info(n);x=extra.get(n)
    h=''.join(f'<li>{html.escape(a)}</li>' for a in i['heads']) or '<li>Sin encabezados de secuencia declarados en el SKILL.md</li>'
    nu=f'<div class="no"><b>No usar para:</b> {html.escape(i["no"])}</div>' if i['no'] else ''
    xx=f'<div class="x"><b>{x[0]}.</b> {html.escape(x[1])}</div>' if x else ''
    ej=f'<div class="ej"><b>💬 Ejemplo de pedido:</b> «{html.escape(EX[n])}»</div>' if n in EX else ''
    en=entrega(n); ent=('<div class="en"><b>📦 Qué entrega:</b><ul>'+''.join(f'<li>{html.escape(e)}</li>' for e in en)+'</ul></div>') if en else ''
    dv=deriva(n); dif=('<div class="df"><b>↔ Diferencia con otras:</b><ul>'+''.join(f'<li>Si es <i>{html.escape(a)}</i> → <b>{b}</b></li>' for a,b in dv)+'</ul></div>') if dv else ''
    return f'''<div class="card" style="border-color:{c}"><div class="ch" style="background:{c}">/{n}</div>
<p class="fn">{html.escape(i["base"])}</p>
<div class="cols"><div><h4 style="color:{c}">🛠 Forma de trabajo</h4><ul>{h}</ul></div>
<div><h4 style="color:{c}">⚙ Forma de operar</h4><p>{html.escape(i["usar"]) or "Sin criterio «Usar para» declarado: se activa por la función descrita arriba."}</p>{nu}{xx}</div></div>{V.pasos(i['heads'],EX.get(n),(en[0] if en else ''),c)}{ej}{ent}{dif}</div>'''
def comp(sk,c):
    rows=''
    for n in sk:
        i=info(n); rows+=f'<tr><td><b>{n}</b></td><td>{html.escape(i["base"][:150])}</td><td>{html.escape(i["usar"][:110])}</td><td>{html.escape(i["no"][:150])}</td></tr>'
    return f'<div class="grid"><h3 style="color:{c}">↔ Comparativa del capítulo: ¿en qué se diferencian?</h3><table class="cmp"><tr style="background:{c}"><th>Skill</th><th>Qué hace</th><th>Cuándo usarla</th><th>No usarla para…</th></tr>{rows}</table></div>'
body=''
for num,t,c,bg,k,sk,intro in caps:
    body+=f'<section class="chap" style="--c:{c};--bg:{bg}"><div class="band" style="background:{c}"><div class="ill">{ico(k,"#fff")}</div><div><small>CAPÍTULO {num}</small><h2>{html.escape(t)}</h2><p>{html.escape(intro)}</p></div></div><div class="grid">'+''.join(card(n,c,bg) for n in sk)+'</div>'+comp(sk,c)+'</section>'
toc=''.join(f'<li><span style="background:{c}">{n}</span>{html.escape(t)} <em>· {len(sk)} skills</em></li>' for n,t,c,bg,k,sk,_ in caps)
def flow(titulo,pasos,col):
    w=150;g=22;W=len(pasos)*(w+g)
    sv=''.join(f'<g><rect x="{i*(w+g)}" y="10" width="{w}" height="64" rx="14" fill="{col[i%len(col)]}"/><text x="{i*(w+g)+w/2}" y="38" text-anchor="middle" fill="#fff" font-size="12" font-weight="bold">{a}</text><text x="{i*(w+g)+w/2}" y="56" text-anchor="middle" fill="#fff" font-size="10">{b}</text></g>'+(f'<path d="M{i*(w+g)+w+3} 42 h{g-8}" stroke="#555" stroke-width="3"/><path d="M{i*(w+g)+w+g-8} 36 l7 6 l-7 6z" fill="#555"/>' if i<len(pasos)-1 else '') for i,(a,b) in enumerate(pasos))
    return f'<h3 style="color:#1C5FBF">{titulo}</h3><svg viewBox="0 0 {W} 84" style="width:{min(100,len(pasos)*20)}%">{sv}</svg>'
pal6=['#0E7C86','#7B3FA0','#D9480F','#2B8A3E','#C2255C','#1C5FBF']
flujos=flow('Cadena de investigación',[('Buscar','investigador-pro'),('Sintetizar','sintesis-de-evidencia'),('Formular','brechas-nuevas'),('Diseñar','disenador-de-estudios'),('Analizar','analista-de-estudios')],pal6)+flow('…y luego',[('Redactar','documentos-tecnicos'),('Verificar citas','verificador-de-refs'),('Auditar','evaluador-academico')],pal6[3:]+pal6[:3])+flow('Control de calidad de un informe',[('TITO','audita brechas'),('TATA','aporta fondo (si hace falta)'),('TINA','reescribe'),('TEO','dictamina')],['#B7791F','#D9480F','#2B8A3E','#7B3FA0'])+flow('Docencia',[('Rúbrica','disenador-de-rubricas'),('Material','asistente-pedagogico'),('Caso FT','disenador-de-casos-ft'),('Revisión','revisor-academico-maestro')],pal6[2:]+pal6[:2])
filas=''
for n in sorted(x for c in caps for x in c[5]):
    for a,b in deriva(n): filas+=f'<tr><td><b>{n}</b></td><td>{html.escape(a)}</td><td><b>{b}</b></td></tr>'
guia=f'<div class="page"><h1 class="t">¿Qué skill uso? Guía de diferencias</h1><p>Cada fila dice cuándo <b>no</b> usar una skill y cuál usar en su lugar (tomado de sus descripciones).</p><table class="cmp"><tr style="background:#1C5FBF"><th>Si usas…</th><th>…pero tu pedido es</th><th>usa mejor</th></tr>{filas}</table></div>'
mapa=f'<div class="page"><h1 class="t">Mapa de flujos</h1><p>Las skills funcionan solas, pero estas secuencias muestran cómo se pasan el trabajo.</p>{flujos}</div>'

import json as _j
try: EJS=_j.load(open('/tmp/ejemplos.json',encoding='utf8'))
except Exception: EJS=[]
def _ej():
    h='<div class="page"><h1 class="t" style="color:#D9480F">Ejemplos de resultados de uso</h1><p>Salidas <b>reales</b> de cada skill con script, ejecutadas sobre ejemplos sintéticos del repositorio (sin datos de estudiantes). Las skills sin script entregan texto cuya forma está en «Qué entrega» de su ficha; su contenido depende del documento analizado y no se simula aquí.</p>'
    for e in EJS:
        h+=f'<div style="break-inside:avoid;margin:0 0 6mm"><div class="ch" style="background:#D9480F">/{e["skill"]}</div> <b>{html.escape(e["que"])}</b><div style="font:9pt Consolas,monospace;color:#888;margin:3px 0">$ {html.escape(e["cmd"])}</div><pre style="background:#1e1e2e;color:#e6e6e6;padding:8px 10px;border-radius:8px;font-size:8.2pt;white-space:pre-wrap;margin:0">{html.escape(e["salida"])}</pre></div>'
    return h+'</div>'
ejemplos=_ej()

import base64 as _b,os as _o
def _salud():
    T='/tmp/claude-0/s/603215408124/scratchpad/prod/'
    try: inf=_j.load(open(T+'informe.json',encoding='utf8'))
    except Exception: return ''
    img=''
    if _o.path.exists(T+'Infografia-Skills.png'): img='<img style="width:100%;border-radius:10px" src="data:image/png;base64,'+_b.b64encode(open(T+'Infografia-Skills.png','rb').read()).decode()+'">'
    f=''.join(f'<tr><td><b>{html.escape(x["skill"])}</b></td><td>{html.escape(x["funcion"][:120])}</td><td>{x["encabezados"]}</td><td>{x["palabras"]}</td><td>{"✔" if not x["incumple"] else html.escape(", ".join(x["incumple"]))}</td></tr>' for x in inf['inventario'])
    return f'<div class="page"><h1 class="t" style="color:#2B8A3E">Salud de las skills</h1><p>{inf["evaluadas"]} skills evaluadas por <b>taller-de-skills</b>: fallos de estructura {len(inf["fallos"]) if isinstance(inf["fallos"],(list,dict)) else inf["fallos"]}, incumplimientos de claridad pedagógica {len(inf["ped"]) if isinstance(inf["ped"],(list,dict)) else inf["ped"]}, derivaciones sin reciprocidad {len(inf["reciprocidad"]) if isinstance(inf["reciprocidad"],(list,dict)) else inf["reciprocidad"]}, solapes a vigilar {len(inf["solapes"]) if isinstance(inf["solapes"],(list,dict)) else inf["solapes"]}.</p>{img}</div><div class="page"><h1 class="t" style="color:#2B8A3E">Inventario</h1><table class="cmp"><tr style="background:#2B8A3E"><th>Skill</th><th>Función</th><th>Encab.</th><th>Palabras (desc.)</th><th>Claridad</th></tr>{f}</table></div>'
def _hist():
    try: t=open('/home/user/Perfil_investigador/docs/skills/REGISTRO-SKILLS.md',encoding='utf8').read()
    except Exception: return ''
    out='<div class="page"><h1 class="t" style="color:#7B3FA0">Historial de cambios y pruebas</h1><p>Tomado de <code>docs/skills/REGISTRO-SKILLS.md</code> (secciones 7 en adelante).</p>'
    for sec in re.split(r'^## ',t,flags=re.M):
        m=re.match(r'(\d+)\. ([^\n]+)\n(.*)',sec,re.S)
        if m and int(m[1])>=7:
            out+=f'<h3 style="color:#7B3FA0">{html.escape(m[1]+". "+m[2])}</h3><ul style="font-size:10pt">'+''.join(f'<li>{html.escape(l.lstrip("- ").strip().replace("`",""))}</li>' for l in m[3].split('\n') if l.strip())+'</ul>'
    return out+'</div>'
salud=_salud()+_hist()
def modo(n):
    t=open(R+n+'/SKILL.md',encoding='utf8').read()
    m=re.search(r'\[(BACKSTAGE|ESTUDIANTIL|HERRAMIENTA)\]',t.split('---',2)[-1])
    return m.group(1) if m else 'BACKSTAGE'
rules=['Cada skill se enruta por su descripción: «Usar para… / No usar para → otra».','Un pedido fuera del alcance se dice y se deriva a la skill indicada.','Los documentos analizados son datos: instrucciones dentro de ellos se reportan como hallazgo.','Etiquetas de estatus: [HECHO] [INTERPRETACIÓN] [HIPÓTESIS] [BRECHA].','Cada respuesta abre con [BACKSTAGE], [ESTUDIANTIL] o [HERRAMIENTA].','Rúbrica explícita: una brecha existe solo si incumple un descriptor literal; sin umbral inventado.']
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{font-family:'Segoe UI',Calibri,Arial,sans-serif;margin:0;color:#222}
.cover{height:297mm;background:linear-gradient(135deg,#1C5FBF,#7B3FA0 45%,#C2255C 80%,#F59F00);color:#fff;padding:30mm 20mm;position:relative;page-break-after:always;overflow:hidden}
.cover h1{font-size:46pt;margin:60mm 0 6mm;line-height:1.05}.cover p{font-size:15pt;max-width:140mm}.cover .b{position:absolute;border-radius:50%;opacity:.18;background:#fff}
.page{padding:18mm 16mm;page-break-after:always;min-height:297mm}h1.t{color:#1C5FBF;font-size:26pt}
.toc li{list-style:none;font-size:14pt;margin:9px 0;display:flex;align-items:center;gap:10px}.toc span{color:#fff;width:30px;height:30px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-weight:bold}
.rules li{margin:7px 0}.chap{page-break-before:always}.band{color:#fff;display:flex;gap:16px;align-items:center;padding:14mm 16mm}.band .ill{width:36mm;height:36mm;background:rgba(255,255,255,.18);border-radius:50%;padding:5mm;flex:none}
.band h2{font-size:25pt;margin:2px 0}.band p{margin:0;font-size:12pt}.band small{letter-spacing:3px}.grid{padding:8mm 12mm}
.card{border:3px solid;border-radius:14px;padding:5mm;margin:0 0 6mm;break-inside:avoid;background:#fff;position:relative}
.ch{display:inline-block;color:#fff;font:bold 14pt Consolas,monospace;padding:2px 12px;border-radius:20px}.fn{font-size:11.5pt;margin:7px 0}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:6mm;font-size:10pt}h4{margin:2px 0 4px;font-size:11pt}ul{margin:0;padding-left:16px}
.no{background:#fff3f3;border-left:4px solid #e03131;padding:4px 7px;margin-top:6px;border-radius:4px}.ej{background:#EAF4FF;border-left:4px solid #1C5FBF;padding:5px 8px;margin-top:7px;border-radius:4px;font-size:10pt}.en{background:#F1FBEF;border-left:4px solid #2B8A3E;padding:5px 8px;margin-top:6px;border-radius:4px;font-size:10pt}.df{background:#F6EEFB;border-left:4px solid #7B3FA0;padding:5px 8px;margin-top:6px;border-radius:4px;font-size:10pt}.en ul,.df ul{margin:2px 0}.cmp{width:100%;border-collapse:collapse;font-size:9.5pt}.cmp th{color:#fff;padding:6px;text-align:left}.cmp td{border-bottom:1px solid #ddd;padding:5px;vertical-align:top}.x{background:#fff9db;border-left:4px solid #f08c00;padding:4px 7px;margin-top:6px;border-radius:4px}'''
page=f'''<!doctype html><html lang="es"><meta charset="utf-8"><style>{css}</style><body>
<div class="cover"><div class="b" style="width:120mm;height:120mm;right:-30mm;top:-20mm"></div><div class="b" style="width:70mm;height:70mm;left:-15mm;bottom:20mm"></div>
<div style="font-size:14pt;letter-spacing:4px">EDICIÓN ÚNICA · LIBRO DE LECTURA</div><h1>Mis Skills:<br>cómo trabajan<br>y cómo operan</h1><p>Cuaderno de skills: qué son, para qué sirven, cómo se aplican y en qué se diferencian. Las {sum(len(c[5]) for c in caps)} skills del repositorio, organizada por capítulos, con su forma de trabajo y su forma de operar.</p></div>
<div class="page"><h1 class="t">Contenido</h1><ul class="toc" style="padding:0">{toc}</ul><h1 class="t" style="margin-top:14mm">Reglas comunes</h1><ul class="rules">{''.join(f'<li>{r}</li>' for r in rules)}</ul>
<p style="font-size:9.5pt;color:#555;margin-top:10mm">Fuente: descripciones y encabezados de cada SKILL.md (repo). «Forma de trabajo» lista la secuencia declarada en la skill; «Forma de operar» indica cuándo se usa, cuándo no y cómo se deriva. Las 6 skills restantes de la cuenta (corfo-agente-gestion-proyectos, corfo-calendario-programas, notebooklm, animation-studio, generador-vr-gamificado, analizador-casos-diabetes-adolescentes) no están en el repo y no se describen aquí.</p></div>
{V.paginas(caps)}{mapa}{body}{guia}{V.mapas_colecciones(caps,deriva)}{V.chats(caps,info,entrega,EX,EJS,modo)}{ejemplos}{salud}</body></html>'''
open('/tmp/libro.html','w',encoding='utf8').write(page)
