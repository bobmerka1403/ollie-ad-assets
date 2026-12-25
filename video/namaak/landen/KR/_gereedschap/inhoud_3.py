exec(open(__import__('os').path.dirname(sys.argv[2])+'/kakao.py',encoding='utf8').read())
L=[['D','오빠 화났어?'],['','아니'],['D','진짜?'],['','ㅇㅇ'],['D','말 안 해도 되니까 집 가면 톡만 해줘'],['','야 이 너구리 봐 ㅋㅋㅋㅋ'],['D','너구리... 귀엽다'],['D','우리 일요일에 뭐 할까?'],['','솜사탕 물에 씻음 ㅋㅋㅋ'],['D','문고리에 죽 걸어놨어'],['','ㄱㅅ'],['D','잘 자 오빠 ❤️'],['D','잘 자 오빠?'],['D','오빠 화났어?']]
sub(r"const MS=\[\];let Y=0;.*?const PER=[^;]*;","const MS=[];let Y=0;for(let r=0;r<40;r++)for(const[n,t]of L){const d=document.createElement('div');d.className='m '+(n?'l':'r');d.style.top=Y+'px';d.innerHTML=(n?'<small>다은</small>':'')+t;$('ch').appendChild(d);MS.push([d,Y,n?35.5:24.5,HI.includes(t)]);Y+=n?46:35}\nconst PER=L.reduce((a,[n])=>a+(n?46:35),0);")
src=src.replace("<small>다은</small>","<small>X</small>",1)
chat("여친이랑 한 사적인 카톡<br>187,412개를 내보내기 해서<br>굳이 AI한테<br>내가 쓰레기란 소리 듣는 나","Kakaotalk_Chat_다은 ❤️.txt","다은",L,['진짜?','말 안 해도 되니까 집 가면 톡만 해줘','너구리... 귀엽다','우리 일요일에 뭐 할까?','문고리에 죽 걸어놨어','잘 자 오빠 ❤️'],
["메시지 187,412개 읽는 중...","다은 파악 중...","“화났어?” 세는 중...","아직 세는 중...","재현 파악 중...","다은 장문 읽는 중...","재현 답장 읽는 중...","이게 끝이야...?","너구리 영상 보는 중...","너구리 또 보는 중...","문고리에 죽 발견...","‘잘 자’ 세는 중...","재현 ‘잘 자’ 0개...","범인 찾는 중...","재수사 중...","재재수사 중...","재현 님, 미안해요..."])
sub(r"\[\[197,0\],\[200,2130\].*?\[245,187412\]\]","[[197,0],[200,2126],[204,36495],[205,44489],[210,80935],[215,111620],[220,136721],[225,156438],[230,171010],[235,180728],[240,185982],[243,187231],[244,187376],[245,187412]]")
NUM='font-size:66px;line-height:72px;font-weight:900;letter-spacing:.5px;color:#111'
page(0,f'''<div class="h" style="top:90px">“화났어?”</div><div class="lab" style="left:24px;top:137px">다은이 물어본 횟수</div>
<div class="a" id="n61" style="left:22px;top:157px;{NUM}">0</div><div class="a" id="bb" style="left:24px;top:228px;height:18px;border-radius:3px;background:#111"></div>
<div id="yn"><div class="lab" style="left:24px;top:264px">재현이 물어본 횟수</div><div class="a" id="n2" style="left:22px;top:285px;{NUM}">4</div><div class="a" style="left:24px;top:352px;width:5px;height:20px;border-radius:2px;background:#f5d90a"></div></div>
<div class="p" style="top:400px">영화관 옆자리에 앉아서도 카톡으로 두 번<br>물어봤어요. 재현은 “아니”만 388번 하고, 왜 자꾸<br>묻는지는 한 번도 안 물어봤어요.</div>''')
G='height:50px;border-radius:13px;background:#e9e4da;font-size:23px;line-height:49px;padding:0 15px;color:#2a2621;white-space:nowrap;transform-origin:0 50%;letter-spacing:-.4px'
page(1,f'''<div class="h" style="top:92px;line-height:32px">재현은 ‘잘 자’를 끊었고,<br>다은은 못 끊었어요</div><div class="a" id="g1" style="left:24px;top:170px;{G}">잘 자 오빠 ❤️</div><div class="a" id="g2" style="left:24px;top:229px;{G}">잘 자 오빠 ❤️</div><div class="a" id="g3" style="left:24px;top:288px;{G}">잘 자 오빠 ❤️</div>
<div class="a y" id="co" style="left:24px;top:344px;width:236px;height:60px;transform-origin:30% 50%"><div class="h" style="left:10px;top:11px;font-size:37px;line-height:40px;letter-spacing:0">47일째 혼자.</div></div>
<div class="p" style="top:420px">31일째에는 물음표도 붙여 봤어요. “잘 자 오빠?”<br>그날 재현의 답은 치킨 사진이었어요.</div>''')
page(2,'''<div class="h" style="top:90px">다은이 보낸 장문</div>
<div class="a" id="b1" style="left:24px;top:137px;width:300px;height:90px;border-radius:9px;background:#e9e4da;font-size:12.3px;line-height:16.3px;padding:5px 8px;color:#2a2621;transform-origin:0 0;white-space:nowrap;letter-spacing:-.6px">오빠 내가 예민한 걸 수도 있는데 우리 요즘 좀 이상한<br>거 나만 느껴? 아까도 일요일에 뭐 할까 물어봤는데<br>오빠는 너구리 영상 보냈잖아. 너구리 귀여웠어.<br>저장도 했어. 근데 나는 일요일 얘기가 하고 싶었어. 뭘<br>해달라는 게 아니라 그냥 우리 같이 있는 거 맞나 해서...</div>
<div id="bl"><div class="lab" style="right:24px;top:239px;font-size:14.5px">재현의 답장</div>
<div class="a" id="b2" style="right:24px;top:269px;height:55px;border-radius:13px;background:#fee500;font-size:27px;line-height:54px;padding:0 17px;letter-spacing:-.6px;color:#2a2621;transform-origin:100% 50%;white-space:nowrap">너구리 또 있는데 볼래?</div></div>
<div class="p" style="top:338px">다은은 그 너구리도 귀엽다고 했어요. 이런 사람<br>또 없어요, 재현 님.</div>''')
sub(r'<ellipse id="tc"[^>]*/>','<ellipse id="tc" cx="102" cy="88" rx="80" ry="78" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(6 102 88)"/>')
sub(r'<div class="h" style="top:390px;left:29px;font-size:41px;line-height:42px;-webkit-text-stroke:1px #1d1a17">It’s you, Jake\.</div>','<div class="h" style="top:389px;left:29px;font-size:34px;line-height:42px;letter-spacing:0">네, 재현 님이에요.</div>')
sub(r'<div class="p" style="top:479px;color:#9b9388">I checked twice.*?388 times\.</div>','<div class="p" style="top:479px;color:#9b9388">다은은 388번 다 자기 탓인 줄 알았어요. 그래도<br>제 발로 물어보러 온 건 칭찬할게요.</div>')
rep("$('n2').textContent=f<437?1:f<440?2:f<443?3:4","$('n2').textContent=f<435?1:f<440?2:f<443?3:4")
rep("n.style.display=f>=493?'block':'none';n.style.transform=`rotate(-1.800deg) scale(${kf(f,[[493,1.16],[496,1.03],[498,1]])})`","n.style.display=f>=491?'block':'none';n.style.transform=`rotate(-1.800deg) scale(${kf(f,[[491,1.16],[494,1.03],[496,1]])})`")
rep("dash($('tc'),(f-566)/11);$('y1').style.width=258*cl((f-574)/10,0,1)+'px'","dash($('tc'),(f-564)/10);$('y1').style.width=260*cl((f-575)/6,0,1)+'px'")
kakao("다은 ❤️","메시지 187,412개, 범인은 한 명","Ollie의 리포트","","너구리 그만 보낼게",[[616,'ㄴ'],[620,'너'],[623,'너ㄱ'],[626,'너구'],[629,'너구ㄹ'],[632,'너구리'],[638,'너구리 ㄱ'],[642,'너구리 그'],[645,'너구리 금'],[648,'너구리 그마'],[652,'너구리 그만'],[655,'너구리 그만 ㅂ'],[658,'너구리 그만 보'],[661,'너구리 그만 본'],[664,'너구리 그만 보내'],[668,'너구리 그만 보낼'],[671,'너구리 그만 보낼ㄱ'],[674,'너구리 그만 보낼게']],687,photo_pos="30% 22%")
endscreen()
