# Alle tekst en pagina-opbouw per video, letterlijk uit Brandons HK-versies (merk en 加密->私人 aangepast)
K='HK/foto/'
em=lambda e,z,m=.12:f'<span style="font-size:{z}px;margin-left:-{m}em">{e}</span>' # emoji zo groot en zo dicht op de tekst als in het origineel
OP='Ollie 嘅報告';RUST=['我','你','唔']
def wa(naam,av,titel,msg,bw,ty,sg,sent,tick1,tick2,uit,pos):
    return dict(name=naam,av=f'url({av}) center/cover',title=titel,sub=OP,phpos=pos,msg=msg,bw=bw,cur=609,ty=[[a,t,'',0] for a,t in ty],sg=dict(sg,**{'':RUST}),press=sent-5,sent=sent,
      scroll=[[sent-1,0],[sent,3],[sent+1,10],[sent+2,18],[sent+3,25],[sent+4,31],[sent+5,35],[sent+6,38],[sent+7,40],[sent+8,41]],tick1=tick1,tick2=tick2,curoff=uit,keys=dict(space='空格',ret='換行'))
UIT=[[657,672],[689,704],[721,744]]
SITU='拎自己嘅私隱、尊嚴，<br>仲有曖昧對象對我嘅信任，<br>去換佢8個月<br>忽冷忽熱嘅翻譯'
def tox(w):return f'將同{w}朋友嘅187,412條<br>私人訊息 export 晒出嚟，<br>就係為咗聽 AI 講<br>我先係 toxic 嗰個'
def v3():
    q='你係咪嬲緊我';g='早唞 ❤️'
    B=lambda i,y:bub(i,'早唞<span style="font-size:23px;margin-left:5px">❤️</span>',24,y,114.6,50.6,25.6,None,17,13)
    return dict(n=187412,foto={K+'zwijn.jpg':'couple.jpg',K+'av_cherry.jpg':'av.jpg'},kleur='#45c99a',wie='Cherry',bestand='WhatsApp Chat - Cherry ❤️.zip',hook=tox('女'),
    chat=[['T',q],['','冇呀'],['T','真㗎？'],['','係'],['T','唔使傾 你返到屋企話我知就得'],['','睇吓呢隻野豬 😂'],['T','一隻野豬，Jason。'],['T','煲咗湯放咗喺你門口'],['','k 唔該'],['T',g],['T',g],['T',q]],
    hi=['真㗎？','唔使傾 你返到屋企話我知就得','一隻野豬，Jason。',g,q],
    st=['睇緊 187,412 條訊息','認識吓 Cherry','數「你係咪嬲緊我」','仲數緊','認識吓 Jason','睇凌晨2點嗰篇長文','睇 Jason 點覆','就覆咗咁多','睇吓隻野豬','搵嗰煲湯','數早唞','數 Jason 嘅早唞','搵 toxic 嗰個','睇吓邊個已讀不回 Cherry','再 check','check 多次','Sorry 呀，Jason'],
    pag=[(1,teller('「你係咪嬲緊我？」','Cherry 問咗幾多次','你問咗幾多次',4,'Jason，佢喺牙醫度都問過。睇戲睇到一半問<br>過兩次，套戲係你哋一齊睇緊嗰套。你答咗<br>388次「冇呀」，一次都冇問過佢點解咁問。',7)),
     (3,h('你唔再講早唞。<br>佢仲講緊。',92)+B('g1',169)+B('g2',228.8)+B('g3',288.5)+geel('co','連續47晚。',24,345,187,47.5,33,8.5)+p('第31晚，佢加咗個問號。你嗰陣係在線。',425.2)),
     (4,h('凌晨2點，<br>佢打咗212個字。',92)+bub('b1','我知好夜 我唔係想嘈 只係覺得我哋唔ok<br>嘅時候 好似得我一個留意到。好似今日<br>我問你星期日點 你send咗隻野豬俾我。<br>我好鍾意隻野豬。但我想講星期日 我唔使<br>你解決 我只係想知你係咪同我一齊面對…',24,169.3,300,91,13.55,16.15,8.6,8)+'<div id="bl">'+lab('你，朝早 11:40',281.2,24,True)+bub('b2','sor 瞓着咗 遲啲傾？',105.5,300,230.5,45.5,22.7,None,14.5,13,True)+'</div>'+p('你冇瞓着。隻野豬你轉咗俾另外4個人。',377)),
     (6,foto(CIRK[3],'係你，Jason。','我 check 咗兩次，因為佢叫我 check。佢以<br>為係佢。佢已經咁以為咗388次。'))],
    rp=[tel(388,419,434,"$('n2').textContent=f<436?1:f<439?2:f<443?3:4"),pop('g1',470)+pop('g2',477)+pop('g3',485)+gl('co',492,-1.8),
        pop('b1',515)+"$('bl').style.display=f>=528?'block':'none';"+pop('b2',528,.6),slot()],
    wa=wa('Cherry ❤️','av.jpg','Jason &amp; Cherry：187,412 條訊息，一<br>個 toxic 嘅人','你講得啱',145,[[616,'你'],[619,'你講'],[621,'你講得'],[626,'你講得啱']],
      {'你':['“你”','你講得啱','你哋'],'你講':['“你講”','你講得啱','你講咩'],'你講得':['“你講得”','你講得啱','你講得好'],'你講得啱':['“你講得啱”','你講得啱','你講得啱㗎']},645,651,672,[[661,676],[693,708],[725,744]],'50% 30%'))
