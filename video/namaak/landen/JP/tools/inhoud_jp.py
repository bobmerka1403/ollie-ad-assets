# Alle tekst en pagina-opbouw per video, letterlijk uit Brandons JP-versies (merk en 暗号化された -> プライベートな aangepast)
# toetsaanslagen: [frame, tekst, [kandidaten], toets, los]
import re
def typ(ka,r):return [[x[0],x[1],[] if len(x)>3 else ka,'q_'+x[2] if x[2] else None,1 if len(x)>3 else 0] for x in r]
# rode cirkel per foto: cx,cy,rx,ry,draaiing (in de fotolijst van 319x274)
CIRK={'tanuki':(112,104,40,47,5),'kairo':(135,212,49,36,0),'parka':(97,184,62,50,0),'suihanki':(62,226,50,41,0),'im':(92,120,50,64,6),'soon':(274,214,35,44,8)}
LEZEN='件のメッセージを読んでいます'
def chips(i,x,yy,yt):return f'<div id="{i}"><div class="chip" style="top:{yy}px;height:37.5px;line-height:37px;font-size:15.300px;padding:0 13px;letter-spacing:0;border-radius:12px 12px 12px 3px">{x}</div><div class="yc y" id="d{i[1]}" data-vast="1" style="left:200px;top:{yy+.6}px;height:38px;line-height:38px;font-size:18.600px;padding:0 8px;letter-spacing:0">{yt}</div></div>'
def v3():
    w='おやすみ🌙'
    g=lambda i,y:bub(i,w,24,y,161,50.3,25.4,None,17,14)
    return dict(n=187412,foto={'JP/foto/tanuki.jpg':'couple.jpg'},kleur='#45c99a',wie='結衣❤️',bestand='[LINE] 結衣❤️とのトーク.txt',
    hook='彼女とのプライベートなLINE<br>187,412件をエクスポートして<br>AIに「地雷はお前の方」って<br>わざわざ言われに行く俺',
    chat=[['T','怒ってる？'],['','怒ってないよ'],['T','ほんとに？'],['','ほんと'],['T','返信いいから家着いたかだけ教えて'],['','見て　たぬき'],['T','たぬきじゃなくて。'],['T','熱どう？ドアノブにゼリーかけといた'],['','りょ'],['T',w],['T',w],['T','…怒ってる？']],
    hi=['返信いいから家着いたかだけ教えて','たぬきじゃなくて。','熱どう？ドアノブにゼリーかけといた',w,'怒ってる？','…怒ってる？'],
    st=['187,412'+LEZEN,'結衣さんとご対面','「怒ってる？」を集計中','まだ集計中','翔太さんとご対面','深夜2時の長文を読解中','翔太さんの返信を確認','え、これだけ？|','たぬきを確認','ドアノブにゼリーを発見','翔太さんの「りょ」を確認','「おやすみ」を集計中','翔太さんの「おやすみ」、0件','悪いほうを特定中','念のため再確認','念のため再々確認','翔太さん、ごめんなさい'],
    pag=[(1,teller('「怒ってる？」','結衣さんが聞いた回数','翔太さんが「なんで？」と返した回数',0,'歯医者の待合室からも聞いています。<br>388回とも、翔太さんの返事は<br>「怒ってないよ」だけでした。',5)),
     (3,h('「おやすみ」を<br>やめたのは、<br>翔太さん。',92)+g('g1',201.6)+g('g2',261.2)+g('g3',320.8)+geel('co','47夜連続、片道。',24,377.8,286.5,46,35,8)+p('31日目だけ、「おやすみ？」に<br>なっています。既読は8秒でつきました。',458)),
     (4,h('深夜2時、<br>彼女の長文。',92)+bub('b1','遅くにごめんね。<br>責めたいとかじゃないんだけど、うちらが今<br>あんまり大丈夫じゃないの、気づいてるの<br>私だけなのかなって。今日も日曜どうするか<br>聞いたら、たぬきの写真が来たでしょ。<br>たぬきはかわいかったよ。でも日曜の話も<br>したかった。謝ってほしいんじゃなくて、<br>翔太も同じ気持ちか知りたいだけで…',24,169,300,139.3,13.6,16.1,8.6,8)+'<div id="bl">'+lab('翔太さん、11:40',329.4,24,True)+bub('b2','ごめん寝てた<br>あとで',36,348.4,300,88,27.3,32.5,18.8,15,True)+'</div>'+p('寝ていません。2時31分に、送信取消を<br>しています。',467.5)),
     (6,foto(CIRK['tanuki'],'10対0で、<br>翔太さんが悪い。','念のため、3回計算し直しました。<br>写真でも、結衣さんが飲み物を2つ<br>持っています。'))],
    rp=[tel(388,419,434),pop('g1',470)+pop('g2',477)+pop('g3',485)+gl('co',492,-1.8),pop('b1',515)+"$('bl').style.display=f>=528?'block':'none';"+pop('b2',528,.6),slot()],
    lijn=dict(naam='結衣❤️',titel='「怒ってる？」を388回聞いた彼女と、<br>たぬきを送った彼氏',bubbel='怒ってる？',zend=687,lees=710,
     typ=typ(['怒ってる？','怒ってる'],[[616,'お','a'],[624,'おこ','ka'],[631,'おこつ','ta'],[639,'おこっ','ta'],[647,'おこって','ta'],[654,'おこってる','ra'],[662,'怒ってる','ra'],[669,'怒ってる？',None,1]])))
