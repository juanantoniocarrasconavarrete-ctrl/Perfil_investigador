const KEY='caso:'+ID+':v1',$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
function nota(P,Pmax,E){const Pc=Pmax*E;const n=P<Pc?1+3*P/Pc:4+3*(P-Pc)/(Pmax-Pc);return Math.round(n*10+1e-9)/10}
const fmt=n=>n.toFixed(1).replace('.',',');
const exig=()=>{const v=Number($('#ex').value);return (v>=1&&v<=99?v:70)/100};
function calc(){const E=exig(),f={s:0,i:E/2,b:E,c:(E+1)/2,a:1};let P=0,falta=0;
 for(const c in PTS){const r=$('input[name='+c+']:checked');const cell=$('[data-pt='+c+']'),niv=$('[data-niv='+c+']');
  if(!r){falta++;cell.textContent='—';niv.textContent='';continue}
  const p=PTS[c]*f[r.value];P+=p;cell.textContent=+p.toFixed(2)+' / '+PTS[c];niv.className='print';niv.textContent='Nivel: '+r.parentElement.textContent}
 const box=$('#res');box.className='';
 if(falta){box.textContent='Evaluación pendiente: faltan '+falta+' criterio(s).';return}
 const n=nota(P,100,E),ok=n>=4;box.className=ok?'ok':'no';
 box.textContent='Puntaje: '+(+P.toFixed(2))+' / 100 · Logro: '+(+P.toFixed(1))+' % · Nota: '+fmt(n)+' · '+(ok?'APROBADO':'REPROBADO')}
const fields=()=>$$('[data-f]');
function save(){const o={campos:{},eval:{},radios:{}};fields().forEach(e=>o.campos[e.id]=e.value);$$('[data-e]').forEach(e=>o.eval[e.id]=e.value);
 $$('input[type=radio]:checked').forEach(r=>o.radios[r.name]=r.value);
 try{localStorage.setItem(KEY,JSON.stringify(o))}catch(e){$('#msg').textContent='Este navegador no permite autoguardar. Exporta el JSON.'}}
function clearEval(){$$('input[type=radio]').forEach(r=>r.checked=false);$$('[data-e]').forEach(e=>{if(e.id!=='ex')e.value=''})}
function fill(o){fields().forEach(e=>{const v=(o.campos||{})[e.id];e.value=typeof v==='string'?v:''})}
try{const o=JSON.parse(localStorage.getItem(KEY));if(o){fill(o);$$('[data-e]').forEach(e=>{if(o.eval&&e.id in o.eval)e.value=o.eval[e.id]});
 for(const n in o.radios||{}){const r=$('input[name="'+n+'"][value="'+o.radios[n]+'"]');if(r)r.checked=true}}}catch(e){}
document.addEventListener('input',e=>{if(e.target.id==='imp')return;calc();save()});
$('#exp').onclick=()=>{const c={};fields().forEach(e=>c[e.id]=e.value);const a=document.createElement('a');
 a.href=URL.createObjectURL(new Blob([JSON.stringify({caseId:ID,campos:c},null,2)],{type:'application/json'}));a.download=ID+'_'+(slug()||'sin_nombre')+'.json';a.click();URL.revokeObjectURL(a.href)};
$('#imp').onchange=async ev=>{const file=ev.target.files[0];if(!file)return;try{const o=JSON.parse(await file.text());
 if(o.caseId!==ID||typeof o.campos!=='object'||!o.campos)throw 0;
 if(fields().some(e=>e.value)&&!confirm('Se reemplazarán las respuestas y se borrará la evaluación actual. ¿Continuar?'))return;
 clearEval();fill(o);calc();save();$('#msg').textContent='Respuestas importadas.'}catch(e){$('#msg').textContent='Archivo no válido para este caso.'}finally{ev.target.value=''}};
$('#del').onclick=()=>{if(!confirm('¿Borrar respuestas y evaluación de este equipo?'))return;fields().forEach(e=>e.value='');clearEval();calc();save()};
addEventListener('beforeprint',()=>$$('[data-p]').forEach(d=>d.textContent=document.getElementById(d.dataset.p).value));
calc();

