const BV=[62,58,49,12,7,4,2,1],BM=['ago','set','ott','nov','dic','gen','feb','mar'];
const PG=[
[419,HD(1)+`<div class="h" style="top:90px">Il giorno in cui è finita</div><div class="lab" style="left:24px;top:137px">Secondo te</div><div class="lab" style="left:186px;top:137px">In realtà</div>
<div class="cal" style="left:24px"><u>MAR</u><s>14</s></div><div class="cal" style="left:186px"><u>NOV</u><s>2</s></div>
<svg class="a" style="left:24px;top:163px" width="150" height="186"><path id="x1" d="M9 30L143 158" stroke="#e2162f" stroke-width="5.500" stroke-linecap="round" fill="none"/><path id="x2" d="M141 28L9 158" stroke="#e2162f" stroke-width="5.500" stroke-linecap="round" fill="none"/></svg>
<svg class="a" style="left:186px;top:163px" width="150" height="186"><ellipse id="cc" cx="76" cy="111" rx="70" ry="54" stroke="#f5d90a" stroke-width="4.500" fill="none" transform="rotate(-6 76 111)"/></svg>
<div class="p" style="top:369px">Per te è finita a marzo, Giulia, nella sua<br>macchina. È finita a novembre, la sera del<br>primo “ahah” in risposta a un tuo papiro. Si<br>è solo dimenticato di dirtelo.</div>`],
[466,HD(2)+`<div class="h" style="top:90px">Se n’è andato piano.<br>E con educazione.</div><div class="lab" style="left:24px;top:170px">Parole per messaggio di Simone</div>`+BV.map((v,i)=>`<div class="bar" id="b${i}" style="left:${24+i*39.7}px;${i==7?'background:#f5d90a;':''}"></div><div class="bv" style="left:${24+i*39.7}px;top:${364-v*2.145-21}px">${v}</div><div class="bm" style="left:${24+i*39.7}px">${BM[i]}</div>`).join('')+`<div class="chip" id="hh" style="left:270px;top:295px;height:39px;line-height:39px;font-size:19px;border-radius:8px;padding:0 12px">ahah</div>
<div class="p" style="top:404px">Nessuno sbatte la porta una parola alla<br>volta. Lui sì. A febbraio eri fidanzata con il<br>suo pollice.</div>`],
[513,HD(4)+`<div class="h" style="top:90px">Simone, tradotto</div><div class="a" id="b4" style="left:24px;top:137px;width:299px;height:95px;border-radius:13px;background:#e9e4da;font-size:28px;line-height:36px;padding:12px 18px;letter-spacing:-.4px;color:#2a2621;transform-origin:0 0;white-space:nowrap">devo pensare<br>a me stesso</div>
<div class="a y" id="nw" style="left:24px;top:236px;width:300px;height:66px;transform-origin:30% 50%"><div class="h" style="left:8px;top:9px;font-size:50px;line-height:48px;-webkit-text-stroke:1.1px #1d1a17">“Non con te.”</div></div>
<div id="t1"><div class="chip" style="top:314px">ti meriti di meglio</div><div class="yc y" style="left:164px;top:315px">“Io l’ho trovato.”</div></div>
<div id="t2"><div class="chip" style="top:354px">spero tutto bene</div><div class="yc y" style="left:160px;top:355px">“Mi annoio.”</div></div>
<div class="p" style="top:403px">Da quando vi siete lasciati ti ha scritto “mi<br>sei venuta in mente” nove volte. Non sta<br>pensando a sé stesso, Giulia.</div>`],
[560,HD(6)+`<div class="a" style="left:21px;top:91px;width:318px;height:272px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(-1.600deg)"><div class="a" style="left:7px;top:7px;right:7px;bottom:7px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:100% 50%"></div>
<svg class="a" style="left:0;top:0" width="318" height="272"><ellipse id="tc" cx="213" cy="102" rx="58" ry="80" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(-6 213 102)"/></svg></div>
<div class="a y" id="y1" style="left:24px;top:382px;height:31px"></div><div class="a y" id="y2" style="left:24px;top:416px;height:31px"></div>
<div class="h" style="top:381px;left:28px;font-size:32px;line-height:34px">Giorni in cui l’hai<br>superato: 0.</div>
<div class="p" style="top:479px;color:#9b9388">Hai scritto “l’ho superata” 41 volte. Poi,<br>all’una di notte, mi hai caricato tutta la chat<br>per sicurezza.</div>`]];
let CUR=-1;
function dash(el,t){const n=el.getTotalLength();el.style.strokeDasharray=n;el.style.strokeDashoffset=n*(1-cl(t,0,1))}
function rp(f){let k=0;PG.forEach((p,i)=>{if(f>=p[0])k=i});if(k!=CUR){$('rp').innerHTML=PG[k][1];CUR=k}
 const d=f-PG[k][0];$('rp').style.top=([14,7,3][d]??0)+'px';
 if(k==0){dash($('x1'),(f-428)/7);dash($('x2'),(f-436)/7);dash($('cc'),(f-446)/8)}
 if(k==1){BV.forEach((v,i)=>{$('b'+i).style.height=v*2.145*cl((f-467-i*2.900)/4,0,1)+'px'});const h=$('hh');h.style.display=f>=493?'block':'none';h.style.transform=`scale(${kf(f,[[493,.7],[496,1.05],[498,1]])})`}
 if(k==2){$('b4').style.display=f>=515?'block':'none';$('b4').style.transform=`scale(${kf(f,[[515,.6],[517,1.03],[520,1]])})`;const n=$('nw');n.style.display=f>=526?'block':'none';n.style.transform=`rotate(-1deg) scale(${kf(f,[[526,1.3],[528,1.04],[530,1]])})`;$('t1').style.display=f>=537?'block':'none';$('t1').style.opacity=kf(f,[[537,.35],[539,1]]);$('t2').style.display=f>=542?'block':'none';$('t2').style.opacity=kf(f,[[542,.35],[543,1]])}
 if(k==3){dash($('tc'),(f-564)/8);$('y1').style.width=235*cl((f-575)/5.5,0,1)+'px';$('y2').style.width=160*cl((f-587)/6,0,1)+'px'}}