def v4():
    kruis='<svg style="position:absolute;left:15px;top:16px;overflow:visible" width="30" height="30" viewBox="-15 -15 30 30"><g transform="rotate(-6) scale(.86)" fill="#d5123a"><rect x="-17.5" y="-4.6" width="35" height="9.200" transform="rotate(45)"/><rect x="-17.5" y="-4.6" width="35" height="9.200" transform="rotate(-45)"/></g></svg>'
    return dict(n=187412,foto={'KR/KR_4_im-fine/src/couple.jpg':'couple.jpg'},kleur='#6ea4ee',wie='だいき🐻',bestand='[LINE] だいき🐻とのトーク.txt',
    hook='彼氏とのプライベートなLINE<br>187,412件をエクスポートして<br>AIに「地雷はお前の方」って<br>わざわざ言われに行く私',
    chat=[['T','なんか怒ってる？'],['','怒ってない'],['T','よかった！'],['','は？'],['T','金曜、同期と飲み行っていい？'],['','好きにすれば'],['T','ありがとう！！大好き'],['','は？？'],['T','え、俺なんかした？'],['','自分で考えて'],['T','ごめん😭'],['','てか「まゆ」って誰'],['T','妹です']],
    hi=['怒ってない','は？','好きにすれば','は？？','自分で考えて','てか「まゆ」って誰'],
    st=['187,412'+LEZEN,'大輝さんとご対面','「怒ってない」を解読中','怒っていました','「好きにすれば」を解読中','大輝さん、好きにしないで','抜き打ちテストを採点中','「まゆ」を特定中','妹さんでした','彩花さんとご対面','大輝さんの謝罪を集計中','91回','何をしたのか調査中','何もしていません','悪いほうを特定中','念のため再確認','彩花さん、ごめんなさい'],
    pag=[(1,teller('「怒ってない」','彩花さんが言った回数','本当に怒ってなかった回数',2,'大輝さんは412回とも「よかった！」と<br>返しています。本当だった2回は、どちらも<br>焼肉を食べた日です。',7)),
     (2,h('大輝さんが落ちた<br>抜き打ちテスト',92)+''.join(f'<div class="a" style="left:24px;top:{169.4+74*i}px;width:312px;height:65px;border-radius:9px;background:#fff;border:1px solid #ddd5c8;font-size:19.2px;font-weight:600;line-height:63px;padding-left:14px;white-space:nowrap">{t}</div><div class="a" id="F{i+1}" style="left:270px;width:60px;height:62px;top:{173.4+74*i}px">{kruis}</div>' for i,t in enumerate(['「好きにすれば」','「お腹すいてない」','「プレゼントいらないよ」']))+p('大輝さんは、本当に何も買いませんでした。<br>「いらないよ😊」と書いてあったからです。<br>あの😊を、いまも恐れています。',413.4)),
     (4,h('大輝さん、最新の謝罪')+bub('b1','夢の中の俺が、<br>ほんとごめん',24,136.9,300,112.5,35.4,43.4,23,17)+geel('co','まだ許していない。',24,254.5,312,47.5,32.7,9)+p('「俺なにしたの？」「自分で考えて」。<br>彩花さん、夢です。大輝さんが考えても、<br>わかりません。',336)),
     (6,foto(CIRK['im'],'10対0で、<br>彩花さんが悪い。','彩花さんの弁護士のつもりで読みました。<br>本日付で、辞任します。'))],
    rp=[tel(412,419,434,"$('n2').textContent=f<435?0:f<440?1:2"),"[[1,474],[2,484],[3,493]].forEach(([i,a])=>{const e=$('F'+i);e.style.display=f>=a?'block':'none';e.style.transform=`rotate(-4deg) scale(${kf(f,[[a,1.95],[a+1,1.25],[a+2,1.02],[a+4,1]])})`})",
        pop('b1',513)+gl('co',529,-1.5),slot()],
    lijn=dict(naam='だいき🐻',titel='「怒ってない」を412回言った彼女と、<br>「よかった！」と返した彼氏',bubbel='怒ってないから。',zend=687,lees=710,
     typ=typ(['怒ってないから。','怒ってないから'],[[616,'お','a'],[622,'おこ','ka'],[627,'おこつ','ta'],[633,'おこっ','ta'],[638,'おこって','ta'],[644,'おこってな','na'],[649,'おこってない','a'],[655,'怒ってない','a'],[660,'怒ってないか','ka'],[666,'怒ってないから','ra'],[671,'怒ってないから。',None,1]])))