def v4():
    a='冇嘢';b='咁就好？？？';c='你鍾意啦'
    return dict(n=187412,foto={'KR/KR_4_im-fine/src/couple.jpg':'couple.jpg',K+'av_ivan.jpg':'av.jpg'},kleur='#6ea4ee',wie='Ivan',bestand='WhatsApp Chat - Ivan 🐻.zip',hook=tox('男'),
    chat=[['T','我哋冇事吖嘛？'],['',a],['T','咁就好！'],['',b],['T','星期五我同班兄弟出去得唔得'],['',c],['T','多謝 bb！！'],['','嘩'],['T','我做錯咗乜'],['','你唔知我唔會講'],['T','sor 😭'],['','Jessica 係邊個'],['T','我家姐']],
    hi=[a,b,c,'嘩','你唔知我唔會講','Jessica 係邊個'],
    st=['睇緊 187,412 條訊息','認識吓 Ivan','解讀「冇嘢」','佢有嘢','解讀「你鍾意啦」','Ivan，千祈唔好真係去','改秘密測驗','搵 Jessica','係佢家姐','認識吓 Mandy','睇 Ivan 啲道歉','成91個','搵佢做錯咗乜','佢冇做過','搵 toxic 嗰個','再 check','Sorry 呀，Mandy'],
    pag=[(1,teller('「冇嘢」','你講過幾多次','真係冇嘢幾多次',2,'其中一次你仲喺麻醉中，Mandy。我都計埋，<br>因為你睇落好開心。',7)),
     (2,h('Ivan 唔知<br>自己考緊嘅試',92)+''.join(f'<div class="a" style="left:24px;top:{169+74*i}px;width:312px;height:65px;border-radius:9px;background:#fff;border:1px solid #ddd5c8;font-size:19.2px;font-weight:600;line-height:63px;padding-left:14px;white-space:nowrap">{t}</div><div class="a" id="F{i+1}" style="left:271px;width:60px;text-align:center;top:{171+74*i}px;font-size:58px;line-height:62px;font-weight:900;color:#d5123a">F</div>' for i,t in enumerate(['「你鍾意啦」','「我唔肚餓」','「今年唔使送禮物」']))+p('佢真係冇送禮物。你白紙黑字講過，仲加咗個<br>笑臉。由12月起，佢就為嗰個笑臉埋緊單。',413.7)),
     (4,h('Ivan 最新嘅道歉')+bub('b1','我喺你個夢入面<br>做咗啲嘢，對唔住',24,137,300,87.5,27.6,33.3,18)+geel('co','你嬲咗2日。',24,230.5,170,39.5,29,7)+p('佢問自己做錯咗乜。你話「你自己知」。佢唔<br>知。係一個夢嚟，佢都照樣買花。',303)),
     (6,foto((92,120,50,64,6),'係你，Mandy。','我以你律師嘅身份睇晒。我想轉投對面。'))],
    rp=[tel(412,419,434,"$('n2').textContent=f<435?0:f<440?1:2"),"[[1,474],[2,484],[3,493]].forEach(([i,a])=>{const e=$('F'+i);e.style.display=f>=a?'block':'none';e.style.transform=`rotate(-7deg) scale(${kf(f,[[a,1.95],[a+1,1.25],[a+2,1.02],[a+4,1]])})`})",
        pop('b1',515)+gl('co',529,-1.5),slot()],
    wa=wa('Ivan 🐻','av.jpg','Mandy &amp; Ivan：187,412 條訊息，一個<br>toxic 嘅人','冇嘢。',129,[[616,'冇'],[619,'冇嘢'],[621,'冇嘢。']],{'冇':['冇嘢','冇事',''],'冇嘢':['冇嘢','冇嘢呀',''],'冇嘢。':['冇嘢','','']},640,646,667,UIT,'50% 40%'))
