import json,re
def sub(pat,new,flags=re.S):
    global src
    assert re.search(pat,src,flags),pat[:50]
    src=re.sub(pat,lambda m:new,src,count=1,flags=flags)
rep("Drop your conversation here","여기에 카톡을 올려 주세요")
rep("or click to upload","또는 눌러서 올리기")
rep("'Uploading…':'Checking messages…'","'올리는 중...':'메시지 확인 중...'")
rep("</svg> Strong signal","</svg> 신호 강함")
rep("Continue →","계속 →")
rep("Your report is ready","리포트가 완성됐어요")
rep("Read the report →","리포트 읽기 →")
rep("<em>Page ${n} of 6</em>","<em>${n} / 6</em>")
sc=[x for x in json.load(open('/tmp/kr/sc5.json')) if x[1]]
sub(r"const SC=\[.*?\];","const SC="+json.dumps(sc,separators=(',',':'))+";")
rep("font-size:19.6px;letter-spacing:-.9px;line-height:26.4px","font-size:21px;letter-spacing:-.95px;line-height:26.4px")
rep("top:15px;text-align:center;font-size:20.5px;font-weight:700;letter-spacing:-.9px","top:13px;text-align:center;font-size:23.4px;font-weight:700;letter-spacing:-1px")
rep("top:115px;text-align:center;color:#fff;font-size:25px;font-weight:700;letter-spacing:-.5px","top:112px;text-align:center;color:#fff;font-size:28px;font-weight:700;letter-spacing:-1.1px")
rep("left:86px;top:164px;width:188px;height:42px","left:108px;top:164px;width:144px;height:42px")
if "[200,468]" in src: sub(r"\[\[197,0\],\[200,468\].*?\[245,41206\]\]","[[197,0],[200,468],[204,8024],[205,9782],[210,17795],[215,24542],[220,30061],[225,34396],[230,37600],[235,39736],[240,40892],[243,41166],[244,41198],[245,41206]]")
def endscreen():
    sub(r'top:204px;font-size:29\.5px;line-height:38\.5px;letter-spacing:-1px">Every chat<br>hides a story\.</div>','top:201px;font-size:33.5px;line-height:39px;letter-spacing:-1.2px">사연 없는<br>카톡방은 없다.</div>')
    sub(r'top:299px;font-size:27\.5px;line-height:38px;color:#ffe033;letter-spacing:-\.9px">Investigate yours\.</div>','top:298px;font-size:33.5px;line-height:39px;color:#ffe033;letter-spacing:-1.1px">내 카톡 수사 의뢰하기</div>')
    rep('<rect width="30" height="30" rx="7" fill="#35d366"/><path d="M15 7.500c4.400 0 7.800 3 7.800 6.900s-3.400 6.900-7.800 6.900c-1 0-2-.2-2.900-.5L8 22.500l1.100-3.300c-1.200-1.300-1.900-2.900-1.900-4.800 0-3.900 3.400-6.900 7.800-6.900z" fill="#fff"/>','<rect width="30" height="30" rx="7" fill="#fbe300"/><path d="M15 7.500c4.400 0 7.800 3 7.800 6.900s-3.400 6.900-7.800 6.900c-1 0-2-.2-2.900-.5L8 22.500l1.100-3.300c-1.200-1.300-1.900-2.900-1.900-4.800 0-3.900 3.400-6.900 7.800-6.900z" fill="#3a2a25"/>')
    rep("top:413px;font-weight:400;font-size:13.4px;color:#e4e4e4;letter-spacing:.1px","top:411px;font-weight:400;font-size:15.6px;color:#e4e4e4;letter-spacing:.1px")
def chat(hook,fname,name,L,HI,ST):
    global src
    sub(r'<div id="hook">.*?</div>','<div id="hook">'+hook+'</div>')
    sub(r'<div class="lb">.*?</div>','<div class="lb">'+fname+'</div>')
    sub(r"const L=\[.*?\]\];","const L=%s;"%(json.dumps(L,ensure_ascii=False)))
    sub(r"const HI=\[.*?\];","const HI="+json.dumps(HI,ensure_ascii=False)+";")
    sub(r"<small>[^<]*</small>","<small>"+name+"</small>")
    fr=[313,341,345,349,353,357,361,365,368,372,376,380,384,388,392,396,400]
    assert len(ST)==17
    sub(r"const ST=\[.*?\]\];","const ST="+json.dumps([[a,b] for a,b in zip(fr,ST)],ensure_ascii=False)+";")
