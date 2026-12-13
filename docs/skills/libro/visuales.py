"""Visuales pedagógicos del cuaderno: anatomía de una skill, ecosistema, árbol de decisión, flujos con artefactos y pasos por skill."""
import html
E=html.escape
def _t(x,y,s,sz=12,w='normal',fill='#222',anchor='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{sz}" font-weight="{w}" fill="{fill}">{E(s)}</text>'
def _box(x,y,w,h,s,fill,txt='#fff',sz=12,sub=None,rx=12):
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'
    lines=s.split('\n'); y0=y+h/2-(len(lines)-1)*7+(4 if not sub else -2)
    for i,l in enumerate(lines): out+=_t(x+w/2,y0+i*14,l,sz,'bold',txt)
    if sub: out+=_t(x+w/2,y+h-9,sub,sz-3,'normal',txt)
    return out
def _arrow(x1,y1,x2,y2,c='#666',dash=False):
    d=' stroke-dasharray="5 4"' if dash else ''
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{c}" stroke-width="2.2" fill="none"{d} marker-end="url(#ar)"/>'
DEFS='<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#666"/></marker></defs>'
def svg(w,h,body): return f'<svg viewBox="0 0 {w} {h}" style="display:block;margin:0 auto;max-width:100%;max-height:200mm">{DEFS}{body}</svg>'
def page(titulo,intro,body,col='#1C5FBF'): return f'<div class="page"><h1 class="t" style="color:{col}">{E(titulo)}</h1><p>{intro}</p>{body}</div>'

def pasos(heads,ped,ent,c):
    """Tira horizontal: pedido → pasos → entrega."""
    hs=[h[:26] for h in heads[:5]]
    if not hs: return ''
    n=len(hs)+2; w=100/n
    cells=[('💬 Pedido',(ped or 'tu solicitud')[:46]+('…' if ped and len(ped)>46 else ''),'#555')]+[(f'{i+1}',h,c) for i,h in enumerate(hs)]+[('📦 Entrega',(ent or 'resultado')[:46],'#2B8A3E')]
    return '<div style="display:flex;gap:3px;margin-top:8px">'+''.join(f'<div style="flex:1;background:{col};color:#fff;font-size:7.6pt;padding:5px 6px 5px 10px;clip-path:polygon(0 0,88% 0,100% 50%,88% 100%,0 100%,8% 50%);min-height:15mm"><b>{E(a)}</b><br>{E(b)}</div>' for a,b,col in cells)+'</div>'

def anatomia():
    partes=[('1 · Descripción','qué hace y cuándo usarla («Usar para…»)','#1C5FBF'),('2 · No usar para','→ la skill que corresponde (derivación)','#e03131'),('3 · Forma de trabajo','la secuencia de pasos, en orden','#0E7C86'),('4 · Salida','qué entrega y cómo se marca lo que falta ([BRECHA])','#2B8A3E'),('5 · Interacciones','con qué skills se conecta y cuándo pasa el trabajo','#7B3FA0')]
    b=_t(300,26,'Cómo está construida cada ficha',20,'bold','#1C5FBF')
    for i,(t,s,c) in enumerate(partes):
        y=50+i*92; b+=_box(30,y,540,72,t,c,sz=18,sub=s)
        if i<4: b+=_arrow(300,y+72,300,y+92)
    y=540; b+=_t(300,y,'Cómo se elige una skill',20,'bold','#1C5FBF')
    b+=_box(30,y+20,150,60,'Tu pedido','#555',sz=16)+_arrow(180,y+50,215,y+50)+_box(215,y+20,190,60,'«Usar para»\n«No usar para»','#F59F00',txt='#222',sz=15)+_arrow(405,y+50,440,y+50)+_box(440,y+20,130,60,'Resultado','#2B8A3E',sz=16)
    b+=_t(300,y+115,'Si el pedido cae en «No usar para», se dice y se deriva.',14,'normal','#444')
    return svg(600,y+135,b)

def ecosistema(caps):
    b=''
    for i,(num,t,c,bg,k,sk,intro) in enumerate(caps):
        col=i%2; row=i//2; x=10+col*300; y=10+row*250
        b+=f'<rect x="{x}" y="{y}" width="285" height="236" rx="18" fill="{bg}" stroke="{c}" stroke-width="3"/>'+_t(x+142,y+28,f'{num}. {t}'.replace('Flujo de calidad TITO→TATA→TINA→TEO','Flujo TITO → TEO')[:30],15,'bold',c)
        for j,n in enumerate(sk):
            cy=y+42+(j%8)*23; cxx=x+8+(j//8)*140
            b+=f'<rect x="{cxx}" y="{cy}" width="{136 if len(sk)>8 else 269}" height="20" rx="10" fill="{c}"/>'+_t(cxx+(68 if len(sk)>8 else 134),cy+14,n.replace('brechas-nuevas-investigativas','brechas-nuevas')[:(21 if len(sk)>8 else 40)],10.5 if len(sk)>8 else 11.5,'bold','#fff')
    return svg(600,10+((len(caps)+1)//2)*250,b)

def arbol(caps):
    metas=[('Investigar un tema',['investigador-pro','sintesis-de-evidencia','asistente-prisma','brechas-nuevas-investigativas'],'#0E7C86'),
     ('Diseñar y analizar\nun estudio',['disenador-de-estudios','analista-de-estudios','verificador-de-referencias'],'#0E7C86'),
     ('Revisar un trabajo\no informe',['tito → tata → tina → teo','revisor-academico-maestro','analizador-informes-practica','revisor-de-pruebas'],'#D9480F'),
     ('Escribir o dar formato',['documentos-tecnicos','informes-profesionales','estilo-redaccion'],'#2B8A3E'),
     ('Enseñar o crear casos',['asistente-pedagogico','disenador-de-rubricas','disenador-de-casos-ft','casito','asistente-de-vinculacion','asistente-cientifico'],'#7B3FA0'),
     ('Gestionar un proyecto',['gestor-de-proyectos','proyecto-multidimensional','vigilancia-tecnologica'],'#C2255C'),
     ('Mejorar mis skills\no prompts',['taller-de-skills','crea-prompt','bucle','pensador'],'#1C5FBF')]
    b='';y=10;ys=[]
    for t,sk,c in metas:
        h=max(60,len(sk)*26+8); ys.append((y,h)); 
        b+=_box(150,y+h/2-26,170,52,t,c,sz=13)
        for j,sn in enumerate(sk):
            yy=y+4+j*26; b+=_arrow(320,y+h/2,352,yy+11,c)+f'<rect x="355" y="{yy}" width="240" height="22" rx="11" fill="#fff" stroke="{c}" stroke-width="2"/>'+_t(475,yy+16,'/'+sn,12,'bold',c)
        y+=h+14
    mid=y/2; b+=_box(10,mid-35,110,70,'¿Qué\nnecesitas\nhacer?','#222',sz=14)
    for (yy,h),(t,sk,c) in zip(ys,metas): b+=_arrow(120,mid,150,yy+h/2,'#888')
    return svg(600,y+6,b)

def _cadena(items,x,w,y0,gap=18,h=64,sz=14):
    b='';y=y0
    for i,(t,sub,c) in enumerate(items):
        b+=_box(x,y,w,h,t,c,sz=sz,sub=sub)
        if i<len(items)-1: b+=_arrow(x+w/2,y+h,x+w/2,y+h+gap)
        y+=h+gap
    return b,y

def flujo_calidad():
    b=_box(30,10,250,40,'Rúbrica oficial','#999',sz=14)+_box(320,10,250,40,'v1 del autor','#999',sz=14)+_arrow(155,50,250,86)+_arrow(445,50,350,86)
    b+=_box(150,90,300,64,'TITO · audita contra descriptores','#B7791F',sz=14,sub='entrega handoff.json: brechas, puntaje, intocables')+_arrow(300,154,300,184)
    b+=_box(150,184,300,56,'TATA · solo si hay brecha de fondo','#D9480F',sz=13,sub='aporta módulos de contenido')+_arrow(300,240,300,270)
    b+=_box(150,270,300,64,'TINA · reescribe','#2B8A3E',sz=14,sub='sin inventar datos ni tocar intocables')+_arrow(300,334,300,364)
    b+=_box(150,364,300,44,'v2 + bitácora','#999',sz=14)+_arrow(300,408,300,438)
    b+=_box(150,438,300,64,'TEO · independiente','#7B3FA0',sz=14,sub='dictamina contra la rúbrica')
    b+=_arrow(230,502,130,552)+_box(20,552,230,60,'APROBADO\n→ entrega final','#2B8A3E',sz=14)
    b+=_arrow(370,502,470,552,'#e03131')+_box(350,552,230,60,'RECHAZADO / BLOQUEADO\n→ ciclo 2','#e03131',sz=13)
    b+=f'<path d="M580 582 H592 V302 H450" stroke="#e03131" stroke-width="2.2" fill="none" stroke-dasharray="5 4" marker-end="url(#ar)"/>'
    b+=_t(300,650,'Solo bloquea un descriptor literal de la rúbrica o una falla de integridad.',13,'bold','#555')
    b+=_t(300,672,'Lo que la rúbrica no exige va a «observaciones fuera de rúbrica», sin puntaje ni bloqueo.',12,'normal','#555')
    return svg(600,690,b)

def flujo_investigacion():
    pasos=[('Pregunta','/investigador-pro','estado del arte','#0E7C86'),('Protocolo y búsqueda','/sintesis-de-evidencia','revision.json','#7B3FA0'),('Reporte PRISMA','/asistente-prisma','prisma.json + flujo','#D9480F'),('Brechas','/brechas-nuevas-investigativas','vacíos priorizados','#2B8A3E'),('Diseño del estudio','/disenador-de-estudios','estudio.json','#C2255C'),('Análisis','/analista-de-estudios','efecto + IC95 %','#1C5FBF'),('Cierre','/verificador-de-referencias','citas coherentes','#555')]
    b='';y=10
    for i,(t,s,a,c) in enumerate(pasos):
        b+=_box(20,y,300,66,t,c,sz=15,sub=s)+f'<path d="M320 {y+33} H350" stroke="#aaa" stroke-width="2"/>'+_box(350,y+10,230,46,a,'#eee',txt='#333',sz=13)
        if i<len(pasos)-1: b+=_arrow(170,y+66,170,y+92)
        y+=92
    b+=_t(300,y+10,'Cada artefacto (JSON) lo valida un script; lo que falta queda como [BRECHA].',12,'normal','#444')
    return svg(600,y+30,b)

def flujo_docencia_proyecto():
    p=[('Realidad laboral con evidencia','/asistente-de-vinculacion','#0E7C86'),('Contenido científico con fuente','/asistente-cientifico','#1C5FBF'),('Caso FT: 3 actos + 3 pistas','/disenador-de-casos-ft','#7B3FA0'),('Rúbrica de 100 puntos','/disenador-de-rubricas','#D9480F'),('Material y actividades','/asistente-pedagogico','#2B8A3E'),('Revisión de trabajos','/revisor-academico-maestro','#C2255C')]
    q=[('Propuesta','/proyecto-multidimensional','#1C5FBF'),('proyecto.json → tablero','finanzas · plan · riesgos · ideas','#C2255C'),('Hallazgos','skill sugerida por cada uno','#D9480F'),('Decisión con el usuario','alcance · costo · plazo','#2B8A3E'),('Informe de avance','/informes-profesionales','#7B3FA0')]
    b=_t(150,18,'Docencia y vinculación',16,'bold','#7B3FA0')+_t(450,18,'Proyecto en curso',16,'bold','#C2255C')
    c1,y1=_cadena([(t,s,c) for t,s,c in p],10,280,30,gap=20,h=70,sz=13)
    c2,y2=_cadena([(t,s,c) for t,s,c in q],310,280,30,gap=20,h=70,sz=13)
    b+=c1+c2+f'<path d="M450 {y2-20} V{y2+10} H330" stroke="#888" stroke-width="2" fill="none" stroke-dasharray="5 4" marker-end="url(#ar)"/>'+_t(450,y2+32,'se repite en cada corte',12,'normal','#444')
    b+=_t(300,max(y1,y2)+30,'El tablero nunca detiene el trabajo: lo inválido se lista y se sigue.',12,'normal','#444')
    return svg(600,max(y1,y2)+50,b)

def paginas(caps):
    return ''.join([
     page('Anatomía de una ficha','Todas las fichas siguen el mismo orden. Aprenderlo una vez te permite leer cualquier skill.',anatomia()),
     page('Ecosistema: las 39 skills en un vistazo','Cada color es un capítulo; dentro de cada recuadro están sus skills.',ecosistema(caps),'#7B3FA0'),
     page('Árbol de decisión: ¿qué skill uso?','Parte por lo que necesitas hacer y sigue la línea hasta la skill.',arbol(caps),'#D9480F'),
     page('Flujo de calidad con artefactos','Qué documento entra y sale de cada eslabón, y qué pasa si TEO rechaza.',flujo_calidad(),'#B7791F'),
     page('Flujo de investigación con artefactos','De la pregunta al informe: cada paso deja un archivo validable.',flujo_investigacion(),'#0E7C86'),
     page('Flujos de docencia, vinculación y proyecto','Cómo se encadenan las skills de enseñanza y de gestión.',flujo_docencia_proyecto(),'#C2255C')])
