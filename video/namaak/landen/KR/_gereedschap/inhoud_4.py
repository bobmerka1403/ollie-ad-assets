exec(open(__import__('os').path.dirname(sys.argv[2])+'/kakao.py',encoding='utf8').read())
L=[['T','우리 괜찮은 거지?'],['','나 화 안 났어'],['T','오 다행 ㅎㅎ'],['','다행???'],['T','금요일에 애들이랑 한잔해도 돼?'],['','마음대로 해'],['T','고마워 자기야!!'],['','하'],['T','나 뭐 잘못했어...?'],['','그걸 몰라서 물어?'],['T','미안해 ㅠㅠ'],['','뭐가 미안한데'],['T','...다?'],['','서현이 누구야'],['T','내 동생...']]
chat("남친이랑 한 사적인 카톡<br>187,412개를 내보내기 해서<br>굳이 AI한테<br>내가 쓰레기란 소리 듣는 나","Kakaotalk_Chat_민석 🐻.txt","민석",L,[t for n,t in L if not n],
["메시지 187,412개 읽는 중...","민석 파악 중...","“화 안 났어” 번역 중...","화났네...","“마음대로 해” 번역 중...","민석 님, 하지 마요...","비밀 시험 채점 중...","서현이 찾는 중...","친동생이네...","유진 파악 중...","사과 91개 읽는 중...","민석 죄목 찾는 중...","꿈이네...","범인 찾는 중...","민석은 아닌데...?","재수사 중...","유진 님, 미안해요..."])
sub(r"\[\[197,0\],\[200,2130\].*?\[245,187412\]\]","[[197,0],[200,2126],[204,36495],[205,44489],[210,80935],[215,111620],[220,136721],[225,156438],[230,171010],[235,180728],[240,185982],[243,187231],[244,187376],[245,187412]]")
page(0,'''<div class="h" style="top:90px">“나 화 안 났어”</div><div class="lab" style="left:24px;top:137px">유진이 말한 횟수</div>
<div class="a" id="n61" style="left:22px;top:157px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:.5px;color:#111">0</div><div class="a" id="bb" style="left:24px;top:228px;height:18px;border-radius:3px;background:#111"></div>
<div id="yn"><div class="lab" style="left:24px;top:264px">진짜 화 안 났던 횟수</div><div class="a" style="left:22px;top:285px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:.5px;color:#111">2</div><div class="a" style="left:24px;top:352px;width:5px;height:20px;border-radius:2px;background:#f5d90a"></div></div>
<div class="p" style="top:400px">둘 중 하나는 수면내시경 직후였어요. 행복해<br>보여서 그냥 쳐줬어요.</div>''')
def card(i,t):
    y=138+i*74
    return f'<div class="a" style="left:24px;top:{y}px;width:312px;height:62px;border-radius:9px;background:#fff;border:1px solid #ddd5c8;font-size:16px;font-weight:700;line-height:60px;padding-left:15px;letter-spacing:-.4px;white-space:nowrap">{t}</div><div class="a" id="F{i+1}" style="left:281px;top:{y+1}px;font-size:54px;line-height:60px;font-weight:900;color:#e2162f;transform-origin:50% 50%">F</div>'
page(1,'<div class="h" style="top:90px">민석만 모르고 본 시험</div>'+card(0,'“나 뭐 달라진 거 없어?”')+card(1,'“마음대로 해”')+card(2,'“선물 진짜 필요 없어”')+'''
<div class="p" style="top:368px">필요 없대서 안 샀대요. 카톡에 증거까지 있는데<br>졌어요. 지금도 할부로 혼나는 중이에요.</div>''')
page(2,'''<div class="h" style="top:90px">민석의 91번째 사과</div>
<div class="a" id="b1" style="left:24px;top:137px;width:300px;height:106px;border-radius:14px;background:#e9e4da;font-size:30px;line-height:41px;padding:12px 22px;letter-spacing:-.5px;color:#2a2621;transform-origin:0 0;white-space:nowrap">꿈에서 바람피워서<br>미안해...</div>
<div class="a y" id="co" style="left:24px;top:250px;width:251px;height:50px;transform-origin:30% 50%"><div class="h" style="left:9px;top:7px;font-size:31px;line-height:36px;letter-spacing:.6px">이틀 더 화냈어요.</div></div>
<div class="p" style="top:318px">민석은 뭘 잘못했는지도 몰랐어요. 유진은 “그걸<br>몰라?”라고 했고요. 모르죠. 유진 꿈인데. 그래도<br>꽃은 사 왔어요.</div>''')
sub(r'<ellipse id="tc" cx="91" cy="139" rx="54" ry="70"[^>]*transform="rotate\(6 91 139\)"/>','<ellipse id="tc" cx="92" cy="120" rx="50" ry="64" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(6 92 120)"/>')
sub(r'<div class="h" style="top:390px;left:29px;font-size:41px;line-height:42px;-webkit-text-stroke:1px #1d1a17">It’s you, Lauren\.</div>','<div class="h" style="top:389px;left:29px;font-size:34px;line-height:42px;letter-spacing:0">네, 유진 님이에요.</div>')
sub(r'<div class="p" style="top:479px;color:#9b9388">I read all of it.*?sides\.</div>','<div class="p" style="top:479px;color:#9b9388">유진 변호사로 읽기 시작했는데요. 중간에 민석<br>쪽으로 이직했어요.</div>')
rep("$('y1').style.width=296*","$('y1').style.width=260*")
kakao("민석 🐻","메시지 187,412개, 범인은 한 명","Ollie의 리포트","","나 화 안 났어",[[616,'ㄴ'],[620,'나'],[627,'나 ㅎ'],[633,'나 화'],[643,'나 화 ㅇ'],[650,'나 화 안'],[658,'나 화 안 ㄴ'],[662,'나 화 안 나'],[666,'나 화 안 났'],[669,'나 화 안 났ㅇ'],[673,'나 화 안 났어']],687)
endscreen()
