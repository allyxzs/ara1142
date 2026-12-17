"""Trilingual page for ARA 1142 (EN default, PT, ES). Dark amber audiogram UI."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1142 — Hearing Diary</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 500px at 8% -10%,#7c2d12,transparent),radial-gradient(800px 520px at 112% 112%,#451a03,transparent),#120702;color:#fff7ed}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,237,213,.08);border:1px solid rgba(251,146,60,.35);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#fed7aa;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#ea580c,#f59e0b);color:#1c0a00}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px}.sub{color:#fdba74;max-width:760px;line-height:1.55}
.grid{display:grid;grid-template-columns:1.35fr 1fr;gap:18px;margin-top:22px}@media(max-width:880px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,237,213,.06);border:1px solid rgba(251,146,60,.28);border-radius:26px;padding:22px;backdrop-filter:blur(14px);min-width:0}
.warn{border:2px solid #f59e0b;background:rgba(245,158,11,.10)}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(128px,1fr));gap:14px}
.kpi{background:rgba(255,237,213,.06);border:1px solid rgba(251,146,60,.22);border-radius:20px;padding:16px;min-width:0}
.kpi b{font-size:30px;display:block;overflow-wrap:anywhere}.kpi span{color:#fdba74;font-size:12px;text-transform:uppercase;letter-spacing:.07em}
.row{display:flex;flex-wrap:wrap;gap:8px;justify-content:space-between;padding:11px 14px;border-radius:15px;background:rgba(255,237,213,.06);margin-top:9px}
.flag{border:1px solid #f59e0b;border-radius:15px;padding:11px 14px;margin-top:9px;background:rgba(245,158,11,.12);line-height:1.5}
textarea{width:100%;min-height:130px;border-radius:16px;border:1px solid rgba(251,146,60,.4);background:#170a03;color:#fff7ed;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:linear-gradient(90deg,#ea580c,#f59e0b);color:#1c0a00;cursor:pointer;margin-top:12px}
.note{color:#fcd9b8;font-size:14px;line-height:1.6;margin-top:14px}
svg text{font-family:monospace}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1142 · X / O</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<section class="card warn"><strong data-i18n="limits"></strong></section>
<div class="grid">
<section class="card"><h2 data-i18n="audiogram"></h2>
<svg viewBox="0 0 760 430" style="width:100%;height:auto" role="img"><g id="grid"></g><g id="markers"></g></svg>
<p class="note" data-i18n="audiogramhint"></p></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="entries"></span><b id="k-count">–</b></div>
<div class="kpi"><span data-i18n="period"></span><b id="k-period">–</b></div>
<div class="kpi"><span data-i18n="avgtinnitus"></span><b id="k-tin">–</b></div>
<div class="kpi"><span data-i18n="avgclarity"></span><b id="k-cla">–</b></div>
<div class="kpi"><span data-i18n="loud"></span><b id="k-loud">–</b></div>
<div class="kpi"><span data-i18n="trend"></span><b id="k-trend">–</b></div></div>
<p class="note" id="worst"></p>
<h2 data-i18n="flags"></h2><div id="flags"></div>
<h2 data-i18n="recommendations"></h2><div id="recs"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="diaryentries"></h2><div id="list"></div></section>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
</div>
<script>
const I18N={
en:{title:"Hearing Diary",subtitle:"A dark amber diary of how your hearing evolves — tinnitus, clarity and loud-noise minutes, day by day, private and offline on your machine.",audiogram:"Stylized audiogram grid",audiogramhint:"Frequency (Hz) by intensity (dB) grid with X = left ear and O = right ear markers from your diary entries. Stylized visualization only — this is not audiometry.",indicators:"Diary indicators",entries:"Entries",period:"Period (days)",avgtinnitus:"Avg tinnitus /10",avgclarity:"Avg clarity /10",loud:"Loud minutes",trend:"Tinnitus trend",flags:"Reminder flags",recommendations:"Next steps",diaryentries:"Diary entries",try:"Analyze your diary",tryhint:"Paste JSON like the example ({entries:[...]}) with date, ear (left/right/both), tinnitus 0-10, clarity 0-10 and loud_minutes, then analyze locally.",analyze:"Analyze diary",limits:"Honest limits: this is a personal record diary, NOT medical advice or a diagnosis, and it does not replace an ENT doctor, speech therapist, audiologist or audiometry. Sudden hearing loss: seek professional care urgently, the same day. Persistent tinnitus: see a professional. Flags are reminders to talk to a professional, not a diagnosis.",left:"left",right:"right",both:"both",ok:"Diary updated.",err:"Invalid JSON or entries.",noflags:"No reminder flags in this diary.",flag_persistent_tinnitus:"Persistent tinnitus pattern in your records (reminder, not a diagnosis).",flag_sudden_clarity_drop:"A sharp clarity drop between consecutive entries (reminder, not a diagnosis).",flag_frequent_loud:"Frequent long loud-noise exposure in your records (reminder, not a diagnosis).",rec_see_professional_tinnitus:"Book a professional (ENT/audiologist) to discuss the persistent tinnitus.",rec_urgent_care_same_day:"Seek professional care urgently, the same day, for a sudden hearing change.",rec_reduce_loud_exposure:"Reduce loud-noise time and use hearing protection; mention it to a professional.",rec_keep_logging:"Keep logging; bring this diary to your next professional visit.",worst:"Worst tinnitus day",tinnitus:"tinnitus",clarity:"clarity",loudmin:"loud min"},
pt:{title:"Diário de Audição",subtitle:"Diário âmbar escuro da evolução da sua audição — zumbido, clareza e minutos em ruído alto, dia a dia, privado e offline na sua máquina.",audiogram:"Grade de audiograma estilizada",audiogramhint:"Grade de frequência (Hz) por intensidade (dB) com marcadores X = ouvido esquerdo e O = ouvido direito das suas entradas. Visualização estilizada apenas — isto não é audiometria.",indicators:"Indicadores do diário",entries:"Entradas",period:"Período (dias)",avgtinnitus:"Zumbido médio /10",avgclarity:"Clareza média /10",loud:"Minutos em ruído",trend:"Tendência do zumbido",flags:"Bandeiras-lembrete",recommendations:"Próximos passos",diaryentries:"Entradas do diário",try:"Analise seu diário",tryhint:"Cole JSON como o exemplo ({entries:[...]}) com date, ear (left/right/both), tinnitus 0-10, clarity 0-10 e loud_minutes, e analise localmente.",analyze:"Analisar diário",limits:"Limites honestos: é um diário de registro pessoal, NÃO é aconselhamento médico nem diagnóstico, e não substitui otorrino, fonoaudiólogo, audiologista nem audiometria. Perda auditiva súbita: procure atendimento profissional com urgência, no mesmo dia. Zumbido persistente: procure um profissional. As bandeiras são lembretes para conversar com um profissional, não diagnóstico.",left:"esquerdo",right:"direito",both:"ambos",ok:"Diário atualizado.",err:"JSON ou entradas inválidos.",noflags:"Nenhuma bandeira-lembrete neste diário.",flag_persistent_tinnitus:"Padrão de zumbido persistente nos seus registros (lembrete, não diagnóstico).",flag_sudden_clarity_drop:"Queda brusca de clareza entre entradas consecutivas (lembrete, não diagnóstico).",flag_frequent_loud:"Exposição longa e frequente a ruído alto nos registros (lembrete, não diagnóstico).",rec_see_professional_tinnitus:"Marque um profissional (otorrino/audiologista) para falar do zumbido persistente.",rec_urgent_care_same_day:"Procure atendimento profissional com urgência, no mesmo dia, diante de mudança súbita da audição.",rec_reduce_loud_exposure:"Reduza o tempo em ruído alto e use proteção auditiva; mencione a um profissional.",rec_keep_logging:"Continue registrando; leve este diário à próxima consulta.",worst:"Pior dia de zumbido",tinnitus:"zumbido",clarity:"clareza",loudmin:"min ruído"},
es:{title:"Diario de Audición",subtitle:"Diario ámbar oscuro de la evolución de tu audición — tinnitus, claridad y minutos de ruido fuerte, día a día, privado y sin conexión en tu máquina.",audiogram:"Cuadrícula de audiograma estilizada",audiogramhint:"Cuadrícula de frecuencia (Hz) por intensidad (dB) con marcadores X = oído izquierdo y O = oído derecho de tus entradas. Solo visualización estilizada — esto no es audiometría.",indicators:"Indicadores del diario",entries:"Entradas",period:"Período (días)",avgtinnitus:"Tinnitus medio /10",avgclarity:"Claridad media /10",loud:"Minutos de ruido",trend:"Tendencia del tinnitus",flags:"Alertas recordatorio",recommendations:"Próximos pasos",diaryentries:"Entradas del diario",try:"Analiza tu diario",tryhint:"Pega JSON como el ejemplo ({entries:[...]}) con date, ear (left/right/both), tinnitus 0-10, clarity 0-10 y loud_minutes, y analiza localmente.",analyze:"Analizar diario",limits:"Límites honestos: es un diario de registro personal, NO es consejo médico ni diagnóstico, y no sustituye al otorrino, logopeda, audiólogo ni a la audiometría. Pérdida auditiva súbita: busca atención profesional con urgencia, el mismo día. Tinnitus persistente: acude a un profesional. Las alertas son recordatorios para hablar con un profesional, no un diagnóstico.",left:"izquierdo",right:"derecho",both:"ambos",ok:"Diario actualizado.",err:"JSON o entradas no válidos.",noflags:"Sin alertas recordatorio en este diario.",flag_persistent_tinnitus:"Patrón de tinnitus persistente en tus registros (recordatorio, no diagnóstico).",flag_sudden_clarity_drop:"Caída brusca de claridad entre entradas consecutivas (recordatorio, no diagnóstico).",flag_frequent_loud:"Exposición larga y frecuente a ruido fuerte en los registros (recordatorio, no diagnóstico).",rec_see_professional_tinnitus:"Reserva un profesional (otorrino/audiólogo) para hablar del tinnitus persistente.",rec_urgent_care_same_day:"Busca atención profesional con urgencia, el mismo día, ante un cambio súbito de audición.",rec_reduce_loud_exposure:"Reduce el tiempo de ruido fuerte y usa protección auditiva; menciónalo a un profesional.",rec_keep_logging:"Sigue registrando; lleva este diario a tu próxima visita profesional.",worst:"Peor día de tinnitus",tinnitus:"tinnitus",clarity:"claridad",loudmin:"min ruido"}};
let lang=localStorage.getItem("ara1142-lang")||"en"; if(!I18N[lang])lang="en";
let data=null;
const FREQS=[250,500,1000,2000,4000,8000],X0=80,X1=720,Y0=46,Y1=372;
function grid(){let s="";
 FREQS.forEach((f,i)=>{const x=X0+i*(X1-X0)/5;s+='<line x1="'+x+'" y1="'+Y0+'" x2="'+x+'" y2="'+Y1+'" stroke="#7c2d12"/><text x="'+(x-16)+'" y="'+(Y0-10)+'" font-size="13" fill="#fdba74">'+(f>=1000?(f/1000)+"k":f)+' Hz</text>';});
 for(let db=-10;db<=90;db+=10){const y=Y0+(db+10)/100*(Y1-Y0);s+='<line x1="'+X0+'" y1="'+y+'" x2="'+X1+'" y2="'+y+'" stroke="#431407"/><text x="'+(X0-40)+'" y="'+(y+4)+'" font-size="12" fill="#fdba74">'+db+'</text>';}
 s+='<text x="'+(X0-66)+'" y="'+(Y0-10)+'" font-size="12" fill="#fdba74">dB</text>';
 document.getElementById("grid").innerHTML=s;}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-period").textContent=d.period_days;
 document.getElementById("k-tin").textContent=d.avg_tinnitus;
 document.getElementById("k-cla").textContent=d.avg_clarity;
 document.getElementById("k-loud").textContent=d.total_loud_minutes;
 document.getElementById("k-trend").textContent=(d.tinnitus_trend>0?"+":"")+d.tinnitus_trend;
 document.getElementById("worst").textContent=t.worst+": "+d.worst_tinnitus_day.date+" · "+t[d.worst_tinnitus_day.ear]+" · "+d.worst_tinnitus_day.tinnitus+"/10";
 const n=d.entries.length;let line="",marks="";
 d.entries.forEach((e,i)=>{const x=X0+(n>1?i/(n-1):0.5)*(X1-X0),y=Y0+(e.tinnitus*9+10)/100*(Y1-Y0);
  line+=(i?" ":"")+x.toFixed(1)+","+y.toFixed(1);
  if(e.ear==="left"||e.ear==="both")marks+='<path d="M'+(x-8)+' '+(y-8)+' L'+(x+8)+' '+(y+8)+' M'+(x+8)+' '+(y-8)+' L'+(x-8)+' '+(y+8)+'" stroke="#fb923c" stroke-width="3.5" stroke-linecap="round"/>';
  if(e.ear==="right"||e.ear==="both")marks+='<circle cx="'+x+'" cy="'+y+'" r="9" fill="none" stroke="#fbbf24" stroke-width="3.5"/>';
  marks+='<text x="'+(x-24)+'" y="'+(Y1+24)+'" font-size="11" fill="#ffedd5">'+e.date.slice(5)+'</text>';});
 document.getElementById("markers").innerHTML='<polyline points="'+line+'" fill="none" stroke="#f59e0b" stroke-width="3" opacity="0.75"/>'+marks;
 document.getElementById("flags").innerHTML=d.flags.length?d.flags.map(f=>'<div class="flag">'+t["flag_"+f]+'</div>').join(""):'<p class="note">'+t.noflags+'</p>';
 document.getElementById("recs").innerHTML=d.recommendations.map(r=>'<div class="flag">'+t["rec_"+r]+'</div>').join("");
 const esc=s=>s.replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
 document.getElementById("list").innerHTML=d.entries.map(e=>'<div class="row"><strong>'+e.date+' · '+t[e.ear]+'</strong><span>'+t.tinnitus+' '+e.tinnitus+'/10 · '+t.clarity+' '+e.clarity+'/10 · '+e.loud_minutes+' '+t.loudmin+(e.note?' · '+esc(e.note):'')+'</span></div>').join("");}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1142-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/diary",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({entries:[{date:"2026-12-17",ear:"right",tinnitus:5,clarity:6,loud_minutes:15,note:"reference day"}]},null,2);
grid();apply();
</script></body></html>
"""