SIT='プライバシーと尊厳と<br>いい感じの{}の信頼を<br>差し出して<br>8か月分の思わせぶりな態度を<br>翻訳してもらう{}'
def v5():
    a='終電なくなっちゃった👀'
    return dict(n=41206,foto={'JP/foto/kairo.jpg':'couple.jpg'},kleur='#ee6fae',wie='ななみ🎸',bestand='[LINE] ななみ🎸とのトーク.txt',hook=SIT.format('子','俺'),
    chat=[['T',a],['','近くのネカフェ調べるね！'],['T','…ありがとう'],['T','昨日、悠斗くん夢に出てきたよ'],['','また犬だった？'],['T','犬じゃない'],['T','なんか寒いね'],['','カイロ2個あるよ！'],['T','悠斗くんって彼氏にしたら楽しそう'],['','え、誰の？'],['T','おやすみ。']],
    hi=[a,'昨日、悠斗くん夢に出てきたよ','なんか寒いね','悠斗くんって彼氏にしたら楽しそう','おやすみ。'],
    st=['41,206'+LEZEN,'七海さんとご対面','深夜0時台を捜索中','「終電なくなった👀」を解読中','「帰りたくない」です','悠斗さんの返信を確認','ネカフェ？','悠斗さんとご対面','悠斗さん','「なんか寒いね」を解読中','カイロを2個、渡していました','脈ありサインを集計中','気づいた数を集計中','まだ0','悠斗さんの脈も確認中','念のため再確認、重症です','悠斗さん、ごめんなさい'],
    pag=[(1,h('七海さん語、和訳')+lab('0:24',146.5)+bub('b1',a,24,165.4,287,46,23.5,None,14.5,13)+geel('co','まだ帰りたくない。',24,216.3,307,46,32.6,9)+paar('c1','なんか寒いね','手、つなご。',275)+paar('c2','夢に出てきたよ','好き。',314)+p('調べました。この日の終電は0時41分です。<br>あと17分、ありました。',375.6)),
     (2,h('悠斗さんの返信')+bub('b2','近くのネカフェ<br>調べるね！',36,136.7,300,108.4,33.4,41.3,21.5,17,True)+stempel('見逃し三振',188.5,298.7,173,50,28.5)+'<div id="ty">'+lab('七海さん、4分後',359.4)+bub('b3','…ありがとう',24,378.6,176,51,25.3,None,16.5,13)+'</div>'+p('いちばん近いのはネカフェではなく、<br>悠斗さんの家でした。徒歩4分です。',461)),
     (4,teller('8か月の脈ありサイン','七海さんが出した数','悠斗さんが気づいた数',0,'「彼氏にしたら楽しそう」と言われて、<br>「誰の？」と聞き返しています。僕はここで<br>一度、散歩に出ました。',5)),
     (6,foto(CIRK['kairo'],'脈はあります。<br>ないのは、勘です。','七海さんは手を出しました。悠斗さんは<br>カイロを置きました。2個です。'))],
    rp=[pop('b1',419)+gl('co',432,-1.3)+fade('c1',443)+fade('c2',448),pop('b2',466)+stamp(477,-9.6)+fade('ty',490)+pop('b3',496),tel(61,513,528),slot()])
