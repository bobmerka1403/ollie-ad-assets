exec(open(__import__('os').path.dirname(sys.argv[2])+'/kakao.py',encoding='utf8').read())
MAN=('girlfriend' in src)   # v29 = nr 7 (man vertelt), v28 = nr 8 (vrouw vertelt)
other='가영' if MAN else '현수'
base=[['','5분 남았다며'],['B','4분 지났는데'],['','내 체감은 5분이야'],['B','응'],['','‘응’?'],['B','왜'],['','‘왜’??'],['B','나 설거지했어'],['','컵 하나 씻었더라'],['B','오늘 원피스 자꾸 생각나 🔥'],['','...'],['B','근데 음쓰 버렸어?']]
L=[[('' if n else 'B') if MAN else n,t] for n,t in base]
HI=['‘응’?','오늘 원피스 자꾸 생각나 🔥','4분 지났는데']+(['‘왜’??'] if MAN else ['근데 음쓰 버렸어?'])
sub(r"MS\.push\(\[d,Y,n\?35\.5:24\.5,HI\.includes\(t\)\]\)","MS.push([d,Y,n?35.5:24.5,HI.includes(t)])")
sub(r"const PER=486;","const PER=L.reduce((a,[n])=>a+(n?46:35),0);") if "const PER=486;" in src else None
chat("내 사생활, 내 존엄성,<br>%s의 신뢰를<br>우리 관계 분석 6장이랑<br>맞바꾼 나"%('여친' if MAN else '남친'),"Kakaotalk_Chat_%s 💗.txt"%other,other,L,HI,
["메시지 118,340개 읽는 중...","가영 파악 중...","현수 파악 중...","사건 1/1,581...","사건 2, 설거지...","사건 3, 또 설거지...","깻잎이 왜 나와...?","깻잎만 9일째...","승자 찾는 중...","승자 없네...","달달한 카톡 발견...","음쓰가 왜 나와...?","“응” 감정 중...","“응?” 감정 중...","증인 부르는 중...","판결 나왔어요...","전원 기립..."])
R=[[197,0],[200,2126],[204,36495],[205,44489],[210,80935],[215,111620],[220,136721],[225,156438],[230,171010],[235,180728],[240,185982],[243,187231],[244,187376],[245,187412]]
sub(r"fmt\(kf\(f,\[\[197,0\].*?\]\]\)\)","fmt(kf(f,"+json.dumps([[a,round(b*118340/187412)] for a,b in R])+"))")
NUM='font-size:66px;line-height:72px;font-weight:900;letter-spacing:.5px;color:#111'
page(0,f'''<div class="h" style="top:90px"><svg width="27" height="25" viewBox="0 0 27 25" style="vertical-align:-3px;margin-right:4px"><path d="M13.500 2v19M7 22h13M4 6h19M4 6l-3.200 8a3.300 3.300 0 0 0 6.400 0zM23 6l-3.200 8a3.300 3.300 0 0 0 6.400 0z" fill="none" stroke="#8c8377" stroke-width="1.500" stroke-linejoin="round" stroke-linecap="round"/></svg>현수 vs. 가영</div><div class="lab" style="left:24px;top:137px">싸운 횟수</div>
<div class="a" id="n61" style="left:22px;top:157px;{NUM}">0</div><div class="a" id="bb" style="left:24px;top:228px;height:18px;border-radius:3px;background:#111"></div>
<div id="yn"><div class="lab" style="left:24px;top:264px">이긴 사람</div><div class="a" style="left:22px;top:285px;{NUM}">0</div><div class="a" style="left:24px;top:352px;width:5px;height:20px;border-radius:2px;background:#f5d90a"></div></div>
<div class="p" style="top:400px">제가 읽은 카톡 중에 재판이 제일 많은<br>커플이에요. 깻잎 한 장으로 9일을 싸웠는데<br>무승부였어요.</div>''')
CH='height:28px;border-radius:6px;background:#e9e4da;font-size:14.2px;line-height:27px;padding:0 9px;color:#3a352e;white-space:nowrap;letter-spacing:-.5px'
YC='height:28px;font-size:17.5px;font-weight:900;line-height:27px;padding:0 5px;letter-spacing:-.2px;white-space:nowrap;color:#111'
page(1,f'''<div class="h" style="top:90px">뒤끝 없다는 가영</div>
<div class="a" id="b1" style="left:24px;top:137px;width:298px;height:61px;border-radius:14px;background:#e9e4da;font-size:28px;line-height:39px;padding:11px 19px;letter-spacing:-.6px;color:#2a2621;transform-origin:0 0;white-space:nowrap">나 뒤끝 없는 거 알지?</div>
<div class="a y" id="co" style="left:24px;top:208px;width:270px;height:68px;transform-origin:30% 50%"><div class="h" style="left:12px;top:12px;font-size:45px;line-height:46px;letter-spacing:0">민원 214건.</div></div>
<div id="r1"><div class="a" style="left:24px;top:288px;{CH}">숨을 왜 그렇게 쉬어?</div><div class="a y" style="left:176px;top:288px;{YC}">접수 완료</div></div><div id="r2"><div class="a" style="left:24px;top:327px;{CH}">재작년에도 그랬잖아</div><div class="a y" style="left:176px;top:327px;{YC}">재심 청구</div></div>
<div class="p" style="top:377px">“나 뒤끝 없어”는 31번 나왔어요. 31번 다, 바로<br>다음 카톡이 재작년 얘기였어요.</div>''')
hs,gs=('right:24px','left:24px') if MAN else ('left:24px','right:24px')
ho,go=('100% 50%','0 0') if MAN else ('0 50%','100% 0')
hc,gc=('#fee500','#e9e4da') if MAN else ('#e9e4da','#fee500')
G=f'height:46px;border-radius:12px;background:{hc};font-size:21.5px;line-height:45px;padding:0 14px;color:#2a2621;white-space:nowrap;letter-spacing:-.5px;transform-origin:{ho}'
page(2,f'''<div class="lab" style="{hs};top:94px;font-size:14.5px">현수, 토요일 밤</div>
<div class="a" id="g1" style="{hs};top:124px;{G}">오늘 원피스 자꾸 생각나 🔥</div>
<div class="a" id="g2" style="{hs};top:181px;{G}">근데 음쓰 버렸어?</div>
<div id="bl"><div class="lab" style="{gs};top:240px;font-size:14.5px">가영</div>
<div class="a" id="b1" style="{'left:24px' if MAN else 'left:36px'};top:269px;width:300px;height:104px;border-radius:13px;background:{gc};font-size:30px;line-height:39.5px;padding:11px 20px;letter-spacing:-.6px;color:#2a2621;transform-origin:{go};white-space:nowrap">설레게 해놓고<br>음쓰를 물어봐??</div></div>
<div class="a" id="gu" style="left:188px;top:381px;width:146px;height:46px;border:3.5px solid #d8232f;border-radius:6px;background:#fff;color:#d8232f;font-size:25px;font-weight:900;line-height:38px;text-align:center;letter-spacing:-.3px;transform-origin:50% 50%;box-shadow:0 2px 6px rgba(0,0,0,.18);white-space:nowrap">현수 유죄</div>
<div class="p" style="top:460px">음쓰는 그대로 있고, 원피스는 옷장에 들어갔어요.<br>생존자는 없어요.</div>''')
sub(r'<ellipse id="tc"[^>]*/>','<ellipse id="tc" cx="52" cy="112" rx="45" ry="82" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(4 52 112)"/>')
sub(r'<div class="a y" id="y1" style="left:24px;top:383px;height:36px"></div><div class="a y" id="y2" style="left:24px;top:420px;height:36px"></div>','<div class="a y" id="y1" style="left:24px;top:382px;height:31px"></div><div class="a y" id="y2" style="left:24px;top:416px;height:31px"></div>')
sub(r'<div class="h" style="top:384px;left:28px;font-size:35px;line-height:37px;-webkit-text-stroke:1px #1d1a17">Nobody else would<br>take either of you\.</div>','<div class="h" style="top:380px;left:27px;font-size:29px;line-height:34.5px;letter-spacing:-.4px">제발 둘이 결혼해요.<br>남들은 못 버텨요.</div>')
sub(r'<div class="p" style="top:483px;color:#9b9388">Exhibit A.*?appeal\.</div>','<div class="p" style="top:479px;color:#9b9388">둘 다 전생에 나라를 구했대요. 근데 서로<br>적국이었나 봐요.</div>')
sub(r"\$\('y1'\)\.style\.width=276\*","$('y1').style.width=238*");sub(r"\$\('y2'\)\.style\.width=270\*","$('y2').style.width=212*")
if MAN: kakao("가영 💗","현수 &amp; 가영: 1,581전 1,581무","Ollie의 리포트","","화내지 말고 봐",[[616,'ㅎ'],[620,'화'],[624,'화ㄴ'],[630,'화내'],[634,'화낻'],[638,'화내지'],[645,'화내지 ㅁ'],[648,'화내지 마'],[652,'화내지 말'],[655,'화내지 맑'],[659,'화내지 말고'],[666,'화내지 말고 ㅂ'],[670,'화내지 말고 보'],[674,'화내지 말고 봐']],687,photo_pos="50% 25%")
else: kakao("현수 💗","현수 &amp; 가영: 1,581전 1,581무","Ollie의 리포트","","나 뒤끝 없는 거 알지",[[616,'ㄴ'],[619,'나'],[623,'나 ㄷ'],[626,'나 뒤'],[629,'나 뒤ㄲ'],[632,'나 뒤끄'],[635,'나 뒤끝'],[639,'나 뒤끝 ㅇ'],[642,'나 뒤끝 어'],[645,'나 뒤끝 없'],[649,'나 뒤끝 없ㄴ'],[652,'나 뒤끝 없느'],[655,'나 뒤끝 없는'],[658,'나 뒤끝 없는 ㄱ'],[661,'나 뒤끝 없는 거'],[665,'나 뒤끝 없는 거 ㅇ'],[667,'나 뒤끝 없는 거 아'],[669,'나 뒤끝 없는 거 알'],[672,'나 뒤끝 없는 거 알ㅈ'],[675,'나 뒤끝 없는 거 알지']],687,photo_pos="50% 25%")
endscreen()
