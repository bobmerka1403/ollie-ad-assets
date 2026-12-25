/* WA-BEGIN js: WhatsApp-berichtenscherm. Alles wat per video verschilt staat in WA. */
const WA={
 name:'Camilla ❤️',                                   // kop
 av:{size:'172px auto',pos:'-97px -21px'},          // uitsnede van couple.jpg voor het ronde plaatje (gezicht van de ander)
 title:'Tommi e Camilla: la coppia più<br>processata della storia',
 sub:'Il report di Ollie',
 phpos:'50% 0%',                                   // welk deel van de foto in het bericht staat
 msg:'non ti arrabbiare', bw:196,                   // verzonden bericht en breedte van de bel
 cur:609,                                           // cursor verschijnt
 // [frame, tekst in het invoerveld, toets die omhoog springt ('' = geen, ' ' = spatiebalk), frame waarop de toets weer loslaat]
 ty:[[616,'n','n',619],[619,'no','o',621],[621,'non','n',624],[626,'non ',' ',629],[632,'non t','t',634],[636,'non ti','i',638],[639,'non ti ',' ',642],[644,'non ti a','a',646],[647,'non ti ar','r',649],[651,'non ti arr','r',653],[655,'non ti arra','a',658],[658,'non ti arrab','b',661],[661,'non ti arrabb','b',663],[665,'non ti arrabbi','i',668],[669,'non ti arrabbia','a',672],[672,'non ti arrabbiar','r',675],[675,'non ti arrabbiare','e',678]],
 // woordsuggesties boven het toetsenbord per stand van het invoerveld
 sg:{'':['Io','Non','Ciao'],'n':['“n”','non','niente'],'no':['“no”','non',''],'non':['“non”','non',''],'non ':['che','non','è'],'non t':['“t”','ti','tu'],'non ti':['“ti”','ti',''],'non ti ':['che','non','è'],
  'non ti a':['“a”','arrabbiare','amore'],'non ti ar':['“ar”','arrabbiare','arrivo'],'non ti arr':['“arr”','arrabbiare','arrivo'],'non ti arra':['“arra”','arrabbiare','arrabbiata'],'non ti arrab':['“arrab”','arrabbiare','arrabbiata'],'non ti arrabb':['“arrabb”','arrabbiare','arrabbiata'],'non ti arrabbi':['“arrabbi”','arrabbiare','arrabbiata'],'non ti arrabbia':['“arrabbia”','arrabbiare','arrabbiata'],'non ti arrabbiar':['“arrabbiar”','arrabbiare',''],'non ti arrabbiare':['“arrabbiare”','arrabbiare','']},
 press:689, sent:692,                               // verzendknop ingedrukt, bericht weg
 scroll:[[692,0],[693,4],[694,12],[695,20],[696,26],[697,30],[698,34],[699,36],[700,38],[701,40],[704,41]], // draad schuift omhoog (px)
 tick1:698, tick2:719,                              // klokje -> één grijs vinkje -> twee blauwe
 curoff:[709,724],                                  // cursor knippert uit
 keys:{space:'spazio',ret:'invio'}
};
$('wnm').innerHTML=WA.name;$('wtt').innerHTML=WA.title;$('wsb').textContent=WA.sub;$('wst').textContent=WA.msg;$('wsn').style.width=WA.bw+'px';$('wsn').style.left=(346-WA.bw)+'px';
$('wav').style.backgroundSize=WA.av.size;$('wav').style.backgroundPosition=WA.av.pos;$('wph').style.objectPosition=WA.phpos;
{let r=11;const rnd=()=>{r=(r*1103515245+12345)%2147483648;return r/2147483648};let w='<svg width="360" height="640" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="#8a6f4a" stroke-width="1.400" stroke-linecap="round" stroke-linejoin="round">';const P=['M0 6a6 6 0 1 0 12 0a6 6 0 1 0-12 0','M6 0l1.800 4 4.200.500-3 3 .800 4.500L6 10l-3.800 2 .800-4.500-3-3 4.200-.500z','M0 3c2-4 5-4 6 0c1-4 4-4 6 0c0 4-4 7-6 9c-2-2-6-5-6-9','M0 10c3-9 6 4 9-5s5 4 7-3','M1 1h10v8H6l-3 3V9H1z','M0 8l5-8 5 8zM2 8v5h6V8','M2 0v12M0 3l2-3 2 3M8 2a4 4 0 1 0 0 8','M0 2h12M2 2v9h8V2M4 5v4M8 5v4','M6 0v12M0 6h12M2 2l8 8M10 2l-8 8','M0 9a6 6 0 0 1 12 0zM6 3V0'];for(let y=0;y<17;y++)for(let x=0;x<9;x++){const p=P[Math.floor(rnd()*P.length)],rot=Math.round(rnd()*70-35);w+=`<path transform="translate(${x*41+(y%2?20:1)+rnd()*8} ${y*39+4+rnd()*8}) rotate(${rot} 6 6) scale(${1.15+rnd()*.35})" d="${p}"/>`}w+='</g></svg>';$('wwall').innerHTML=w}
const WKR=[['qwertyuiop',6,35.3,30.2,48],['asdfghjkl',19,36.56,29.5,98],['zxcvbnm',65.7,33.55,27,148]];
const wctx=document.createElement('canvas').getContext('2d');
function wkbd(sg,key){let h=sg.map((w,i)=>`<div class="wsg" style="left:${i*119.5+2}px">${w}</div>`).join('')+'<div class="a" style="left:119px;top:13px;width:1px;height:20px;background:#c3c5cb"></div><div class="a" style="left:239px;top:13px;width:1px;height:20px;background:#c3c5cb"></div>';
 for(const[r,x0,pt,w,top]of WKR)[...r].forEach((c,i)=>{const x=x0+i*pt,dn=c===key;h+=`<div class="wk${dn?' dn':''}" style="left:${x}px;top:${top}px;width:${w}px">${c}</div>`;if(dn)h+=`<div class="wpop" style="left:${x+w/2-23.5}px;top:${top-48}px">${c}</div>`});
 h+=`<div class="wk g" style="left:6px;top:148px;width:41px"><svg width="41" height="40"><path d="M20.500 11.500l8 8.300h-4.300v6.700h-7.400v-6.700h-4.300z" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/></svg></div><div class="wk g" style="left:313px;top:148px;width:41px"><svg width="41" height="40"><path d="M16 12.500h10.500a2.500 2.500 0 0 1 2.500 2.500v10a2.500 2.500 0 0 1-2.500 2.500H16l-6.300-7.500z M18.300 17l6 6M24.300 17l-6 6" fill="none" stroke="#111" stroke-width="1.500" stroke-linejoin="round" stroke-linecap="round"/></svg></div><div class="wk g" style="left:6px;top:199px;width:85px;font-size:15px;line-height:39px">123</div><div class="wk${key===' '?' gd':''}" style="left:97px;top:199px;width:166px;font-size:15px;line-height:39px">${WA.keys.space}</div><div class="wk g" style="left:269px;top:199px;width:85px;font-size:15px;line-height:39px">${WA.keys.ret}</div>`;return h}