def v1(nr=1):
    bv=[62,58,49,12,7,4,2,1];mn=['8月','9月','10月','11月','12月','1月','2月','3月']
    bars=''.join(f'<div class="bar" id="b{i}" style="left:{24+39.6*i:.1f}px;bottom:275px;width:33.6px;{"background:#f5d90a" if i==7 else ""}"></div><div class="bv" style="left:{24+39.6*i:.1f}px;width:33.6px;top:{365-max(4,v*2.155)-22:.1f}px;font-size:14.6px;line-height:20px">{v}</div><div class="bm" style="left:{20+39.6*i:.1f}px;width:41.6px;top:369px;font-size:13px;line-height:19px">{mn[i]}</div>' for i,v in enumerate(bv))
    cal=lambda x,m,d:f'<div class="cal" style="left:{x}px;top:165.700px;width:149.500px"><u>{m}</u><s>{d}</s></div>'
    return dict(n=96214,foto={'JP/foto/parka.jpg':'couple.jpg'},kleur='#62c6ea',wie='拓海（返信禁止）',bestand='[LINE] 拓海（返信禁止）とのトーク.txt',
    hook='プライバシーと尊厳と<br>元カレに未練ないフリ2年分を<br>差し出して<br>別れた理由の分析6ページを<br>手に入れる私',
    chat=[['T','これ見て葵のこと思い出した'],['','もう別れてるよね私たち'],['T','それな'],['','なんで別れたんだっけ'],['T','今は自分を見つめ直したくて'],['','そっか'],['T','葵にはもっといい人いるよ'],['','誰'],['T','笑'],['','まあ私もう吹っ切れてるけどね'],['T','誕生日おめでとう🎂'],['','火曜だったけど'],['T','ごめん笑'],['','ほんと全然吹っ切れてる']],
    hi=['これ見て葵のこと思い出した','今は自分を見つめ直したくて','葵にはもっといい人いるよ','笑','誕生日おめでとう🎂','ごめん笑'],
    st=['96,214'+LEZEN,'拓海さんとご対面','別れた日を特定中','3月のトークを確認','3月じゃない','11月のトークを確認','11月でした','「笑」を和訳中','「笑」を集計中','葵さんとご対面','未練を捜索中','すぐ見つかりました','誕生日LINEを開封','3日遅れでした','送信取消を集計中','念のため再確認','葵さん、ごめんなさい'],
    pag=[(1,h('ふたりが別れた日')+lab('葵さんの記憶',148.6)+lab('実際',148.6,186.3)+cal(24,'3月',14)+cal(186.3,'11月',2)+'<svg class="a" style="left:24px;top:165.700px" width="150" height="186"><path id="x1" d="M13 27L139 151" stroke="#e2162f" stroke-width="7.500" stroke-linecap="round" fill="none"/><path id="x2" d="M139 27L13 151" stroke="#e2162f" stroke-width="7.500" stroke-linecap="round" fill="none"/></svg><svg class="a" style="left:186.300px;top:165.700px;overflow:visible" width="150" height="186"><path id="cc" d="M74.500 57a69.500 53 0 1 1 -.1 0" stroke-linecap="round" stroke="#f5d90a" stroke-width="5" fill="none" transform="rotate(-4 74.500 110)"/></svg>'+p('ホワイトデーの車の中、ではありません。<br>11月2日、葵さんの長文に「笑」だけが<br>返ってきた夜です。拓海さんは、言うのを<br>忘れていました。',382.9)),
     (2,h('拓海さんは、日本語を<br>やめました。',92)+lab('拓海さんのLINE、1通の文字数',180.7)+bars+'<div class="chip" id="hh" style="left:293px;top:296.3px;width:46px;height:40px;line-height:39px;font-size:20.5px;border-radius:9px 9px 9px 3px;padding:0;text-align:center;letter-spacing:0;color:#1d1a17">笑</div>'+p('1文字ずつフェードアウトする人を、初めて<br>見ました。3月の拓海さんは、スタンプを<br>探す手間すら惜しんでいます。',417.9)),
     (4,h('拓海さん語、和訳')+bub('b1','今は自分を<br>見つめ直したい',24,136.8,300,95.7,30.3,36.3,19,16)+geel('nw','別の子と見つめ合いたい。',24,237,305,36,24.4,6)+paar('t1','もっといい人いるよ','もういます。',284.6)+paar('t2','元気してる？','他はみんな既読無視。',324)+p('別れてから9回、「これ見て思い出した」が<br>届いています。9回とも、土曜の夜です。',385.4)),
     (6,foto(CIRK['parka'],'吹っ切れてから、<br>本日で0日目です。','「吹っ切れた」を41回言ったあと、深夜<br>1時に全部、僕に送ってきました。<br>拓海さんのパーカーも、<br>まだ返していませんね。'))],
    rp=["dash($('x1'),(f-429.2)/6);dash($('x2'),(f-434.2)/5);dash($('cc'),(f-446)/6.6)","[62,58,49,12,7,4,2,1].forEach((v,i)=>{$('b'+i).style.height=Math.max(4,v*2.155)*cl((f-468-i*2.9)/3,0,1)+'px'});"+pop('hh',493,.7),pop('b1',514)+gl('nw',526,-1.5)+fade('t1',537)+fade('t2',542),slot()])
