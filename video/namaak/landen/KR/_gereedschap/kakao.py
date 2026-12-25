# KakaoTalk-achtig berichtenscherm (neutrale iconen, geen merklogo) met Koreaans 2-set toetsenbord.
def kakao(title,card1,card2,typed,sent_text,TY,sendf=687,time="10:14",photo_pos="50% 30%"):
    global src
    K="'Inter','Noto Sans CJK KR','Noto Color Emoji',sans-serif"
    html='''<div class="sc" id="sI" style="background:#b1c5d8">
 <div class="a" id="ith" style="left:0;right:0;top:0">
  <div class="a" style="left:124px;top:135px;width:225px;height:171px;border-radius:9px;background:#fdfdfd;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:225px;height:118px;object-fit:cover;object-position:%s"><div class="a" style="left:10px;top:127px;font-size:11.6px;font-weight:700;line-height:16px;letter-spacing:-.5px;white-space:nowrap;color:#111">%s</div><div class="a" style="left:10px;top:147px;font-size:9.4px;color:#a9a9ae;letter-spacing:.1px">%s</div></div>
  <div class="a" style="left:76px;top:294px;font-size:8.2px;color:#55657a;white-space:nowrap">오후 %s</div>
  <div class="a" id="isn" style="right:11px;top:314px;height:25px;border-radius:9px;background:#fee500;color:#191919;font-size:12.6px;line-height:24px;padding:0 9px;letter-spacing:-.4px;white-space:nowrap;transform-origin:100%% 100%%">%s</div>
  <div class="a" id="idl" style="left:210px;top:328px;font-size:8.2px;color:#55657a;white-space:nowrap">오후 %s</div>
 </div>
 <div class="a" style="left:0;right:0;top:0;height:92px;background:#b1c5d8"></div>
 <div class="a" style="left:45px;top:19px;font-size:15.5px;font-weight:600;color:#111">%s</div>
 <svg class="a" style="left:256px;top:22px" width="76" height="13" viewBox="0 0 76 13"><rect x="0" y="8" width="3" height="4" rx="1" fill="#111"/><rect x="5" y="6" width="3" height="6" rx="1" fill="#111"/><rect x="10" y="3.5" width="3" height="8.5" rx="1" fill="#111"/><rect x="15" y="1" width="3" height="11" rx="1" fill="#111"/><path d="M26 4.5a9 9 0 0 1 12 0M28.5 7.3a5.4 5.4 0 0 1 7 0M31 10a1.6 1.6 0 0 1 2 0" fill="none" stroke="#111" stroke-width="1.7" stroke-linecap="round"/><rect x="47" y="1.5" width="23" height="10.5" rx="3.3" fill="none" stroke="#111" stroke-width="1.1"/><rect x="49" y="3.4" width="15" height="6.7" rx="1.7" fill="#111"/></svg>
 <svg class="a" style="left:9px;top:64px" width="34" height="20" viewBox="0 0 34 20"><path d="M11 2.500l-7.500 7.500 7.500 7.500" fill="none" stroke="#111" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="16" y="14.500" font-size="12.500" fill="#111" font-family="Inter">2</text></svg>
 <div class="a" style="left:0;right:0;top:66px;text-align:center;font-size:13.6px;font-weight:600;color:#111;letter-spacing:-.4px">%s</div>
 <svg class="a" style="left:289px;top:66px" width="20" height="20" viewBox="0 0 20 20"><circle cx="8.500" cy="8.500" r="5.800" fill="none" stroke="#111" stroke-width="1.800"/><path d="M13 13l5 5" stroke="#111" stroke-width="1.800" stroke-linecap="round"/></svg>
 <svg class="a" style="left:326px;top:68px" width="18" height="16" viewBox="0 0 18 16"><path d="M1 2h16M1 8h16M1 14h16" stroke="#111" stroke-width="1.700" stroke-linecap="round"/></svg>
 <div class="a" style="left:0;right:0;top:316px;height:48px;background:#fff"></div>
 <svg class="a" style="left:11px;top:327px" width="24" height="24" viewBox="0 0 24 24"><rect x="2" y="2" width="20" height="20" rx="5" fill="none" stroke="#222" stroke-width="1.600"/><path d="M12 7v10M7 12h10" stroke="#222" stroke-width="1.600" stroke-linecap="round"/></svg>
 <div class="a" style="left:45px;top:323px;width:266px;height:32px;border-radius:16px;background:#f4f4f4"></div>
 <div class="a" id="itx" style="left:58px;top:330px;font-size:12.6px;line-height:18px;white-space:pre;color:#222;letter-spacing:-.3px"></div>
 <div class="a" id="icr" style="top:330px;width:1.500px;height:18px;background:#3b6fd6"></div>
 <svg class="a" style="left:286px;top:329px" width="20" height="20" viewBox="0 0 20 20"><circle cx="10" cy="10" r="8.200" fill="none" stroke="#333" stroke-width="1.400"/><circle cx="7.200" cy="8.300" r="1" fill="#333"/><circle cx="12.800" cy="8.300" r="1" fill="#333"/><path d="M6.500 11.800a4.200 4.200 0 0 0 7 0" fill="none" stroke="#333" stroke-width="1.400" stroke-linecap="round"/></svg>
 <svg class="a" id="imc" style="left:326px;top:329px" width="20" height="20" viewBox="0 0 20 20"><path d="M7.500 3l-1.500 14M13.500 3l-1.500 14M3 7.500h14M2.500 12.500h14" stroke="#333" stroke-width="1.500" stroke-linecap="round"/></svg>
 <div class="a" id="isd" style="left:321px;top:324px;width:30px;height:30px;border-radius:15px;background:#fee500"><svg width="30" height="30"><path d="M15 21.500V9M10 13.500l5-5 5 5" fill="none" stroke="#111" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
 <div id="ikbw" style="position:absolute;left:0;right:0;top:364px;bottom:0;background:#e3e4e9;border-radius:0"><div id="ikb" style="position:absolute;inset:0"></div>
  <svg class="a" style="left:22px;top:238px" width="22" height="22" viewBox="0 0 22 22"><circle cx="11" cy="11" r="9" fill="none" stroke="#3c3d42" stroke-width="1.400"/><ellipse cx="11" cy="11" rx="4" ry="9" fill="none" stroke="#3c3d42" stroke-width="1.400"/><path d="M2 11h18M3.500 6.500h15M3.500 15.500h15" stroke="#3c3d42" stroke-width="1.400"/></svg>
  <svg class="a" style="left:317px;top:236px" width="18" height="26" viewBox="0 0 14 20"><rect x="4" y="1" width="6" height="11" rx="3" fill="none" stroke="#3c3d42" stroke-width="1.300"/><path d="M1 9a6 6 0 0 0 12 0M7 15v4M4 19h6" fill="none" stroke="#3c3d42" stroke-width="1.300"/></svg>
  <div class="a" style="left:117px;top:265px;width:126px;height:4.500px;border-radius:3px;background:#111"></div></div>
</div>
'''%(photo_pos,card1,card2,time,sent_text,time,time,title)
    sub(r'<div class="sc" id="sI">.*?(?=<div class="sc" id="sE">)',html)
    sub(r'#sI\{background:#fff\}#ikbw\{[^}]*\}','')
    sub(r'\.ky\{[^}]*\}\.ky\.g\{[^}]*\}',".ky{position:absolute;height:41px;border-radius:5px;background:#fff;box-shadow:0 1px 0 #9a9ca3;font-size:19px;line-height:40px;text-align:center;color:#111;font-family:%s}.ky.g{background:#cecfd4;font-size:14px}"%K)
    js='''/* KakaoTalk-achtig slot */
const KR=['ㅂㅈㄷㄱㅅㅛㅕㅑㅐㅔ','ㅁㄴㅇㄹㅎㅗㅓㅏㅣ','ㅋㅌㅊㅍㅠㅜㅡ'];
function kbd(){let h='<div class="a" style="left:121px;top:13px;width:1px;height:14px;background:#b6b8bf"></div><div class="a" style="left:240px;top:13px;width:1px;height:14px;background:#b6b8bf"></div>';
 KR.forEach((r,ri)=>{const n=r.length,w=32,g=4,x0=(360-(n*w+(n-1)*g))/2;[...r].forEach((c,i)=>{h+=`<div class="ky" style="left:${x0+i*(w+g)}px;top:${40+ri*49}px;width:${w}px">${c}</div>`})});
 h+=`<div class="ky g" style="left:4px;top:138px;width:42px"><svg width="42" height="41"><path d="M21 12l-8 9h4.500v7h7v-7H29z" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/></svg></div><div class="ky g" style="left:314px;top:138px;width:42px"><svg width="42" height="41"><path d="M15 13h14a2.500 2.500 0 0 1 2.500 2.500v10A2.500 2.500 0 0 1 29 28H15l-6.500-7.500z" fill="none" stroke="#111" stroke-width="1.500" stroke-linejoin="round"/><path d="M18.500 17.500l6 6M24.500 17.500l-6 6" stroke="#111" stroke-width="1.500" stroke-linecap="round"/></svg></div><div class="ky g" style="left:4px;top:187px;width:42px">123</div><div class="ky g" style="left:54px;top:187px;width:36px"><svg width="36" height="41"><circle cx="18" cy="20.500" r="8.500" fill="none" stroke="#111" stroke-width="1.400"/><circle cx="15" cy="18.500" r="1.100" fill="#111"/><circle cx="21" cy="18.500" r="1.100" fill="#111"/><path d="M14 22.500a4.600 4.600 0 0 0 8 0" fill="none" stroke="#111" stroke-width="1.400" stroke-linecap="round"/></svg></div><div class="ky" style="left:98px;top:187px;width:168px;font-size:13.5px">스페이스</div><div class="ky g" style="left:272px;top:187px;width:84px"><svg width="84" height="41"><path d="M50 14v8.500H35M39.500 18l-4.500 4.500 4.500 4.500" fill="none" stroke="#111" stroke-width="1.700" stroke-linecap="round" stroke-linejoin="round"/></svg></div>`;return h}
const TY=%s,SENDF=%d;
let KU=null;
function im(f){let s='';for(const[a,t]of TY)if(f>=a)s=t;const sent=f>=SENDF;if(sent)s='';
 $('itx').textContent=s;$('isd').style.display=s?'block':'none';$('imc').style.display=s?'none':'block';
 $('icr').style.left=(58+$('itx').offsetWidth+1)+'px';
 if(!KU){$('ikb').innerHTML=kbd();KU=1}
 $('ith').style.transform=`translateY(${sent?kf(f,[[SENDF,0],[SENDF+1,-24],[SENDF+3,-35],[SENDF+5,-38]]):0}px)`;
 const b=$('isn');b.style.display=sent?'block':'none';b.style.opacity=kf(f,[[SENDF,.3],[SENDF+2,1]]);$('idl').style.display=sent?'block':'none'}
'''%(json.dumps(TY,ensure_ascii=False),sendf)
    sub(r'/\* iMessage-slot \*/.*?(?=function place)',js)
