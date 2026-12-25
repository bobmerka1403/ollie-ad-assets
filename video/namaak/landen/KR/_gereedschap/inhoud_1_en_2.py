L=[['T','자니?'],['','우리 헤어졌어 태현아'],['T','아 맞다 ㅋㅋ'],['','우리 왜 헤어진 거야?'],['T','넌 진짜 좋은 사람이야'],['','근데 왜 헤어졌냐고'],['T','ㅋㅋ'],['','나 이제 진짜 괜찮아'],['T','생일 축하해 🎂'],['','내 생일 지난주야'],['T','아 미안 ㅋㅋ'],['','밥은 먹고 다녀?'],['T','ㅇ'],['','나 진짜 다 잊었어']]
chat("내 사생활, 내 존엄성,<br>전남친 잊은 척한 2년을<br>헤어진 이유 분석 6장이랑<br>맞바꾼 나","Kakaotalk_Chat_태현 🚫.txt","태현",L,[t for n,t in L if n],
["메시지 96,214개 읽는 중...","태현 파악 중...","헤어진 날 찾는 중...","3월 다시 읽는 중...","3월이 아닌데...?","11월 읽는 중...","11월이었네...","‘ㅋㅋ’ 세는 중...","‘ㅋㅋ’ 또 세는 중...","예지 파악 중...","“다 잊었어” 41번...","안 잊었네...","“자니?” 발견...","“자니?” 또 발견...","“자니?” 그만...","한 번 더 확인...","예지 님, 미안해요..."])
sub(r"\[\[197,0\],\[200,468\].*?\[245,41206\]\]","[[197,0],[200,1092],[204,18736],[205,22840],[210,41551],[215,57304],[220,70190],[225,80313],[230,87794],[235,92783],[240,95480],[243,96121],[244,96196],[245,96214]]")
page(0,'''<div class="h" style="top:90px">헤어진 날부터 틀렸어요</div><div class="lab" style="left:24px;top:137px;font-size:13.5px">예지: 화이트데이</div><div class="lab" style="left:186px;top:137px;font-size:13.5px">실제: 빼빼로데이</div>
<div class="cal" style="left:24px"><u>3월</u><s>14</s></div><div class="cal" style="left:186px"><u>11월</u><s>11</s></div>
<svg class="a" style="left:24px;top:163px" width="150" height="186"><path id="x1" d="M9 30L143 158" stroke="#e2162f" stroke-width="5.500" stroke-linecap="round" fill="none"/><path id="x2" d="M141 28L9 158" stroke="#e2162f" stroke-width="5.500" stroke-linecap="round" fill="none"/></svg>
<svg class="a" style="left:186px;top:163px" width="150" height="186"><ellipse id="cc" cx="75" cy="113" rx="66" ry="52" stroke="#f5d90a" stroke-width="4.500" fill="none" transform="rotate(-8 75 113)"/></svg>
<div class="p" style="top:369px">몸은 3월에 떠났지만, 마음은 11월에 먼저<br>퇴근했어요. “보고 싶어”에 “ㅋㅋ 고마워”라고<br>답한 날이에요.</div>''')
BV=[62,58,49,12,7,4,2,1];BM=['8월','9월','10월','11월','12월','1월','2월','3월']
bars=''.join(f'<div class="bar" id="b{i}" style="left:{24+i*39.7}px;bottom:310px;{"background:#f5d90a;" if i==7 else ""}"></div><div class="bv" style="left:{24+i*39.7}px;top:{330-v*2.1-21}px">{v}</div><div class="bm" style="left:{24+i*39.7}px;top:337px">{BM[i]}</div>' for i,v in enumerate(BV))
page(1,'<div class="h" style="top:90px">태현의 조용한 퇴사</div><div class="lab" style="left:24px;top:137px;font-size:13.5px">카톡 한 개당 평균 글자 수</div>'+bars+'''<div class="chip" id="hh" style="left:296px;top:264px;width:42px;height:38px;line-height:37px;font-size:16px;border-radius:8px;padding:0;text-align:center">ㅇ</div>
<div class="p" style="top:372px">갑자기 떠난 게 아니에요. 다달이 글자를<br>반납했어요. 2월에는 “ㅇㅇ”, 3월에는 그것도<br>길었나 봐요.</div>''')
page(2,'''<div class="h" style="top:90px">태현 말 번역해 봤어요</div><div class="a" id="b1" style="left:24px;top:137px;width:298px;height:56px;border-radius:13px;background:#e9e4da;font-size:28px;line-height:36px;padding:10px 18px;letter-spacing:-.6px;color:#2a2621;white-space:nowrap;transform-origin:0 0">넌 진짜 좋은 사람이야</div>
<div class="a y" id="nw" style="left:24px;top:208px;width:259px;height:77px;transform-origin:30% 50%"><div class="h" style="left:12px;top:14px;font-size:52px;line-height:50px;letter-spacing:0">“불합격.”</div></div>
<div id="t1"><div class="chip" style="top:295px">더 좋은 사람 만나</div><div class="yc y" style="left:157px;top:296px">“나 말고.”</div></div>
<div id="t2"><div class="chip" style="top:334px">자니?</div><div class="yc y" style="left:86px;top:335px">“난 심심해.”</div></div>
<div class="p" style="top:379px">헤어지고 나서 “자니?”만 아홉 번 왔어요. 예지가<br>잘 자는지 궁금한 게 아니에요.</div>''')
page(3,'''<div class="a" style="left:21px;top:91px;width:318px;height:272px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(-1.800deg)"><div class="a" style="left:7px;top:7px;right:7px;bottom:7px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover"></div></div>
<div class="a y" id="y1" style="left:24px;top:382px;height:31px"></div><div class="a y" id="y2" style="left:24px;top:416px;height:31px"></div>
<div class="h" style="top:380px;left:27px;font-size:29px;line-height:34.5px;letter-spacing:-.4px">전남친 완전히<br>잊은 지 D+0</div>
<div class="p" style="top:475px;color:#9b9388">“나 진짜 다 잊었어”를 41번 보내고, 혹시 몰라서<br>저한테 또 확인받으러 왔어요. 그래도 2년이면<br>연기 잘한 거예요.</div>''')
sub(r" if\(k==0\)\{.*? if\(k==3\)\{.*?\}\}","""const BV=[62,58,49,12,7,4,2,1];
 if(k==0){dash($('x1'),(f-431)/5);dash($('x2'),(f-435)/4);dash($('cc'),(f-444)/8)}
 if(k==1){BV.forEach((v,i)=>{$('b'+i).style.height=v*2.1*cl((f-468-i*2.9)/3,0,1)+'px'});const h=$('hh');h.style.display=f>=493?'block':'none';h.style.transform=`scale(${kf(f,[[493,.7],[496,1.05],[498,1]])})`}
 if(k==2){$('b1').style.display=f>=514?'block':'none';$('b1').style.transform=`scale(${kf(f,[[514,.6],[517,1.03],[519,1]])})`;const n=$('nw');n.style.display=f>=526?'block':'none';n.style.transform=`rotate(-1.5deg) scale(${kf(f,[[526,1.16],[529,1.03],[531,1]])})`;$('t1').style.display=f>=537?'block':'none';$('t1').style.opacity=kf(f,[[537,.35],[539,1]]);$('t2').style.display=f>=542?'block':'none'}
 if(k==3){$('y1').style.width=168*cl((f-576)/6,0,1)+'px';$('y2').style.width=154*cl((f-584)/6,0,1)+'px'}}""")
endscreen()