def v5():
    a='我屋企人成個 weekend 去咗旅行 👀';c='正喎，成個雪櫃都係你嘅 😂'
    return dict(n=41206,foto={'KR/KR_5_fridge-space/src/couple.jpg':'couple.jpg'},kleur='#ee6fae',wie='Yoyo',bestand='WhatsApp Chat - Yoyo 🎸.zip',hook=SITU,
    chat=[['T',a],['',c],['T','…係呀'],['T','我夢見你'],['','我又係隻狗？'],['T','唔係呀 Marco'],['T','呢度好凍'],['','著多件衫啦'],['T','你做人男朋友應該幾好'],['','哈哈 多謝，做邊個嘅？'],['T','早唞 Marco。']],
    hi=[a,'我夢見你','呢度好凍','你做人男朋友應該幾好','早唞 Marco。'],
    st=['睇緊 41,206 條訊息','認識吓 Yoyo','標記夜晚11點嘅訊息','解讀 👀','即係叫你過嚟','睇 Marco 點覆','雪櫃位？','認識吓 Marco','大鑊，Marco','解讀「呢度好凍」','佢叫人著多件衫','數訊號','數佢見到幾多個','仲係0','睇吓 Marco 有冇事','再 check，好嚴重','Sorry 呀，Marco'],
    pag=[(1,h('Yoyo，翻譯')+lab('夜晚 11:48',148.6)+bub('b1','我屋企人成個<br><span style="letter-spacing:-.045em">weekend</span> 去咗旅行 '+em('👀',24),24,167.7,300,87.5,27.6,33.3,17.5)+geel('co','「過嚟啦。」',24,260.5,252,56,39,10)+paar('c1','呢度好凍','「攬我。」',327.6)+paar('c2','我夢見你','「問我。」',367)+p('Marco，冇人會為咗「屋企多咗位」send<br>👀。佢唔係同你講佢屋企人去咗邊。',428.8)),
     (2,h('你嘅回覆，Marco')+bub('b2',c[:-1]+em('😂',19.5),42,137,294,42.5,21.4,None,14.5,12,True)+stempel('錯過訊號',157.5,243.7,146,50,28.6)+'<div id="ty">'+lab('Yoyo 正在輸入…',327)+'</div><div id="ts">'+lab('Yoyo 停咗輸入。',358)+'</div>'+p('佢打咗4分鐘字，send 咗句「…係呀」。我睇<br>過啲離婚案都冇咁絕望。',399.4)),
     (4,teller('8個月嘅訊號','Yoyo 發出','你留意到',0,'佢話你做男朋友應該幾好。你問「做邊個<br>嘅？」。我睇到呢度要停一停。',5)),
     (6,foto(CIRK[5],'佢唔難明。<br>係你反應慢。','佢用咗呢張相做 wallpaper。你俾咗個 👍。'))],
    rp=[pop('b1',421)+gl('co',432,-1.6)+fade('c1',443)+fade('c2',448),pop('b2',468)+stamp(477,-9)+fade('ty',490)+fade('ts',500),tel(61,513,528),slot()])
