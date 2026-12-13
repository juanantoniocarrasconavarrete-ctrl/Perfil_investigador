#!/usr/bin/env python3
"""Ejecuta el plan de análisis de un estudio sobre un CSV. Uso:
  python3 -I analizar_estudio.py estudio.json datos.csv [--md informe.md]
Requiere en estudio.json: variables[].columna y datos{columna_grupo, valor_tratamiento}. Código 1 si hay errores."""
import json,sys,argparse,math
try:
    import pandas as pd, numpy as np, statsmodels.formula.api as smf, statsmodels.api as sm
    from scipy import stats
except ImportError as e:
    print('ERROR falta dependencia:',e,'(pip install pandas statsmodels scipy)'); sys.exit(1)
SOPORTADAS=[('regresión logística','logit'),('regresion logistica','logit'),('comparación de proporciones','prop'),('comparacion de proporciones','prop'),('comparación de medias','medias'),('comparacion de medias','medias'),('t de student','medias'),('regresión lineal','ols'),('regresion lineal','ols')]
def clasificar(t):
    t=t.lower()
    for k,v in SOPORTADAS:
        if k in t: return v
def main():
    ap=argparse.ArgumentParser();ap.add_argument('estudio');ap.add_argument('datos');ap.add_argument('--md');a=ap.parse_args()
    e=json.load(open(a.estudio,encoding='utf8')); df=pd.read_csv(a.datos); err=[];L=[]
    vcol={v['id']:v.get('columna') for v in e.get('variables',[])}; vnom={v['id']:v['nombre'] for v in e.get('variables',[])}
    dt=e.get('datos') or {}
    if not dt.get('columna_grupo') or 'valor_tratamiento' not in dt: err.append("falta datos.columna_grupo / datos.valor_tratamiento en la ficha")
    for v,c in vcol.items():
        if not c: err.append(f'variable {v} sin columna mapeada')
        elif c not in df.columns: err.append(f'columna «{c}» (variable {v}) no existe en los datos')
    if dt.get('columna_grupo') and dt['columna_grupo'] not in df.columns: err.append(f"columna de grupo «{dt['columna_grupo']}» no existe en los datos")
    if err:
        for x in err: print('ERROR  ',x)
        return 1
    g=dt['columna_grupo']; df['_trat']=(df[g]==dt['valor_tratamiento']).astype(int)
    nt=int(df['_trat'].sum()); nc=int(len(df)-nt)
    L+=[f"# Informe de análisis: {e['titulo']}",f"**Diseño:** {e['diseno']['tipo']} · **Afirmación declarada:** {e['tipo_afirmacion']}","",f"## Muestra",f"- Tratamiento: {nt} · Comparación: {nc} · Total: {len(df)}"]
    if min(nt,nc)==0: print('ERROR  un grupo está vacío'); return 1
    conf=[v for v in e['variables'] if v['rol']=='confusora']
    L+=["","## Balance de covariables (diferencia estandarizada)"]
    for v in conf:
        c=vcol[v['id']]; x=pd.to_numeric(df[c],errors='coerce'); m1,m0=x[df._trat==1].mean(),x[df._trat==0].mean(); sd=math.sqrt((x[df._trat==1].var()+x[df._trat==0].var())/2)
        d=(m1-m0)/sd if sd>0 else float('nan'); L.append(f"- {v['nombre']}: DEE = {d:.2f}"+(" ⚠ desbalance (>0,25)" if abs(d)>0.25 else ""))
    L+=["","## Atrición (datos faltantes en la variable dependiente)"]
    dv=[v for v in e['variables'] if v['rol']=='dependiente']
    for v in dv:
        c=vcol[v['id']]; f1=df.loc[df._trat==1,c].isna().mean(); f0=df.loc[df._trat==0,c].isna().mean()
        L.append(f"- {v['nombre']}: faltantes tratamiento {f1:.1%} · comparación {f0:.1%}"+(" ⚠ pérdida diferencial >10 pp" if abs(f1-f0)>0.10 else ""))
    L+=["","## Estimación por hipótesis (solo técnicas del plan)"]
    plan={p['id']:p for p in e['plan_analisis']}; hay_err=False
    for h in e['hipotesis']:
        p=plan[h['analisis']]; tec=clasificar(p['tecnica'])
        if tec is None:
            L.append(f"- {h['id']}: técnica «{p['tecnica']}» no soportada por el script: no se ejecuta ni se sustituye [BRECHA]"); print('ERROR   técnica no soportada:',p['tecnica']); hay_err=True; continue
        y=vcol[h['variable_dependiente']]; covs=[vcol[c] for c in p.get('confusoras',[])]
        d=df.dropna(subset=[y]+covs).copy(); d['_y']=pd.to_numeric(d[y],errors='coerce')
        L.append(f"### {h['id']}: {h['texto']}"); L.append(f"- Técnica: {p['tecnica']} · n analizado: {len(d)} (excluidos por faltantes: {len(df)-len(d)})")
        if tec=='logit':
            f='_y ~ _trat'+''.join(f' + {c}' for c in covs); r=smf.logit(f,d).fit(disp=0); b=r.params['_trat']; ci=r.conf_int().loc['_trat']
            L.append(f"- OR ajustado = {math.exp(b):.2f} (IC95 % {math.exp(ci[0]):.2f}–{math.exp(ci[1]):.2f}); p = {r.pvalues['_trat']:.3f}")
            r1=d.groupby('_trat')['_y'].mean(); L.append(f"- Proporción: tratamiento {r1[1]:.1%} · comparación {r1[0]:.1%} · diferencia cruda {100*(r1[1]-r1[0]):.1f} pp")
        elif tec=='prop':
            t=pd.crosstab(d['_trat'],d['_y']); chi=stats.chi2_contingency(t); r1=d.groupby('_trat')['_y'].mean(); diff=r1[1]-r1[0]
            se=math.sqrt(r1[1]*(1-r1[1])/(d._trat==1).sum()+r1[0]*(1-r1[0])/(d._trat==0).sum())
            L.append(f"- Diferencia de proporciones = {100*diff:.1f} pp (IC95 % {100*(diff-1.96*se):.1f}–{100*(diff+1.96*se):.1f}); chi² p = {chi[1]:.3f}")
        elif tec=='medias':
            x1,x0=d.loc[d._trat==1,'_y'],d.loc[d._trat==0,'_y']; t=stats.ttest_ind(x1,x0,equal_var=False); dif=x1.mean()-x0.mean(); se=math.sqrt(x1.var()/len(x1)+x0.var()/len(x0))
            L.append(f"- Diferencia de medias = {dif:.2f} (IC95 % {dif-1.96*se:.2f}–{dif+1.96*se:.2f}); Welch p = {t.pvalue:.3f}")
        elif tec=='ols':
            f='_y ~ _trat'+''.join(f' + {c}' for c in covs); r=smf.ols(f,d).fit(); b=r.params['_trat']; ci=r.conf_int().loc['_trat']
            L.append(f"- Coeficiente ajustado = {b:.2f} (IC95 % {ci[0]:.2f}–{ci[1]:.2f}); p = {r.pvalues['_trat']:.3f}")
        L.append("")
    lim={'experimental':'La asignación aleatoria sostiene una interpretación causal si se cumplió el protocolo.','cuasi-experimental':'Resultado ajustado por las confusoras declaradas: indica asociación; no prueba causalidad por posibles confusoras no medidas.'}.get(e['diseno']['tipo'],'El diseño no sostiene interpretación causal; leer como asociación o descripción.')
    L+=["## Límites de interpretación",f"- {lim}","- Solo se ejecutó lo declarado en el plan; cualquier análisis adicional es exploratorio y está fuera de este informe.","- [BRECHA] La significancia no equivale a relevancia práctica: interpretar el tamaño del efecto con el criterio del investigador."]
    txt='\n'.join(L); print(txt)
    if a.md: open(a.md,'w',encoding='utf8').write(txt)
    return 1 if hay_err else 0
sys.exit(main())