let WKU=null;
function im(f){let s='',key='';for(const[a,t,k,e]of WA.ty)if(f>=a){s=t;key=f<e?k:''}const sent=f>=WA.sent;if(sent){s='';key=''}
 $('wtx').textContent=s;wctx.font='15px Inter';const tw=s?wctx.measureText(s).width:0;
 const cu=$('wcu');cu.style.display=f>=WA.cur&&!(f>=WA.curoff[0]&&f<WA.curoff[1])?'block':'none';cu.style.left=(70.500+tw+(s?.8:0))+'px';
 $('win').style.width=(s?237:196)+'px';$('wsk').style.left=(s?272:227)+'px';$('wcm').style.display=s?'none':'block';
 $('wmi').style.display=s?'none':'block';$('wpl').style.display=s?'block':'none';$('wgo').style.opacity=f>=WA.press&&f<WA.sent?kf(f,[[WA.press,.85],[WA.sent-1,.6]]):1;
 const st=s+'|'+key;if(st!==WKU){$('wkb').innerHTML=wkbd(WA.sg[s]||['','',''],key);WKU=st}
 $('wth').style.transform=`translateY(${-kf(f,WA.scroll)}px)`;
 const b=$('wsn');b.style.display=f>WA.sent?'block':'none';b.style.opacity=kf(f,[[WA.sent,0],[WA.sent+1,.25],[WA.sent+3,1]]);
 $('wk0').style.display=f<WA.tick1?'block':'none';$('wk1').style.display=f>=WA.tick1&&f<WA.tick2?'block':'none';$('wk2').style.display=f>=WA.tick2?'block':'none'}
/* WA-END js */
