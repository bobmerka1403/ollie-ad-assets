/* LINE-achtig berichtenscherm, herbruikbaar (TW, JP, TH). Gebruik:
   const lj=Lijn(element, {naam, foto, fotoPos, titel, onder, tijd, gelezen, leeg:'Aa', bubbel, toetsen:TOETSEN_XX, zend:687, lees:710,
     typ:[[frame, tekst, [kandidaten], toets, los]]});  lj(f) tekent frame f.
   toets = de toets die 2 frames opspringt (of 'spatie'); los=1: tekst is bevestigd, dus zonder blauwe markering.
   toetsen = {t:[{c,x,y,w,h,fs,g,svg,id,geenpop}], wissel:{id:[tekst tijdens typen, tekst in rust]}} */
function Lijn(el,C){
 const smile=(r,s,w)=>`<circle cx="0" cy="0" r="${r}" fill="none" stroke="${s}" stroke-width="${w}"/><circle cx="${-r*.36}" cy="${-r*.2}" r="${r*.12}" fill="${s}"/><circle cx="${r*.36}" cy="${-r*.2}" r="${r*.12}" fill="${s}"/><path d="M${-r*.46} ${r*.2}a${r*.5} ${r*.5} 0 0 0 ${r*.92} 0" fill="none" stroke="${s}" stroke-width="${w}" stroke-linecap="round"/>`;
 const mic=(s,w)=>`<rect x="-4" y="-10" width="8" height="13.5" rx="4" fill="none" stroke="${s}" stroke-width="${w}"/><path d="M-7 -1.500a7 7 0 0 0 14 0M0 5.500v4.500" fill="none" stroke="${s}" stroke-width="${w}" stroke-linecap="round"/>`;
 const S=(x,y,i,id='')=>`<svg class="a" ${id&&`id="${id}"`} style="left:${x-16}px;top:${y-16}px" width="32" height="32" viewBox="-16 -16 32 32">${i}</svg>`;
 const T=C.toetsen,k=t=>`<div class="t${t.g?' g':''}" ${t.id?`id="lj-${t.id}"`:''} style="left:${t.x}px;top:${t.y}px;width:${t.w}px;height:${t.h}px;line-height:${t.h}px;font-size:${t.fs||17.6}px">${t.svg?`<svg width="${t.w}" height="${t.h}" viewBox="${-t.w/2} ${-t.h/2} ${t.w} ${t.h}">${t.svg=='smile'?smile(9,'#0c0c0c',1.4):t.svg}</svg>`:t.c}</div>`;
 el.innerHTML=`<div class="lj"><div class="a" id="lj-th" style="left:0;right:0;top:0">
<div class="a kaart"><div class="fo" style="background-image:url(${C.foto});background-position:${C.fotoPos||'50% 30%'}"></div><div class="ti">${C.titel}</div><div class="on">${C.onder}</div></div>
<div class="a kl" style="right:241px;top:262.500px">${C.tijd}</div>
<div id="lj-s"><div class="a bub" style="top:278.500px" id="lj-b">${C.bubbel}</div><div class="a kl" id="lj-g" style="text-align:right;top:287.500px">${C.gelezen}</div><div class="a kl" id="lj-t" style="top:300.500px">${C.tijd}</div></div></div>
<div class="a kop"><div class="a" style="left:46px;top:18.500px;font-size:15.300px;line-height:20px;font-weight:600;letter-spacing:.1px">10:14</div>
<svg class="a" style="left:0;top:0" width="360" height="97"><g fill="#0c0c0c"><rect x="258" y="31.500" width="3.200" height="3.300" rx="1"/><rect x="262.600" y="29.500" width="3.200" height="5.300" rx="1"/><rect x="267.200" y="27" width="3.200" height="7.800" rx="1"/><rect x="271.800" y="24.500" width="3.200" height="10.300" rx="1"/><path d="M289 34.500l-2.600-2.800a3.700 3.700 0 0 1 5.200 0z"/></g><path d="M283 27.900a8.600 8.600 0 0 1 12 0M285.100 30.500a5.500 5.500 0 0 1 7.800 0" fill="none" stroke="#0c0c0c" stroke-width="1.900"/><rect x="304.300" y="24" width="22" height="10.800" rx="3.300" fill="none" stroke="#5b6d86" stroke-width="1"/><rect x="305.700" y="25.400" width="12.300" height="8" rx="2" fill="#0c0c0c"/><path d="M327.600 27.600v3.600c1.200-.6 1.200-3 0-3.600z" fill="#5b6d86"/>
<g fill="none" stroke="#141a22" stroke-width="1.700" stroke-linecap="round" stroke-linejoin="round"><path d="M20.700 65.300l-8.500 8.300 8.500 8.300"/><circle cx="265.800" cy="75" r="6.900"/><path d="M270.900 80.100l4.300 4.200"/><path d="M327.300 70.800h15.200M327.300 76.200h15.200M327.300 81.600h15.200"/><path d="M295.300 68.300l2.300-.6 2.700 4.700-1.900 1.800c.9 2.200 2.600 3.900 4.900 5l1.900-1.900 4.200 2.700-.5 2.300c-.4 1.200-1.700 1.600-3 1.400-6.200-1-11-6-11.900-12.200-.1-1.500.1-2.800 1.300-3.200z" stroke-width="1.500"/></g></svg>
<div class="a" style="left:25.500px;top:64px;font-size:14px;line-height:20px;color:#141a22">2</div><div class="a" style="left:56px;top:65.500px;font-size:15.400px;line-height:21px;font-weight:700;white-space:nowrap">${C.naam}</div></div>
<div class="a bal"></div><div class="a pil" id="lj-p"></div>${S(18.8,308.2,'<path d="M-3.700-6.800l7 6.800-7 6.800" fill="none" stroke="#2b2b2b" stroke-width="1.900" stroke-linecap="round" stroke-linejoin="round"/>')}
<div class="a" id="lj-l" style="left:55.500px;top:298.500px;font-size:14px;line-height:20px;color:#a2a2a4">${C.leeg||'Aa'}</div><div class="a tx" id="lj-x"></div><div class="a cr" id="lj-c"></div>
${S(0,308.3,smile(8.6,'#2b2b2b',1.3),'lj-e')}${S(337.5,307.3,mic('#3a3a3a',1.3),'lj-m')}${S(336.3,308.3,'<path d="M-9.300-8.300l18.600 8.300-18.600 8.300 2.500-8.300z" fill="#3f57d6"/><path d="M-6.800 0h7" stroke="#fff" stroke-width="1.300"/>','lj-v')}
<div class="a kb"></div><div class="a ks" id="lj-k"></div>${S(339.4,352,'<path d="M-6-3l6 6 6-6" fill="none" stroke="#2f3033" stroke-width="1.700" stroke-linecap="round" stroke-linejoin="round"/>','lj-d')}
${T.t.map(k).join('')}${T.extra||''}
${T.geenvoet?'':S(33.5,611,'<g fill="none" stroke="#4b4c50" stroke-width="1.300"><circle r="10.300"/><ellipse rx="4.600" ry="10.300"/><path d="M-10.300 0h20.600M-8.700-5.300h17.400M-8.700 5.300h17.400"/></g>')+S(326.5,609.8,`<g transform="scale(1.130)">${mic('#4b4c50',1.2)}</g>`)}
<div class="a" style="left:117.300px;top:629px;width:125.400px;height:4.700px;border-radius:3px;background:#0c0c0c"></div><div id="lj-o"></div></div>`;
 const q=i=>document.getElementById('lj-'+i),kf=(f,a)=>{if(f<=a[0][0])return a[0][1];for(let i=1;i<a.length;i++)if(f<=a[i][0])return a[i-1][1]+(a[i][1]-a[i-1][1])*(f-a[i-1][0])/(a[i][0]-a[i-1][0]);return a[a.length-1][1]};
 const Z=C.zend||687,G=C.lees||710;
 return f=>{let c=null;for(const t of C.typ)if(f>=t[0])c=t;const weg=f>=Z;if(weg)c=null;
  const s=c?c[1]:'',los=c&&c[4],toets=c&&f<c[0]+2?c[3]:null;
  q('x').textContent=s;q('x').className='a tx'+(s&&!los?' sel':'');q('x').style.display=s?'block':'none';q('l').style.display=s?'none':'block';
  q('c').style.left=(s?51+q('x').offsetWidth+1.6:52)+'px';q('p').style.width=(s?275.8:281.2)+'px';q('e').style.left=(s?294.6:300)-16+'px';q('m').style.display=s?'none':'block';q('v').style.display=s?'block':'none';
  const ka=c&&!los?c[2]:[];q('k').innerHTML=ka.map(x=>`<span>${x}</span>`).join('');q('d').style.display=ka.length?'block':'none';
  for(const i in T.wissel||{})q(i).textContent=T.wissel[i][c&&!los?0:1];
  let o='';if(toets){const t=T.t.find(t=>(t.id||t.c)==toets);if(!t)throw 'toets '+toets;if(t.geenpop)q(t.id).classList.add('in');else{const m=t.x+t.w/2;o=`<div class="pop" style="left:${m-25}px;top:${t.y-56.7}px">${t.c}</div><div class="nek" style="left:${t.x}px;top:${t.y-6}px;width:${t.w}px;height:${t.h+6}px"></div>`}}
  for(const t of T.t)if(t.geenpop&&t.id&&t.id!=toets)q(t.id).classList.remove('in');
  q('o').innerHTML=o;
  q('th').style.transform=`translateY(${weg?kf(f,[[Z,-14.5],[Z+1,-24.5],[Z+2,-30.5],[Z+3,-35],[Z+4,-37],[Z+5,-37.5]]):0}px)`;
  q('s').style.display=weg?'block':'none';q('s').style.opacity=kf(f,[[Z,.35],[Z+1,.6],[Z+2,.85],[Z+3,1]]);q('g').style.display=f>=G?'block':'none';
  const r=q('b').offsetWidth+10.8+5;q('g').style.right=q('t').style.right=(r+(C.labelx||0))+'px'};
}