def v1(nr=1):
    a='我想專心搞好自己先';bv=[62,58,49,12,7,4,2,1];mn=['8月','9月','10月','11月','12月','1月','2月','3月']
    bars=''.join(f'<div class="bar" id="b{i}" style="left:{24+39.6*i:.1f}px;bottom:275px;width:33.6px;{"background:#f5d90a" if i==7 else ""}"></div><div class="bv" style="left:{24+39.6*i:.1f}px;width:33.6px;top:{365-max(4,v*2.155)-22:.1f}px;font-size:14.6px;line-height:20px">{v}</div><div class="bm" style="left:{20+39.6*i:.1f}px;width:41.6px;top:369px;font-size:13px;line-height:19px">{mn[i]}</div>' for i,v in enumerate(bv))
    cal=lambda x,m,d:f'<div class="cal" style="left:{x}px;top:165.700px;width:149.500px"><u>{m}</u><s>{d}</s></div>'
    return dict(n=96214,foto={K+'veer.jpg':'couple.jpg'},kleur='#74c7ea',wie='Kelvin',bestand='WhatsApp Chat - Kelvin 🚫.zip',
    hook='拎自己嘅私隱、尊嚴，<br>仲有扮咗2年已經放低咗佢，<br>去換一份6頁報告，<br>拆解我哋點解會散',
    chat=[['T','見到呢個諗起你'],['','我哋分咗手㗎 Kelvin'],['T','哈哈 都係'],['','點解會散'],['T',a],['','ok'],['T','你值得更好嘅'],['','好過乜嘢'],['T','哈哈'],['','我好好呀 btw'],['T','生日快樂 🎂'],['','我生日係星期二'],['T','哈哈 sor'],['','我已經放低咗']],
    hi=['見到呢個諗起你',a,'你值得更好嘅','哈哈','生日快樂 🎂','哈哈 sor'],
    st=['睇緊 96,214 條訊息','認識吓 Kelvin','搵你哋散嗰日','重睇3月','唔係3月','睇吓11月','係11月','翻譯「哈哈」','數「哈哈」','認識吓 Tiffany','搵個了斷','仲搵緊個了斷','睇凌晨3點嘅草稿','打開生日訊息','數邊個已讀不回邊個','再核對證據','Sorry 呀，Tiffany'],
    pag=[(1,h('你哋散嗰日')+lab('你以為',148.6)+lab('其實係',148.6,186.3)+cal(24,'3月',14)+cal(186.3,'11月',2)+'<svg class="a" style="left:24px;top:165.700px" width="150" height="186"><path id="x1" d="M13 27L139 151" stroke="#e2162f" stroke-width="7.500" stroke-linecap="round" fill="none"/><path id="x2" d="M139 27L13 151" stroke="#e2162f" stroke-width="7.500" stroke-linecap="round" fill="none"/></svg><svg class="a" style="left:186.300px;top:165.700px;overflow:visible" width="150" height="186"><path id="cc" d="M74.500 57a69.500 53 0 1 1 -.1 0" stroke-linecap="round" stroke="#f5d90a" stroke-width="5" fill="none" transform="rotate(-4 74.500 110)"/></svg>'+p('Tiffany，你以為係3月喺佢架車度散。其實係<br>11月，嗰晚佢開始用「哈哈」覆你啲長文。佢<br>只係唔記得話你知。',382.9)),
     (2,h('佢走得好慢。<br>仲好有禮貌。',92)+lab('Kelvin 每條訊息幾多個字',180.7)+bars+'<div class="chip" id="hh" style="left:287px;top:296.500px;width:51px;height:40px;line-height:44px;font-size:12.5px;border-radius:9px 9px 9px 3px;padding:0;text-align:center;letter-spacing:0;color:#8c8377">哈哈</div>'+p('冇人會一個字一個字咁閂門。佢就係。到<br>2月，你已經係同佢隻手指公拍緊拖。',417.9)),
     (4,h('Kelvin，翻譯')+bub('b1',a,24,137,285,54,27.8,None,17.5,13)+geel('nw','「冇你份。」',24,196,265,59,40,11)+paar('t1','你值得更好嘅','「我搵到更好嘅。」',266.3)+paar('t2','你最近 ok 嘛','「我好悶。」',305.7)+p('分手之後，佢 send 咗9次「見到呢個諗起你」<br>俾你。Tiffany，佢冇專注自己。',367.5)),
     (6,foto(CIRK[1],'你放低咗佢：<br>0日。','「我已經放低咗」你打咗41次。然後凌晨1點<br>將佢上載俾我，確認吓。'))],
    rp=["dash($('x1'),(f-429.2)/6);dash($('x2'),(f-434.2)/5);dash($('cc'),(f-446)/6.6)","[62,58,49,12,7,4,2,1].forEach((v,i)=>{$('b'+i).style.height=Math.max(4,v*2.155)*cl((f-468-i*2.9)/3,0,1)+'px'});"+pop('hh',493,.7),pop('b1',515)+gl('nw',526,-1.7)+fade('t1',537)+fade('t2',542),slot()])
