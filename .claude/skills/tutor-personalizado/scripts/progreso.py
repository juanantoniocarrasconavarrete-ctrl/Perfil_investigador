#!/usr/bin/env python3
"""Progreso del alumno a partir de respuestas registradas.
Uso: python3 -I progreso.py perfil.json
     python3 -I progreso.py perfil.json --registrar CONCEPTO --correcto si|no --fecha AAAA-MM-DD [--nivel analizar]
Reglas declaradas: un concepto está «dominado» con ≥3 intentos y los 3 últimos correctos; el repaso vence según los
intervalos_dias del perfil (sin ellos, no hay agenda). No inventa dominio: sin respuestas registradas, el concepto es «sin evidencia»."""
import json,sys,argparse,datetime as dt
def D(s):
    try: return dt.date.fromisoformat(s)
    except Exception: return None
def main():
    ap=argparse.ArgumentParser();ap.add_argument('p');ap.add_argument('--registrar');ap.add_argument('--correcto');ap.add_argument('--fecha');ap.add_argument('--nivel');ap.add_argument('--hoy');a=ap.parse_args()
    try: r=json.load(open(a.p,encoding='utf8'))
    except Exception as x: print('[BRECHA] no se puede leer perfil.json:',x,'· usar references/ejemplo-perfil.json'); return 0
    cs={c['id']:c for c in r.get('conceptos') or [] if c.get('id')}
    if a.registrar:
        if a.registrar not in cs: print('CORREGIR concepto inexistente:',a.registrar); return 0
        if a.correcto not in ('si','no') or not D(a.fecha or ''): print('CORREGIR use --correcto si|no y --fecha AAAA-MM-DD'); return 0
        cs[a.registrar].setdefault('intentos',[]).append({'fecha':a.fecha,'correcto':a.correcto=='si','nivel':a.nivel})
        json.dump(r,open(a.p,'w',encoding='utf8'),ensure_ascii=False,indent=1); print('registrado')
    hoy=D(a.hoy) if a.hoy else dt.date.today()
    iv=r.get('intervalos_dias') or []
    if not iv: print('[BRECHA] el perfil no declara intervalos_dias: no hay agenda de repasos')
    est={}
    for k,c in cs.items():
        it=sorted([i for i in c.get('intentos',[]) if D(i.get('fecha',''))],key=lambda i:i['fecha'])
        if not it: est[k]=('sin evidencia',None); continue
        ult=[i['correcto'] for i in it[-3:]]
        dom=len(it)>=3 and all(ult)
        racha=0
        for i in reversed(it):
            if i['correcto']: racha+=1
            else: break
        venc=None
        if iv and dom:
            d=iv[min(racha-1,len(iv)-1)] if racha>=1 else iv[0]; venc=D(it[-1]['fecha'])+dt.timedelta(days=d)
        est[k]=('dominado' if dom else 'en progreso',venc)
    print(f"Tema: {r.get('tema','[BRECHA]')} · hoy {hoy}")
    for k,c in cs.items():
        e,v=est[k]; n=len(c.get('intentos',[])); ac=sum(1 for i in c.get('intentos',[]) if i['correcto'])
        print(f"- {k} {c.get('nombre','')}: {e} ({ac}/{n} correctas)"+(f" · repaso {'VENCIDO' if v<=hoy else 'el '+str(v)} " if v else ''))
    sig=[k for k,c in cs.items() if est[k][0]!='dominado' and all(est.get(p,('',None))[0]=='dominado' for p in c.get('prerrequisitos',[]))]
    print('Siguiente concepto:',sig[0] if sig else ('[BRECHA] ninguno disponible' if cs else '[BRECHA] sin conceptos'))
    return 0
sys.exit(main())
