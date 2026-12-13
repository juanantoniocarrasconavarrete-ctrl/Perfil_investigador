#!/usr/bin/env python3
"""Tablero de gestión de un proyecto: finanzas, plan, riesgos e ideas, con skills sugeridas.
Uso: python3 -I tablero_proyecto.py proyecto.json [--md tablero.md]   Nunca detiene el trabajo: datos inválidos o faltantes se listan como «datos a corregir» y el tablero se arma con lo válido (código 0).
Sin supuestos: no se infieren montos, fechas ni umbrales; el valor ganado exige método declarado."""
import json,sys,argparse,datetime as dt
def D(s):
    try: return dt.date.fromisoformat(s)
    except Exception: return None
def main():
    ap=argparse.ArgumentParser();ap.add_argument('p');ap.add_argument('--md');a=ap.parse_args()
    try: r=json.load(open(a.p,encoding='utf8'))
    except Exception as x: print('[BRECHA] no se puede leer proyecto.json:',x,'· usar references/ejemplo-proyecto.json como plantilla'); return 0
    err=[];hall=[];brecha=[];L=[]  # hall: (dimensión, texto, skill)
    for k in ('nombre','fecha_corte'):
        if not r.get(k): err.append(f'falta {k}')
    corte=D(r.get('fecha_corte','')) 
    if r.get('fecha_corte') and not corte: err.append('fecha_corte inválida (AAAA-MM-DD)')
    # Finanzas
    pr=r.get('presupuesto') or {}; par=pr.get('partidas') or []
    if not par: brecha.append('sin presupuesto por partidas')
    tot_p=tot_g=0
    for x in par:
        try: pp,gg=x['presupuestado']+0,x['gastado']+0; tot_p+=pp; tot_g+=gg
        except (KeyError,TypeError): err.append(f"partida {x.get('id','?')}: falta presupuestado o gastado"); continue
        if x['gastado']<0 or x['presupuestado']<0: err.append(f"partida {x.get('id')}: montos negativos")
        if x['gastado']>x['presupuestado']: hall.append(('Finanzas',f"Partida «{x.get('nombre')}»: gastado {x['gastado']:,} > presupuestado {x['presupuestado']:,}",'proyecto-multidimensional (evaluar viabilidad con el costo real)'))
    if par and pr.get('total') is not None and tot_p!=pr['total']: err.append(f"presupuesto: suma de partidas {tot_p:,} ≠ total declarado {pr['total']:,}")
    if par and not pr.get('moneda'): brecha.append('presupuesto sin moneda declarada')
    # Plan
    tareas=r.get('tareas') or []; ids={t.get('id') for t in tareas}
    if not tareas: brecha.append('sin tareas ni cronograma')
    dur={};ini={};fin={}
    for t in tareas:
        i,f=D(t.get('inicio','')),D(t.get('fin',''))
        if not i or not f: err.append(f"tarea {t.get('id')}: fechas inválidas"); continue
        if f<i: err.append(f"tarea {t.get('id')}: fin anterior al inicio"); continue
        ini[t['id']],fin[t['id']],dur[t['id']]=i,f,(f-i).days+1
        av=t.get('avance_pct')
        if av is None: brecha.append(f"tarea {t['id']} sin avance declarado")
        elif not 0<=av<=100: err.append(f"tarea {t['id']}: avance fuera de 0–100")
        elif corte and f<corte and av<100: hall.append(('Plan',f"Tarea «{t.get('nombre')}» venció el {f} con avance {av} %",'analisis-critico (causas) y ajuste de plan con el usuario'))
        if not t.get('responsable'): brecha.append(f"tarea {t['id']} sin responsable")
        for d in t.get('depende_de',[]):
            if d not in ids: err.append(f"tarea {t['id']}: dependencia inexistente {d}")
            elif d in fin and t['id'] in ini and ini[t['id']]<=fin[d]: hall.append(('Plan',f"«{t.get('nombre')}» inicia el {ini[t['id']]} antes de terminar su predecesora {d} ({fin[d]})",'ajuste de cronograma con el usuario'))
    # ciclos y ruta crítica (por duración de fechas declaradas)
    graf={t['id']:[d for d in t.get('depende_de',[]) if d in ids] for t in tareas if t.get('id') in dur}
    memo={};visit=set();ciclo=[False]
    def largo(n):
        if n in memo: return memo[n]
        if n in visit: ciclo[0]=True; return 0
        visit.add(n); m=max([largo(p) for p in graf.get(n,[])],default=0)+dur[n]; visit.discard(n); memo[n]=m; return m
    ruta=[]
    if graf:
        for n in graf: largo(n)
        if ciclo[0]: err.append('dependencias con ciclo')
        else:
            fin_n=max(memo,key=memo.get); ruta=[fin_n]
            while graf[ruta[-1]]: ruta.append(max(graf[ruta[-1]],key=lambda p:memo[p]))
            ruta=ruta[::-1]
    # Valor ganado (solo con método declarado)
    evm=None
    if pr.get('metodo_valor_planificado')=='lineal' and corte and all('costo_planificado' in t and t.get('id') in dur for t in tareas) and tareas:
        pv=ev=0
        for t in tareas:
            c=t['costo_planificado']; i,f=ini[t['id']],fin[t['id']]
            frac=0 if corte<i else 1 if corte>=f else ((corte-i).days+1)/dur[t['id']]
            pv+=c*frac; ev+=c*(t.get('avance_pct') or 0)/100
        ac=tot_g; evm=dict(pv=pv,ev=ev,ac=ac,spi=(ev/pv if pv else None),cpi=(ev/ac if ac else None))
    else: brecha.append('valor ganado no calculado: requiere metodo_valor_planificado="lineal", costo_planificado por tarea y fecha de corte')
    # Riesgos
    rs=r.get('riesgos') or []
    if not rs: brecha.append('sin registro de riesgos')
    for x in rs:
        try: x['_e']=x['probabilidad']*x['impacto']
        except (KeyError,TypeError): err.append(f"riesgo {x.get('id')}: falta probabilidad o impacto (1–5)"); x['_e']=0; continue
        if not (1<=x['probabilidad']<=5 and 1<=x['impacto']<=5): err.append(f"riesgo {x.get('id')}: probabilidad e impacto deben estar entre 1 y 5")
        if not x.get('respuesta') or not x.get('responsable'): hall.append(('Riesgos',f"Riesgo {x.get('id')} sin respuesta o responsable",'analisis-critico (definir respuesta)'))
    # Ideas
    ideas=r.get('ideas') or []
    for x in ideas:
        e=x.get('estado')
        if e not in ('nueva','evaluando','aprobada','descartada'): err.append(f"idea {x.get('id')}: estado inválido «{e}»")
        elif e=='aprobada' and not (x.get('tarea_asociada') or x.get('partida_asociada')): hall.append(('Ideas',f"Idea aprobada «{x.get('idea')}» sin tarea ni partida que la refleje",'ajuste de plan y presupuesto con el usuario'))
        elif e in ('nueva','evaluando'): hall.append(('Ideas',f"Idea «{x.get('idea')}» ({e}) sin decidir",'pensador (explorar) o analisis-critico (decidir)'))
    print(f"Proyecto «{r.get('nombre')}» · corte {r.get('fecha_corte')} · datos a corregir {len(err)} · hallazgos {len(hall)} · brechas {len(brecha)}")
    L=[f"# Tablero — {r.get('nombre','[sin nombre]')} (corte {r.get('fecha_corte','[sin fecha]')})",'','## Finanzas']
    if par: L.append(f"- Presupuestado {tot_p:,} · gastado {tot_g:,} ({(100*tot_g/tot_p if tot_p else 0):.1f} % ejecutado) {pr.get('moneda','[BRECHA moneda]')}")
    if evm: L.append(f"- Valor ganado (método lineal declarado): PV {evm['pv']:,.0f} · EV {evm['ev']:,.0f} · AC {evm['ac']:,} · SPI {evm['spi']:.2f} · CPI {evm['cpi']:.2f}" if evm['spi'] is not None and evm['cpi'] is not None else '- Valor ganado: PV o AC en cero, índices no calculables')
    L+=['','## Plan',f"- Tareas: {len(tareas)} · ruta crítica por fechas declaradas: {' → '.join(ruta) if ruta else '[BRECHA] sin dependencias'}",'','## Riesgos (orden por probabilidad × impacto; ayuda de priorización)']
    for x in sorted([z for z in rs if z['_e']],key=lambda z:-z['_e'])[:5]: L.append(f"- {x['id']} · {x['_e']} · {x.get('descripcion')}")
    L+=['','## Ideas',f"- {len(ideas)} en cartera: "+', '.join(f"{k} {sum(1 for x in ideas if x.get('estado')==k)}" for k in ('nueva','evaluando','aprobada','descartada')),'','## Hallazgos y skill sugerida']
    L+=[f"- [{d}] {t} → **{s}**" for d,t,s in hall] or ['- ninguno']
    if err: L+=['','## Datos a corregir (no bloquean; se excluyó lo inválido)']+[f'- {e}' for e in err]
    if brecha: L+=['','## [BRECHA]']+[f'- {b}' for b in brecha]
    txt='\n'.join(L); print(txt)
    if a.md: open(a.md,'w',encoding='utf8').write(txt+'\n')
    return 0
try: sys.exit(main())
except SystemExit: raise
except Exception as e: print('[BRECHA] el tablero no pudo procesar parte de los datos:',repr(e),'· revisar proyecto.json; el trabajo sigue con lo disponible'); sys.exit(0)