def v6():
    vak=lambda x,l,v:f'<div class="a" style="left:{x}px;top:158px;font-size:9.800px;color:#8c8377;white-space:nowrap">{l}</div><div class="a" style="left:{x}px;top:173.500px;font-size:15.800px;font-weight:700;white-space:nowrap">{v}</div>'
    import math
    W=lambda s:'M'+' L'.join(f'{x:.1f} {76-s*59*math.cos((x-24)/77.5*math.pi):.1f}' for x in range(24,331,2))
    return dict(n=41206,foto={'KR/KR_6_soon/src/couple.jpg':'couple.jpg','KR/KR_6_soon/src/her.jpg':'her.jpg','KR/KR_6_soon/src/him.jpg':'him.jpg'},kleur='#a58cec',wie='そうた🙃',bestand='[LINE] そうた🙃とのトーク.txt',hook=SIT.format('人','私'),
    chat=[['T','会いたい'],['','いま2時14分だよ'],['T','知ってる'],['','温泉の話どうする？'],['T','絶対行こ😍'],['','いつ？'],['T','今度！'],['','ちょっと距離置きたいかも'],['T','え、今から会える？'],['','うん'],['T','ごめん今週バタバタしてて'],['','わかった'],['T','美月って他の子と違うよね'],['','どう違うの？'],['T','笑']],
    hi=['会いたい','絶対行こ😍','今度！','え、今から会える？','ごめん今週バタバタしてて','美月って他の子と違うよね','笑'],
    st=['41,206'+LEZEN,'颯太さんとご対面','深夜2時台を捜索中','「会いたい」を和訳中','「今度」を集計中','美月さんとご対面','行間を読んでいます','熱海を捜索中','まだ熱海を捜索中','熱海、見つかりません','😍を鑑定中','「笑」を和訳中','「バタバタしてて」を和訳中','バタバタしていません','「今度」がいつか計算中','念のため再確認','美月さん、ごめんなさい'],
    pag=[(1,h('颯太さん語、和訳')+lab('2:14',150.4,27,False,12)+bub('b1','会いたい',24,160.7,206,80,40.6,None,22,18)+geel('co','いま暇。',24,241,220,68,48.5,14)+chips('c1','ごめん今見た',336.9,'3日前に見た。')+chips('c2','落ち着いたら会お',385.5,'会わない。')+p('美月さんの口ぐせは「いつ？」、颯太さんの<br>口ぐせは「今度」。41,206件、ずっと<br>これです。',454.6)),
     (3,h('「今度、温泉行こ」<br>通算63回。',92)+'<div class="a" id="b2" style="left:20px;top:212px;width:320px;height:213.500px;border-radius:13px;background:#fff;box-shadow:0 6px 18px rgba(0,0,0,.2);transform-origin:50% 50%"><div class="a" style="left:0;right:0;top:0;height:38px;border-radius:13px 13px 0 0;background:#2850d8;color:#fff;font-size:13.700px;font-weight:700;line-height:38px;padding-left:16px">特急券<span style="position:absolute;right:16px;top:0">大人2名</span></div><div class="a" style="left:18px;right:16px;top:46px;display:flex;justify-content:space-between;align-items:center;font-size:54px;line-height:62px;font-weight:700;letter-spacing:0;color:#111;white-space:nowrap"><span>東京</span><svg width="38" height="20" viewBox="0 0 38 20"><path d="M1 10h34M26 2.500l9 7.500-9 7.500" fill="none" stroke="#2850d8" stroke-width="2.400"/></svg><span>熱海</span></div><div class="a" style="left:18px;right:16px;top:150px;border-top:1.5px dashed #d5cfc4"></div>'+vak(18,'乗客','美月＋颯太')+vak(123,'出発日','今度')+vak(211,'座席','また連絡する')+stempel('日程未定',104,125.5,146,52,28.5)+'</div>'+p('3月、美月さんは宿を調べました。4月、<br>3軒送りました。5月、颯太さんから<br>入浴剤が1袋届き、美月さんはそれを<br>「脈あり」に数えました。',468)),
     (4,h('引くと、来る。')+f'<div class="h" id="g2" style="top:161px;font-size:30.300px;color:#b98a00">押すと、消える。</div><svg class="a" style="left:0;top:250px" width="360" height="150"><path d="M24 9.500h312M24 53h312M24 96.500h312M24 140h312" stroke="#e6dfd3" stroke-width="1" fill="none"/><path id="w1" d="{W(1)}" stroke="#111" stroke-width="5.500" fill="none" stroke-linecap="round"/><path id="w2" d="{W(-1)}" stroke="#f5d90a" stroke-width="5.500" fill="none" stroke-linecap="round"/></svg><div id="av"><div class="a" id="avh" style="width:46px;height:46px;border-radius:50%;border:2.500px solid #111;background:url(her.jpg) center/cover"></div><div class="a" id="avm" style="width:46px;height:46px;border-radius:50%;border:2.500px solid #f5d90a;background:url(him.jpg) center/cover"></div></div>'+p('8か月で4回、ぜんぶこの順番です。<br>タイミングが悪いのではありません。<br>颯太さんには、これがちょうどいいんです。',454.6)),
     (6,foto(CIRK['soon'],'脈はあります。<br>深夜2時だけ。','颯太さんは迷っていません。快適なんです。<br>迷っているのは、美月さんだけです。','100% 50%'))],
    rp=[pop('b1',419)+gl('co',431,-1.7)+fade('c1',445)+fade('c2',449)+fade('d1',446)+fade('d2',451),"$('b2').style.transform=`rotate(-2.9deg) scale(${kf(f,[[466,.7],[471,1.02],[474,1]])})`;"+stamp(482,-6),"const tt=cl((f-513.2)/42,0,1);dash($('w1'),tt);dash($('w2'),tt);$('g2').style.display=f>=530?'block':'none';$('g2').style.opacity=kf(f,[[530,.4],[531,.7],[533,1]]);for(const[a,w]of[['avh','w1'],['avm','w2']]){const q=$(w).getPointAtLength($(w).getTotalLength()*tt);$(a).style.left=(q.x-23)+'px';$(a).style.top=(250+q.y-23)+'px'}",slot()])