const slug=()=>$('#nombres').value.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^A-Za-z0-9]+/g,'_').slice(0,80).replace(/^_+|_+$/g,'');
const alumnos=()=>$('#nombres').value.split(',').map(x=>x.trim()).filter(Boolean).sort((a,b)=>a.localeCompare(b,'es'));
const WIN={'€':128,'…':133,'‘':145,'’':146,'“':147,'”':148,'•':149,'–':150,'—':151};
const ansi=t=>Array.from(t.normalize('NFC').replace(/≥/g,'>=').replace(/≤/g,'<=').replace(/→/g,'->').replace(/−/g,'-').replace(/\t/g,'  '),
 ch=>{const c=ch.codePointAt(0);return WIN[ch]?String.fromCharCode(WIN[ch]):(c>=32&&c<127)||(c>=160&&c<256)?ch:'?'}).join('');
const NEGRO='0.102 0.102 0.102 rg',GRIS='0.4 0.4 0.4 rg',AMARILLO='1 0.722 0 rg';
// Carta 612x792; márgenes de Word en español: 3 cm laterales, 2,5 cm arriba y abajo
const ML=85,ANCHO=442,TOPE=710,BASE=75;
const ctx=document.createElement('canvas').getContext('2d');
const medir=(t,size,bold)=>{ctx.font=(bold?'bold ':'')+size+'px Arial, Helvetica, sans-serif';return ctx.measureText(t).width};
const tx=(t,x,y,size,bold,color,tw)=>(color||NEGRO)+' BT /F'+(bold?2:1)+' '+size+' Tf '+(tw||0).toFixed(3)+' Tw '+x.toFixed(1)+' '+y.toFixed(1)+' Td ('+ansi(t).replace(/[\\()]/g,'\\$&')+') Tj ET';
const centrado=(t,y,size,bold,color)=>tx(t,306-medir(t,size,bold)/2,y,size,bold,color);
const caja=(x,y,w,h)=>AMARILLO+' '+x+' '+y+' '+w+' '+h+' re f';
function partir(par,size,bold){const fits=t=>medir(t,size,bold)<=ANCHO,lines=[];let l='';
 for(let w of par.split(' ')){const t=l?l+' '+w:w;if(fits(t)){l=t;continue}if(l)lines.push(l);
  while(!fits(w)){let i=1;while(i<w.length&&fits(w.slice(0,i+1)))i++;lines.push(w.slice(0,i));w=w.slice(i)}l=w}
 lines.push(l);return lines}
function makePDF(bloques){const pages=[[]],indice=[];let y=TOPE;const nueva=()=>{pages.push([]);y=TOPE};
 for(const [tipo,text] of bloques){
  const cap=tipo==='cap',sub=tipo==='sub',size=cap?12:11,bold=cap||sub;
  if((cap||sub)&&y<BASE+70)nueva();
  if(cap||sub)indice.push([text,pages.length+2,sub]);
  for(const par of String(text).split(/\r?\n/)){const lines=partir(par,size,bold);
   lines.forEach((line,i)=>{if(y<BASE)nueva();const pg=pages[pages.length-1];
    if(cap)pg.push(caja(ML-10,y-3,4,size+2));
    const esp=line.split(' ').length-1,just=!bold&&i<lines.length-1&&esp>0;
    pg.push(tx(line,ML,y,size,bold,sub?GRIS:NEGRO,just?(ANCHO-medir(line,size,bold))/esp:0));y-=size*1.5})}
  y-=(cap||sub)?10:6}
 const tapa=[LOGO?'q 150 0 0 '+(150*LOGO.h/LOGO.w).toFixed(1)+' '+ML+' '+(722-150*LOGO.h/LOGO.w).toFixed(1)+' cm /Logo Do Q':tx('[Logo oficial Duoc UC]',ML,700,11,false,GRIS),
  centrado(TITULO.toUpperCase(),500,14,true),caja(ML+60,486,ANCHO-120,3),centrado('Hoja de respuesta · '+ID,462,12,false,GRIS)];
 const datos=[...alumnos(),'Docente: '+DOCENTE,ASIGNATURA,$('#fecha').value||'Fecha: ______'];
 datos.forEach((d,i)=>tapa.push(centrado(d,90+(datos.length-1-i)*21,14,false)));
 const idx=[caja(ML-10,TOPE-3,4,14),tx('Índice',ML,TOPE,12,true)];
 indice.forEach(([t,n,sub],i)=>{const corto=partir(t,11,false)[0].slice(0,62),yy=TOPE-30-i*20,x=ML+(sub?18:0);
  idx.push(tx(corto,x,yy,11,!sub),tx(String(n),ML+ANCHO-medir(String(n),11,false),yy,11,false))});
 const todas=[tapa,idx,...pages];
 todas.forEach((p,i)=>{if(i)p.push(centrado(String(i+1),40,9,false,GRIS))});
 const img=LOGO?atob(LOGO.b64):'',font=n=>'<< /Type /Font /Subtype /Type1 /BaseFont /'+n+' /Encoding /WinAnsiEncoding >>';
 const obj=['<< /Type /Catalog /Pages 2 0 R >>','',font('Helvetica'),font('Helvetica-Bold'),
  LOGO?'<< /Type /XObject /Subtype /Image /Width '+LOGO.w+' /Height '+LOGO.h+' /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length '+img.length+' >>\nstream\n'+img+'\nendstream':'<< >>'],kids=[];
 todas.forEach(p=>{const body=p.join('\n'),n=obj.length+1;kids.push(n+' 0 R');
  obj.push('<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 3 0 R /F2 4 0 R >> '+(LOGO?'/XObject << /Logo 5 0 R >> ':'')+'>> /Contents '+(n+1)+' 0 R >>',
   '<< /Length '+body.length+' >>\nstream\n'+body+'\nendstream')});
 obj[1]='<< /Type /Pages /Kids ['+kids.join(' ')+'] /Count '+todas.length+' >>';
 let out='%PDF-1.4\n';const off=obj.map((o,i)=>{const at=out.length;out+=(i+1)+' 0 obj\n'+o+'\nendobj\n';return at});
 const x=out.length;out+='xref\n0 '+(obj.length+1)+'\n0000000000 65535 f \n'+off.map(o=>String(o).padStart(10,'0')+' 00000 n \n').join('')+
  'trailer\n<< /Size '+(obj.length+1)+' /Root 1 0 R >>\nstartxref\n'+x+'\n%%EOF';
 return new Blob([Uint8Array.from(out,c=>c.charCodeAt(0))],{type:'application/pdf'})}