def v6():
    a='一定要去大阪 😍'
    chip2=lambda i,x,yy,yt:f'<div id="{i}"><div class="chip" style="top:{yy}px;height:36.500px;line-height:36.500px;font-size:15.300px;padding:0 12px;letter-spacing:0;border-radius:12px 12px 12px 3px">{x}</div><div class="yc y" id="d{i[1]}" data-vast="1" style="left:200px;width:126px;top:{yy+.6}px;height:38px;line-height:38px;font-size:18.600px;padding:0 6px;letter-spacing:0">{yt}</div></div>'
    vak=lambda x,l,v:f'<div class="a" style="left:{x}px;top:158px;font-size:9.800px;color:#8c8377;white-space:nowrap">{l}</div><div class="a" style="left:{x}px;top:173.500px;font-size:15.300px;font-weight:700;white-space:nowrap">{v}</div>'
    import math
    W=lambda s:'M'+' L'.join(f'{x:.1f} {76-s*59*math.cos((x-24)/77.5*math.pi):.1f}' for x in range(24,331,2))
    return dict(n=41206,foto={'KR/KR_6_soon/src/couple.jpg':'couple.jpg','KR/KR_6_soon/src/her.jpg':'her.jpg','KR/KR_6_soon/src/him.jpg':'him.jpg'},kleur='#a58cec',wie='Ryan',bestand='WhatsApp Chat - Ryan 🙃.zip',hook=SITU,
    chat=[['T','掛住你'],['','而家凌晨2:14呀 Ryan'],['T','我知'],['','咁大阪仲去唔去？'],['T',a],['','幾時'],['T','遲啲！！'],['','我覺得我需要啲空間'],['T','等等 今晚見唔見到你'],['','ok'],['T','其實今個禮拜好忙 下個禮拜？'],['','好'],['T','你真係同其他人唔同'],['','點唔同'],['T','哈哈']],
    hi=['掛住你',a,'遲啲！！','等等 今晚見唔見到你','其實今個禮拜好忙 下個禮拜？','你真係同其他人唔同','哈哈'],
    st=['睇緊 41,206 條訊息','認識吓 Ryan','標記凌晨2點嘅訊息','解讀「不如」','數「睇吓先」','認識吓 Hailey','睇字裏行間','搵大阪','仲搵緊大阪','睇穿個 pattern','追劇情轉折','睇吓邊個已讀不回邊個','評分 emoji','翻譯「哈哈」','翻譯「遲啲」','再核對證據','Sorry 呀，Hailey'],
    pag=[(1,h('Ryan，翻譯')+lab('凌晨 2:14',152,27,False,12)+bub('b1','掛住你',24,160.7,166,80,40.3,None,22,18)+geel('co','「未瞓。」',24,239,268,70,48.5,13)+chip2('c1','sor 而家先見',336.8,'「早見咗。」')+chip2('c2','不如遲啲見',385.7,'「唔見喇。」')+p('Hailey，41,206條訊息我睇晒，等你今晚唔使<br>再睇多次。你有個最鍾意嘅字，係<br>「睇吓先」。佢都有，係「遲啲」。',454.8)),
     (3,h('佢講咗63次<br>「一定要去大阪」。',92)+'<div class="a" id="b2" style="left:20px;top:212px;width:320px;height:213.500px;border-radius:13px;background:#fff;box-shadow:0 6px 18px rgba(0,0,0,.2);transform-origin:50% 50%"><div class="a" style="left:0;right:0;top:0;height:38px;border-radius:13px 13px 0 0;background:#2850d8;color:#fff;font-size:13.700px;font-weight:700;line-height:38px;padding-left:16px">登機證<svg style="position:absolute;right:16px;top:11px" width="16" height="16" viewBox="0 0 24 24"><path d="M21 12c0-1-1-1.700-2-1.700h-4.500L9.500 3h-2l2.500 7.300H5.500L4 8.300H2.500l1 3.700-1 3.700H4l1.500-2H10L7.500 21h2l5-7.300H19c1 0 2-.7 2-1.700z" fill="#fff"/></svg></div><div class="a" style="left:15px;right:17px;top:46px;display:flex;justify-content:space-between;align-items:center;font-size:56px;line-height:62px;font-weight:700;letter-spacing:-1.200px;color:#111;white-space:nowrap"><span>你</span><svg width="34" height="20" viewBox="0 0 34 20"><path d="M2 10h28M22 2.500l8 7.500-8 7.500" fill="none" stroke="#2850d8" stroke-width="2.600"/></svg><span>KIX</span></div><div class="a" style="left:18px;right:16px;top:150px;border-top:1.5px dashed #d5cfc4"></div>'+vak(18,'乘客','Hailey + Ryan')+vak(126.5,'日期','遲啲！！')+vak(216,'座位','睇吓先')+stempel('從未訂票',103,124,146,52,29)+'</div>'+p('3月你上網睇機票。4月你 send 咗3間酒店俾<br>佢。5月佢 send 咗首日文歌俾你，你當咗係<br>進展。',468)),
     (4,h('你一退，佢就嚟。')+f'<div class="h" id="g2" style="top:160.600px;font-size:30.300px;color:#b98a00">你一返，佢就走。</div><svg class="a" style="left:0;top:250px" width="360" height="150"><path d="M24 9.500h312M24 53h312M24 96.500h312M24 140h312" stroke="#e6dfd3" stroke-width="1" fill="none"/><path id="w1" d="{W(1)}" stroke="#111" stroke-width="5.500" fill="none" stroke-linecap="round"/><path id="w2" d="{W(-1)}" stroke="#f5d90a" stroke-width="5.500" fill="none" stroke-linecap="round"/></svg><div id="av"><div class="a" id="avh" style="width:46px;height:46px;border-radius:50%;border:2.500px solid #111;background:url(her.jpg) center/cover"></div><div class="a" id="avm" style="width:46px;height:46px;border-radius:50%;border:2.500px solid #f5d90a;background:url(him.jpg) center/cover"></div></div>'+p('8個月4次，次次都係咁嘅次序。你以為係時<br>機問題。唔係時機，係一個系統，而受傷嗰個<br>唔係佢。',454.8)),
     (6,foto(CIRK[6],'佢鍾意你，<br>就係隔住呢個距離。','近到可以挨住，遠到可以繼續碌手機。佢唔係<br>唔肯定，Hailey。佢係貪舒服。'))],
    rp=[pop('b1',419)+gl('co',431,-1.7)+fade('c1',445)+fade('c2',449)+fade('d1',446)+fade('d2',451),"$('b2').style.transform=`translateY(${kf(f,[[466,50],[467,33],[468,17],[469,9],[470,4],[471,1.5],[473,0]])}px) rotate(${kf(f,[[466,-.2],[467,-.9],[468,-1.6],[469,-2.2],[470,-2.6],[473,-2.9]])}deg)`;"+stamp(482,-6),"const tt=cl((f-513.2)/42,0,1);dash($('w1'),tt);dash($('w2'),tt);$('g2').style.display=f>=530?'block':'none';$('g2').style.opacity=kf(f,[[530,.4],[531,.7],[533,1]]);for(const[a,w]of[['avh','w1'],['avm','w2']]){const q=$(w).getPointAtLength($(w).getTotalLength()*tt);$(a).style.left=(q.x-23)+'px';$(a).style.top=(250+q.y-23)+'px'}",slot()])
