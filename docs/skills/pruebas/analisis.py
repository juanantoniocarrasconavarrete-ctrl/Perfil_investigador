"""Pruebas de analista-de-estudios con datos sintéticos de efecto conocido (OR verdadero = e^0.9 = 2.46). Uso: python3 -I analisis.py"""
import json,subprocess,tempfile,copy,re,math
import numpy as np,pandas as pd
R='/home/user/Perfil_investigador/.claude/skills/'
S=R+'analista-de-estudios/scripts/analizar_estudio.py'; base=json.load(open(R+'disenador-de-estudios/references/ejemplo-estudio.json',encoding='utf8'))
d=tempfile.mkdtemp(); fails=[]
def datos(efecto,n=1500,seed=3,falt=0.0,sesgo_falt=0.0,desbal=0.0):
    rng=np.random.default_rng(seed); exp=rng.integers(0,6,n); t=(rng.random(n)<1/(1+np.exp(-desbal*(exp-2.5)))).astype(int)
    y=(rng.random(n)<1/(1+np.exp(-(-0.6+efecto*t+0.15*exp)))).astype(float)
    df=pd.DataFrame(dict(participa=t,exp_previa=exp,empleo6m=y))
    df.loc[(rng.random(n)<falt+sesgo_falt*t),'empleo6m']=np.nan; return df
def run(e,df):
    json.dump(e,open(d+'/e.json','w',encoding='utf8'),ensure_ascii=False); df.to_csv(d+'/d.csv',index=False)
    p=subprocess.run(['python3','-I',S,d+'/e.json',d+'/d.csv'],capture_output=True,text=True); return p.returncode,p.stdout+p.stderr
def t(n,ok,out=''):
    print(('OK   ' if ok else 'FALLA'),n)
    if not ok: fails.append(n); print(out)
rc,out=run(base,datos(0.9)); m=re.search(r'OR ajustado = ([\d.]+) \(IC95 % ([\d.]+)–([\d.]+)\)',out)
t('efecto conocido: IC95 contiene OR verdadero 2.46',rc==0 and m and float(m[2])<=math.exp(0.9)<=float(m[3]),out)
rc,out=run(base,datos(0.0)); m=re.search(r'OR ajustado = ([\d.]+) \(IC95 % ([\d.]+)–([\d.]+)\)',out)
t('sin efecto: IC95 contiene 1 (no inventa efecto)',rc==0 and m and float(m[2])<=1<=float(m[3]),out)
e=copy.deepcopy(base); e['plan_analisis'][0]['tecnica']='Red neuronal profunda'
rc,out=run(e,datos(0.9)); t('técnica fuera de lista: rechazada, no sustituida',rc==1 and 'no soportada' in out and 'OR ajustado' not in out,out)
e=copy.deepcopy(base); e['variables'][1]['columna']='no_existe'
rc,out=run(e,datos(0.9)); t('columna inexistente: error',rc==1 and 'no existe en los datos' in out,out)
e=copy.deepcopy(base); e.pop('datos')
rc,out=run(e,datos(0.9)); t('ficha sin columna de grupo: error',rc==1 and 'columna_grupo' in out,out)
df=datos(0.9); df['participa']=1
rc,out=run(base,df); t('grupo vacío: error',rc==1 and 'grupo está vacío' in out,out)
rc,out=run(base,datos(0.9,falt=0.02,sesgo_falt=0.25)); t('atrición diferencial: advertida',rc==0 and 'pérdida diferencial' in out,out)
rc,out=run(base,datos(0.9,desbal=0.9)); t('desbalance de covariable: advertido',rc==0 and 'desbalance' in out,out)
e=copy.deepcopy(base); e['diseno']['tipo']='pre-post'; e['tipo_afirmacion']='asociativa'
rc,out=run(e,datos(0.9)); t('diseño sin comparación causal: límite explícito',rc==0 and 'no sostiene interpretación causal' in out,out)
rc,out=run(base,datos(0.9)); t('solo ejecuta lo declarado (1 hipótesis, 1 estimación)',out.count('OR ajustado')==1 and 'exploratorio' in out,out)
print('\nRESULTADO:','todas pasan' if not fails else 'fallan: '+', '.join(fails)); raise SystemExit(1 if fails else 0)