$('#pdf').onclick=()=>{if(!slug()){$('#msg').textContent='Escribe el nombre del estudiante antes de descargar el PDF.';$('#nombres').focus();return}
 const txt=s=>$(s).textContent.trim(),val=id=>$('#'+id).value||'(sin respuesta)';
 const B=[['cap','1. Introducción'],['p',INTRO]];
 if($('#seccion').value)B.push(['p','Sección: '+$('#seccion').value]);if($('#rut').value)B.push(['p','RUT: '+$('#rut').value]);
 B.push(['cap','2. Desarrollo']);
 for(const e of fields().filter(e=>/^P\d+$/.test(e.id))){const q=txt('label[for='+e.id+']');B.push(['sub','2.'+e.id.slice(1)+' Pregunta '+e.id.slice(1)],['p',q.replace(/^P\d\.\s*/,'')],['p',val(e.id)])}
 B.push(['cap','3. Conclusión'],['p',val('conclusion')],['cap','4. Referencias'],['p',REF]);
 if($$('input[type=radio]:checked').length){B.push(['cap','Anexo A. Evaluación docente']);
  for(const c in PTS){const r=$('input[name='+c+']:checked');B.push(['p',c+': '+(r?r.parentElement.textContent+' · '+$('[data-pt='+c+']').textContent.replace(/\./g,',')+' pts':'sin evaluar')]);if($('#o'+c).value)B.push(['p',$('#o'+c).value])}
  if($('#oG').value)B.push(['p','Retroalimentación global: '+$('#oG').value]);B.push(['p',txt('#res')+' (exigencia '+Math.round(exig()*100)+' %)'])}
 const a=document.createElement('a');a.href=URL.createObjectURL(makePDF(B));a.download=ID+'_'+slug()+'.pdf';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000);
 $('#msg').textContent='PDF descargado: '+a.download};
const portada=()=>{$('#p-alumnos').textContent=alumnos().join('\n')||'Alumno(s): ______';$('#p-fecha').textContent=$('#fecha').value||'Fecha: ______'};
document.addEventListener('input',portada);addEventListener('beforeprint',portada);$('#imp').addEventListener('change',()=>setTimeout(portada,300));portada();
const titulo=document.title;addEventListener('beforeprint',()=>{if(slug())document.title=ID+'_'+slug()});addEventListener('afterprint',()=>document.title=titulo);