def v7(man=True):
    a='諗起你著嗰條裙 🔥';kip='你拎咗啲雞翼出嚟解凍未';E,Z=('','T') if man else ('T','')
    gg=lambda i,t,y,w,hh,fs,pl:bub(i,t,336-w if man else 24,y,w,hh,fs,None,pl,9,man)
    zij='你唔可以撩完我<br>就問雞翼'
    p3=lab('Alvin，星期六 23:02',105,24,man)+gg('g1',a[:-1]+em('🔥',16.5),123.7,178,37,18.7,12)+gg('g2',kip,169.6,219,35.5,17.85,11.5)+'<div id="bl">'+lab('Winnie',223.7,24,not man)+(bub('b1',zij,24,242.5,300,87.5,27.6,33.3,18) if man else bub('b1',zij,36,242.5,300,87.5,27.6,33.3,18,14,True))+'</div>'+stempel('有罪',232.7,363.7,89,51,28.3)+p('雞翼冇解凍。條裙留咗喺衣櫃。冇人生還。',436.2)
    wie='Winnie' if man else 'Alvin'
    return dict(n=118340,foto={K+'vleugels.jpg':'couple.jpg',K+f'av_{wie.lower()}.jpg':'av.jpg'},kleur='#ee6fae' if man else '#6ea4ee',wie=wie,bestand=f'WhatsApp Chat - {wie} ❤️.zip',
    hook=f'拎自己嘅私隱、尊嚴，<br>仲有{"女" if man else "男"}朋友對我嘅信任，<br>去換一份6頁報告，<br>拆解我哋段感情',
    chat=[[Z,'你話5分鐘'],[E,'先4分鐘咋'],[Z,'我感覺到已經5分鐘'],[E,'ok'],[Z,'哦。'],[E,'嗰個係咪句號嚟'],[Z,'你自己知'],[E,'我洗咗碗喇'],[Z,'你淨係洗咗一隻碗'],[E,a],[Z,'…'],[E,kip]],
    hi=['先4分鐘咋','哦。','你自己知',a,kip],
    st=['睇緊 118,340 條訊息','認識吓 Winnie','認識吓 Alvin','打開第1單，共1,581單','第2單，洗碗','第3單，又係洗碗','傳召洗碗盆','睇佢哋撩嘢','點解會有雞翼？','睇雞翼嗰段','搵贏家','冇人贏','傳召第一個證人','審查「ok」','審查「哦。」','準備宣判','全體起立'],
    pag=[(1,teller('<span style="font-size:26px;margin-right:4px;vertical-align:-1px;filter:grayscale(1)">⚖️</span>Alvin 對 Winnie','有紀錄嘅嗌交','有人贏嘅嗌交',0,'我睇過咁多段感情，你哋係官司打得最多嗰<br>段。有一場為咗一隻叉嗌咗9日，最後打和。',5)),
     (2,h('Winnie 講 Winnie')+bub('b1','我真係好易湊㗎',24,137,273,65,33,None,21,14)+geel('co','214單投訴。',24,208,227.5,51,35.6,9)+paar('r1','你呼吸好大聲','凌晨3點入稟',270.3)+paar('r2','你覆「哦。」','上訴中',310)+p('呢句佢講咗31次，通常就喺入稟之前。',371.5)),
     (4,p3),(6,foto(CIRK[7],'除咗對方，<br>冇人頂得順你哋。','證物A，已圈紅。佢好自豪。佢準備緊上訴。','0 50%'))],
    rp=[tel(1581,419,434),pop('b1',468)+gl('co',479,-1.8)+fade('r1',490)+fade('r2',495),pop('g1',515)+pop('g2',523)+"$('bl').style.display=f>=531?'block':'none';"+pop('b1',531)+stamp(543,-8.7),slot()],
    wa=wa(wie+' ❤️','av.jpg','Alvin &amp; Winnie：有史以來官司打得最<br>多嘅一段感情','唔好嬲',129,[[616,'唔'],[619,'唔好'],[621,'唔好嬲']],{'唔':['“唔”','唔好嬲','唔好意思'],'唔好':['“唔好”','唔好嬲','唔好意思'],'唔好嬲':['“唔好嬲”','唔好嬲','唔好嬲啦']},640,646,667,UIT,'0 40%'))
# rode cirkel per foto: cx,cy,rx,ry,draaiing (in de fotolijst van 319x274)
CIRK={1:(245,180,43,54,-6),3:(199,76,46,60,4),5:(252,190,47,57,6),6:(283,212,37,46,8),7:(57,142,50,60,4)}
VID={1:v1,2:lambda:v1(2),3:v3,4:v4,5:v5,6:v6,7:v7,8:lambda:v7(False)}