def page(k,html):
    global src
    starts=[m.start() for m in re.finditer(r"\[\d{3},HD\(\d\)\+`",src)]
    i=starts[k];j=src.index("`]",i)
    head=re.match(r"\[\d{3},HD\(\d\)\+`",src[i:]).group(0)
    src=src[:i]+head+html+src[j:]

rep("for(const[d,y,h,k]of MS){const c=y-o+h/2;d.classList.toggle('hi',k&&c>-30&&c<220&&Math.abs(sy-c)<h/2+7)}",
 "const oo=F=>PER+(F<=340?-5+(F-313)*3.67:101.5+(F-341)*16.556);for(const[d,y,h,k]of MS){const hit=F=>{const c=y-oo(F)+h/2,s=kf(F,SC)-216;return c>-30&&c<220&&Math.abs(s-c)<h/2+15};d.classList.toggle('hi',!!k&&hit(f))}")
# bestand valt in het vak: baan en tijden gemeten op Brandons KR-versie (gelijk in nr 5 en 6)
sub(r"const fx=kf\(f,\[\[133,372\].*?\]\]\),fy=kf\(f,\[\[133,395\].*?\]\]\)-216;","const fx=kf(f,[[134,346],[138,313],[142,281],[146,245],[150,222],[155,206],[160,201],[168,200],[170,197]]),fy=kf(f,[[134,446],[138,417],[142,391],[146,371],[150,358],[155,350],[160,346],[168,345],[170,345]])-216;")
sub(r"const fs=kf\(f,\[\[133,1\],\[160,1\],\[166,\.6\],\[172,\.18\]\]\),fo=kf\(f,\[\[166,1\],\[173,\.25\],\[175,0\]\]\);const dr=f<175;","const fs=kf(f,[[168,1],[169,.9],[170,.73],[171,.3]]),fo=kf(f,[[169,1],[170,.8],[171,0]]);const dr=f<171;")
rep("F.style.display=dr&&f>=133?'block':'none'","F.style.display=dr&&f>=134?'block':'none'")
rep("const over=f>=152;","const over=f>=155;")
rep("if(f>=152&&f<164){$('bx1').style.display='block';$('bx1').style.opacity=kf(f,[[152,1],[164,0]])}","if(f>=155&&f<166){$('bx1').style.display='block';$('bx1').style.opacity=kf(f,[[155,1],[166,0]])}")
rep("$('bx1').style.display=f<152?'block':'none'","$('bx1').style.display=f<155?'block':'none'")
rep("kf(f,[[175,203],[185,300],","kf(f,[[171,210],[175,203],[185,300],");rep("kf(f,[[175,372],[185,407],","kf(f,[[171,353],[175,372],[185,407],")
rep("$('cur').style.display=f>=133?","$('cur').style.display=f>=134?")
rep("$('bx2').style.display=f>=176&&f<197?'block':'none'","$('bx2').style.display=f>=172&&f<197?'block':'none'")
sub(r"\$\('num'\)\.style\.fontSize=\(big\?\d+:\d+\)\+'px';\$\('num'\)\.style\.top=\(big\?38:48\)\+'px'","$('num').style.fontSize=NUMF+'px';$('num').style.top='35px'")
rep("const fmt=","const NUMF=60;const fmt=")
rep('<svg width="${big?38:31}" height="${big?38:31}" viewBox="0 0 24 24" style="vertical-align:${big?-5:-4}px">','<svg width="41" height="41" viewBox="0 0 24 24" style="vertical-align:-5px">')

# scroll van de lader zoals gemeten op Brandons KR-versies (nr 5 en 6 gelijk): 3,67 px per frame tot 340, daarna 16,56
rep("const o=PER-6+(f<=340?(f-313)*4:27*4-32+(f-340)*17);","const o=PER+(f<=340?-5+(f-313)*3.67:101.5+(f-341)*16.556);")
if "const ez=t=>1-Math.pow(1-cl(t,0,1),2.2);" in src: rep("const ez=t=>1-Math.pow(1-cl(t,0,1),2.2);","const ez=t=>1-Math.pow(1-cl(t,0,1),2.8);")