def v7(man=True):
    a='今日のワンピース、反則🔥';b='で、今日の米、俺の番？';E,Z=('','T') if man else ('T','')
    gg=lambda i,t,y,w:bub(i,t,336-w if man else 24,y,w,39.4,19.5,None,12.5,10,man)
    p3=lab('陸さん、土曜23:02',104.5,24,man)+gg('g1',a,123.6,259)+gg('g2',b,171.6,242)+'<div id="bl">'+lab('優花さん',231,24,not man)+bub('b1','口説くか米か、<br>どっちかにして',24 if man else 36,250.4,300,104.6,32.2,38.7,21.5,16,not man)+'</div>'+p('陸さんの番でした。ワンピースの話も、<br>そこで終わりました。故障ではありません。',438.6)+stempel('仕様です',260.6,385,146.6,50.5,28.5)
    TY=typ(['怒らないで読んで','怒らないでよんで'],[[616,'お','a'],[621,'おこ','ka'],[626,'おこら','ra'],[631,'おこらな','na'],[636,'おこらない','a'],[641,'おこらないで','ta'],[647,'怒らないで','ta'],[652,'怒らないでよ','ya'],[657,'怒らないでよん','wa'],[662,'怒らないでよんて','ta'],[667,'怒らないでよんで','ta'],[672,'怒らないで読んで','ta',1]])
    wie='優花' if man else '陸'
    return dict(n=118340,foto={'JP/foto/suihanki.jpg':'couple.jpg'},kleur='#ee6fae' if man else '#6ea4ee',wie=wie,bestand=f'[LINE] {wie}とのトーク.txt',
    hook=f'プライバシーと尊厳と<br>彼{"女" if man else "氏"}の信頼を差し出して<br>ふたりの関係の分析6ページを<br>手に入れる{"俺" if man else "私"}',
    chat=[[Z,'あと5分って言ったよね'],[E,'まだ4分'],[Z,'体感5分'],[E,'うん'],[Z,'うん。'],[E,'その「。」なに'],[Z,'わかってるでしょ'],[E,'皿洗っといたよ'],[Z,'皿「は」ね'],[E,a],[Z,'…'],[E,b]],
    hi=['体感5分','うん。','わかってるでしょ','皿「は」ね',a,b],
    st=['118,340'+LEZEN,'優花さんとご対面','陸さんとご対面','ケンカ1件目、お皿','2件目も、お皿','全1,581件','炊飯器に事情を聞いています','陸さんの口説き文句を確認','なぜ急に、米？','米の行方を捜索中','勝ったほうを特定中','1勝だけ、見つかりました','「うん」を鑑定中','「うん。」を鑑定中','取扱説明書を執筆中','注意書きが増えています','保証書は、ありません'],
    pag=[(1,teller('ふたりのケンカ','起きた回数','決着がついた回数',1,f'決着は、昨日の1件だけ。{"陸" if man else "優花"}さんの<br>勝ちです。残りの1,580件は、いまも<br>係争中です。',5)),
     (2,h('優花さんの自己紹介')+bub('b1','私、怒らない<br>タイプだから',24,136.8,300,104.4,32.4,38.7,21,17)+geel('co','クレーム、214件。',24,246.7,305,45.5,33.2,8)+paar('r1','息の音がでかい','午前3時受付',305)+paar('r2','皿「は」洗ったね','対応中',344.4)+p('この自己紹介は31回出てきます。だいたい、<br>クレームの直前です。',406.3)),
     (4,p3),(6,foto(CIRK['suihanki'],'返品不可です。<br>おふたりとも。','赤丸が、その日の炊飯器です。陸さんは<br>笑っています。優花さんは、215件目を<br>書いています。','0 50%'))],
    rp=[tel(1581,419,434),pop('b1',466)+gl('co',479,-1.8)+fade('r1',490)+fade('r2',495),pop('g1',515)+pop('g2',523)+"$('bl').style.display=f>=531?'block':'none';"+pop('b1',531)+stamp(543,-8.7),slot()],
    lijn=dict(naam=wie+'💗',titel=f'昨日のケンカ、{"陸" if man else "優花"}が正しかった件<br>（AI調べ）',bubbel='怒らないで読んで',fotoPos='50% 33%',zend=687,lees=710,typ=TY))
VID={1:v1,2:lambda:v1(2),3:v3,4:v4,5:v5,6:v6,7:v7,8:lambda:v7(False)}
