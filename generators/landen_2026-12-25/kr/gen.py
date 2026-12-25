# -*- coding: utf-8 -*-
"""Korea (KR): drie statics, 25-12-2026. HTML -> jpg met Playwright.
KR_1 exen-chat (7 kaarten), KR_2 DM-verzameling (8 kaarten), KR_3 rapport als carrousel (10 kaarten)."""
import asyncio, io, os, html, base64
from PIL import Image
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DEST = os.path.join(REPO, 'landen', '2026-12-25', 'KR'); os.makedirs(DEST, exist_ok=True)
E = lambda s: html.escape(s, quote=False)
def img64(name):
    p = os.path.join(HERE, 'img', name)
    return 'data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode() if os.path.exists(p) else None

BASE = ("*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Noto Sans CJK KR','Inter','Noto Color Emoji',sans-serif;word-break:keep-all}"
 ".serif{font-family:'Noto Serif CJK KR','Noto Sans CJK KR',serif}"
 ".ol{position:relative;display:inline-block;width:52px;height:52px;border-radius:50%;background:#fff;box-shadow:0 4px 14px rgba(0,0,0,.2);flex:none}.ol:before,.ol:after{content:'';position:absolute;top:32%;width:13%;height:30%;border-radius:50%;background:#17181C}.ol:before{left:31%}.ol:after{right:31%}"
 ".ol i{position:absolute;top:60%;width:17%;height:11%;border-radius:50%;background:#FFB3C7}.ol i:first-child{left:13%}.ol i:last-child{right:13%}"
 "mark{background:#FFE14D;color:#17181C;padding:1px 6px;border-radius:6px;-webkit-box-decoration-break:clone;box-decoration-break:clone}")
OL = '<span class="ol"><i></i><i></i></span>'
def doc(css, body): return f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body>{body}</body></html>'

# ---------- chat in KakaoTalk-vorm (kleur en indeling, geen logo) ----------
KK = ("body{background:#B2C7D9;color:#1b1b1b}"
 ".hd{position:absolute;top:0;left:0;right:0;height:116px;background:#B2C7D9;display:flex;align-items:center;padding:0 30px;gap:22px;z-index:5;border-bottom:1px solid rgba(0,0,0,.06)}"
 ".hd .bk{width:26px;height:26px;border-left:5px solid #1b1b1b;border-bottom:5px solid #1b1b1b;transform:rotate(45deg);margin-left:10px}.hd b{font-size:46px;font-weight:700;flex:1}"
 ".hd .ic{width:38px;height:38px;border:5px solid #1b1b1b;border-radius:50%;position:relative;margin-right:26px}.hd .ic:after{content:'';position:absolute;right:-14px;bottom:-12px;width:18px;height:5px;background:#1b1b1b;transform:rotate(45deg)}"
 ".hd .mn{width:42px;height:32px;border-top:5px solid #1b1b1b;border-bottom:5px solid #1b1b1b;position:relative}.hd .mn:after{content:'';position:absolute;left:0;right:0;top:9px;height:5px;background:#1b1b1b}"
 ".win{position:absolute;left:0;right:0;overflow:hidden}.chat{padding:6px 0 26px}"
 ".it{display:flex;padding:14px 28px 0}.me{justify-content:flex-end;align-items:flex-end}.he{align-items:flex-start}"
 ".av{width:88px;height:88px;border-radius:34px;flex:none;margin-right:16px;position:relative;overflow:hidden;background:linear-gradient(180deg,#F8B04E 0%,#EE7752 48%,#7A3E6B 78%,#2B2140 100%)}"
 ".av:before{content:'';position:absolute;left:36px;top:38px;width:16px;height:16px;border-radius:50%;background:#1a1426}.av:after{content:'';position:absolute;left:30px;top:54px;width:28px;height:40px;border-radius:12px 12px 0 0;background:#1a1426}"
 ".av.no{visibility:hidden;height:1px}.col{display:flex;flex-direction:column;align-items:flex-start}.nm{font-size:30px;color:#2c3a47;margin:0 0 8px 4px}"
 ".rw{display:flex;align-items:flex-end}.bb{font-size:44px;line-height:1.36;padding:18px 26px;border-radius:28px;max-width:700px}.he .bb{background:#fff}.me .bb{background:#FEE500}"
 ".tm{font-size:28px;color:#3d4c59;margin:0 12px 4px;white-space:nowrap}"
 ".fw{width:62px;height:62px;border-radius:50%;background:rgba(255,255,255,.75);margin:0 14px 6px 0;display:flex;align-items:center;justify-content:center;flex:none}"
 ".blk{width:780px;background:#050505;color:#fff;border-radius:16px;padding:42px 42px;font-size:39px;line-height:1.55}.blk mark{padding:2px 6px}"
 ".rc{width:780px;background:#0B0B0D;color:#fff;border-radius:16px;padding:40px 40px 44px}.rc .lb{display:flex;align-items:center;gap:16px;font-size:30px;font-weight:700;color:#C9CCD4}.rc .ti{font-size:54px;line-height:1.28;font-weight:800;margin-top:26px}")
FW = '<span class="fw"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#333" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14 5l6 6-6 6"/><path d="M20 11H9a5 5 0 0 0-5 5v3"/></svg></span>'
def kk_items(msgs, name):
    """msgs: (wie, soort, tekst, tijd); wie 'h' of 'm'; soort 't' tekst, 'b' rapportblok, 'r' rapportkaart. tijd None = geen tijd."""
    o = []; prev = None
    for who, kind, txt, tm in msgs:
        t = f'<span class="tm">{tm}</span>' if tm else ''
        if who == 'h':
            first = prev != 'h'
            o.append(f'<div class="it he"><span class="av{"" if first else " no"}"></span><div class="col">{f"<div class=nm>{name}</div>" if first else ""}<div class="rw"><div class="bb">{E(txt)}</div>{t}</div></div></div>')
        elif kind == 't': o.append(f'<div class="it me">{t}<div class="bb">{E(txt)}</div></div>')
        elif kind == 'b': o.append(f'<div class="it me">{t}{FW}<div class="blk">{txt}</div></div>')
        else: o.append(f'<div class="it me">{t}{FW}<div class="rc"><div class="lb">{OL}<span>올리의 리포트</span></div><div class="ti">{E(txt)}</div></div></div>')
        prev = who
    return o
def kk_head(name): return f'<div class="hd"><span class="bk"></span><b>{name}</b><span class="ic"></span><span class="mn"></span></div>'

# ---------- AD 1: exen, drie jaar chat ----------
N1 = '한준혁'
A1 = [
 ('h','t','프사 바꿨더라','오후 11:41'), ('h','t','잘 사나 보네','오후 11:41'),
 ('m','t','나 차단당한 줄 알았는데','오후 11:43'), ('h','t','안 했어','오후 11:43'),
 ('m','t','왜 안 했어','오후 11:44'), ('h','t','그냥','오후 11:46'),
 ('m','t','사실 나 우리 카톡 올리한테 넣어봤어','오후 11:49'), ('h','t','그게 뭔데','오후 11:50'),
 ('m','t','AI야. 대화 내보내기 해서 올리면 3년 치를 하나하나 다 읽고, 우리한테 무슨 일이 있었는지 리포트로 써줘', None),
 ('m','t','네 편도 내 편도 아닌 누가 한번 읽어줬으면 했거든','오후 11:52'),
 ('m','r',"3년, 4,870번의 'ㅇㅋ', 그리고 아무도 나가지 않은 방",'오후 11:53'),
 ('h','t','안 읽어','오후 11:55'),
 ('m','b',"3년 동안 준혁이가 가장 많이 보낸 건 문장이 아니야. 'ㅇㅋ'야. 4,870번. 좋을 때도, 미안할 때도, 대답하기 귀찮을 때도 똑같이 'ㅇㅋ'. <mark>네 어머니가 입원하신 날 밤에도 답은 'ㅇㅋ 힘내'였어.</mark> 감정이 들어오는 순간 준혁이는 대화를 접어버려.",'오후 11:56'),
 ('h','t','ㅇㅋ','오후 11:58'), ('h','t','아 미안 습관','오후 11:58'),
 ('m','b',"너도 캐묻지 않았어. 서운해도 'ㅋㅋ'로 넘겼지. 첫 해 겨울, 넌 저녁 7시 4분에 '나 도착!'이라고 보냈고 9시 41분에 <mark>'그냥 좀 피곤해서 먼저 들어갈게'</mark>라고 보냈어. 피곤했던 게 아니야. 홍대입구역에서 두 시간 반을 기다린 거야. 네가 그렇게 넘어가 준 덕분에 준혁이는 한 번도 설명할 필요가 없었어.",'오전 12:01'),
 ('h','t','열어봤어',None), ('h','t','너 진짜 두 시간 반 기다렸어?','오전 12:06'),
 ('m','t','응','오전 12:07'), ('h','t','말을 하지 그랬어','오전 12:08'),
 ('m','t',"말했으면 어차피 'ㅇㅋ' 했을 거잖아",'오전 12:09'),
 ('m','b',"둘 사이엔 말 없이 정해진 규칙이 있었어. 준혁이는 마음을 숨기고, 너는 알아서 읽어낸다. 헤어지기 석 달 전, 넌 <mark>'나 이제 관상이라도 배워야 되나 봐 ㅋㅋ'</mark>라고 썼어. 그건 농담이 아니었어. 마지막 경고였어.",'오전 12:12'),
 ('h','t','난 드립인 줄 알았지','오전 12:15'), ('m','t','그러니까','오전 12:15'),
 ('m','b',"준혁이는 자기가 잘못했을 때 고치질 않아. 대신 자기를 깎아내려. <mark>'내가 원래 이 모양이라 미안하다'</mark> 그러면 화났던 네가 어느새 달래주는 사람이 돼 있어. 3년 동안 이게 열한 번 반복됐어.",'오전 12:19'),
 ('h','t','열한 번이나','오전 12:23'), ('m','t','열두 번째는 하지 마','오전 12:24'), ('h','t','안 할게','오전 12:25'),
 ('m','b',"헤어진 지 넉 달. 준혁이는 너를 차단하지 않았고, 너는 이 채팅방을 나가지 않았어. <mark>둘 다 대화는 끝냈는데, 아무도 방을 나가진 않았어.</mark>",'오전 12:29'),
 ('h','t','근데 그 프사 어디서 찍은 거야','오전 12:38'), ('m','t','제주','오전 12:40'),
 ('h','t','누구랑 갔는데','오전 12:41'), ('m','t','그걸 왜 물어','오전 12:43'), ('h','t','ㅇㅋ','오전 12:44'),
]
def ad1_html(): return doc(KK + ".win{top:116px;height:1234px}", kk_head(N1) + '<div class="win"><div class="chat" id="chat">' + ''.join(kk_items(A1, N1)) + '</div></div>')

# ---------- AD 2: DM-verzameling ----------
DM = ("body{background:#fff;color:#111;padding:54px 50px 50px;display:flex;flex-direction:column}"
 ".cap{font-size:52px;font-weight:800;line-height:1.3;letter-spacing:-.01em;margin-bottom:38px}"
 ".ph{flex:1;background:#000;border-radius:44px;padding:34px 34px 40px;display:flex;flex-direction:column;color:#fff;overflow:hidden}"
 ".top{display:flex;align-items:center;gap:20px;padding-bottom:26px;border-bottom:1px solid #222}.top .a{width:74px;height:74px;border-radius:50%;background:linear-gradient(135deg,#F6C6D3,#B79CF0)}.top b{font-size:38px;font-weight:700}.top span{font-size:28px;color:#9a9a9a;display:block;font-weight:400}"
 ".dt{text-align:center;font-size:28px;color:#9a9a9a;margin:34px 0 22px}.ms{flex:1;display:flex;flex-direction:column;justify-content:center}"
 ".b{font-size:50px;line-height:1.34;padding:22px 32px;border-radius:40px;max-width:800px;margin-top:16px}.b.h{background:#262626;align-self:flex-start}.b.m{background:linear-gradient(135deg,#7A4DF5,#A23BE8);align-self:flex-end}"
 ".sm{font-size:28px;color:#9a9a9a;margin-top:10px}.sm.r{align-self:flex-end}.st{width:150px;height:230px;border-radius:22px;margin-top:12px;background:linear-gradient(160deg,#27405e,#0e1626 60%,#3b2a12);position:relative;opacity:.85}"
 ".st:after{content:'';position:absolute;left:0;right:0;bottom:46px;height:3px;background:rgba(255,220,150,.5);box-shadow:0 -30px 0 -1px rgba(255,220,150,.25)}"
 ".rp{flex:1;background:#FBF3E0;border-radius:40px;padding:46px 50px;color:#1c1a17;display:flex;flex-direction:column}.rp .w{display:flex;align-items:center;gap:20px}.rp .w b{font-size:38px}.rp .w span{display:block;font-size:28px;color:#6b6457;font-weight:400}"
 ".rp h2{font-size:80px;line-height:1.2;font-weight:900;margin:36px 0 10px}.rp p{font-size:37px;line-height:1.5;margin-top:24px}"
 ".mini{align-self:flex-end;width:600px;background:#FBF3E0;border-radius:30px;padding:34px 36px 40px;color:#1c1a17;margin-top:12px}.mini .w{display:flex;align-items:center;gap:14px;font-size:28px;font-weight:700;color:#6b6457}.mini h3{font-size:50px;line-height:1.22;font-weight:900;margin-top:20px}"
 ".mini .ln{height:14px;border-radius:7px;background:#e3d8bf;margin-top:18px}")
def dm_card(cap, time, rows):
    r = ''
    for k, t in rows:
        if k in 'hm': r += f'<div class="b {k}">{E(t)}</div>'
        elif k == 's': r += f'<div class="sm">{E(t)}</div><div class="st"></div>'
        elif k == 'x': r += f'<div class="sm r">{E(t)}</div>'
        elif k == 'k': r += f'<div class="mini"><div class="w">{OL.replace('class="ol"','class="ol" style="width:44px;height:44px"')}<span>올리의 리포트</span></div><h3 class="serif">{t}</h3><div class="ln"></div><div class="ln" style="width:82%"></div><div class="ln" style="width:64%"></div></div>'
    return doc(DM, f'<div class="cap">{E(cap)}</div><div class="ph"><div class="top"><span class="a"></span><b>서아<span>seoa.zip</span></b></div><div class="dt">{time}</div><div class="ms">{r}</div></div>')
A2T = '넌 합격이 아니야.<br>예비 1번이야.'
A2P = ["민재야, 서아는 너 때문에 헷갈리는 게 아니야. 네가 어떤 자리인지 정확히 알아. 외로운 밤엔 찾고, 괜찮아지면 잊어도 되는 사람.",
 "네가 한 발 빼면 서아가 한 발 다가오고, 네가 다가가면 서아가 물러나.",
 "널 좋아하냐고? <mark>놓치긴 싫을 만큼은 좋아해. 고를 만큼은 아니고.</mark>",
 "넌 계속 확인하고, 서아는 계속 받아줘. 새벽엔 다정하고 낮엔 아무 일 없던 척. 그게 대답이야. 네 마음에 드는 대답이 아닐 뿐."]
def ad2_cover():
    im = img64('kr2_cover.jpg'); bg = f"url({im}) center/cover" if im else "linear-gradient(180deg,#1b2233,#07080c)"
    css = (f"body{{background:{bg};color:#fff}}.g{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.05) 35%,rgba(0,0,0,.88) 82%)}}"
           "h1{position:absolute;left:64px;right:64px;bottom:96px;font-size:98px;line-height:1.2;font-weight:900;letter-spacing:-.02em;text-shadow:0 4px 24px rgba(0,0,0,.6)}")
    return doc(css, '<div class="g"></div><h1>썸녀의 역대급<br>희망고문 DM 모음 👉</h1>')
def ad2_report():
    return doc(DM, '<div class="cap">그래서 DM 전체를 올리한테 올려봄.<br>진짜 레전드는 올리 리포트였음 🫠</div>'
      f'<div class="rp"><div class="w">{OL.replace('class="ol"','class="ol" style="width:76px;height:76px"')}<b>올리<span>둘의 대화를 처음부터 끝까지 읽고 쓴 리포트</span></b></div><h2 class="serif">{A2T}</h2>' + ''.join(f'<p>{p}</p>' for p in A2P) + '</div>')
AD2 = [
 ad2_cover(),
 dm_card('또 시작됨 🙃', '오전 1:52', [('h','요즘 너랑 얘기하는 게 제일 재밌다'),('h','나 좀 이상하지'),('m','나도 그래'),('h','근데 오해는 하지 마 ㅋㅋ')]),
 dm_card('자고 일어나면 이럼 🤦', '오후 2:26', [('m','어제 한 말 진심이야?'),('h','뭐가?'),('m','나랑 얘기하는 게 제일 재밌다는 거'),('h','아 ㅋㅋㅋ 그거 새벽이라 그랬나 봐')]),
 dm_card('답장은 3시간, 내 스토리 답장은 3초 ⚡', '오후 9:14', [('s','회원님의 스토리에 답장을 보냈습니다'),('h','누구랑 있어??'),('m','친구들이랑 잠깐 뚝섬 나왔어'),('h','오 재밌겠다'),('h','근데 왜 나는 안 불렀어?')]),
 dm_card("'다음에'가 언제냐고 물었더니 읽씹 💀", '오후 6:40', [('m','이번 주말에 밥 먹을래?'),('h','이번 주말은 좀 애매한데'),('h','다음에 보자!'),('m','다음이 언젠데'),('x','읽음')]),
 dm_card('그만하겠다니까 최종 보스 등장 😇', '오전 12:33', [('m','나 이제 연락 그만할게'),('h','?? 갑자기?'),('h','너 없으면 나 심심한데'),('h','가지 마')]),
 ad2_report(),
 dm_card('그래서 서아한테 그대로 보냄 📤', '오후 11:08', [('k',A2T),('h','ㅋㅋㅋㅋㅋㅋㅋㅋ'),('h','아 뭐야 소름 돋아'),('h','나 이거 계속 다시 읽는 중')]),
]

# ---------- AD 3: rapport als carrousel ----------
RP = ("body{background:#0A0A0B;color:#fff;padding:64px 70px 60px;display:flex;flex-direction:column}"
 ".lb{display:flex;align-items:center;gap:16px;font-size:30px;font-weight:700;color:#A9ADB8}.lb .n{margin-left:auto;font-weight:500}"
 "h1{font-size:76px;line-height:1.22;font-weight:900;letter-spacing:-.02em;margin:44px 0 14px}"
 "p{font-size:43px;line-height:1.55;color:#EDEDED;margin-top:34px}"
 ".bs{display:flex;flex-direction:column;margin-top:30px}.bs span{font-size:42px;line-height:1.35;padding:16px 26px;border-radius:26px;margin-top:10px;color:#1b1b1b;max-width:800px}.bs .h{background:#fff;align-self:flex-start}.bs .m{background:#FEE500;align-self:flex-end}")
def rcard(n, title, parts):
    b = ''
    for p in parts:
        if isinstance(p, str): b += f'<p>{p}</p>'
        else: b += '<div class="bs">' + ''.join(f'<span class="{k}">{E(t)}</span>' for k, t in p) + '</div>'
    return doc(RP, f'<div class="lb">{OL}<span>올리의 리포트</span><span class="n">{n}/6</span></div><h1>{title}</h1>{b}')
A3TITLE = '7년, 편도 티켓 한 장, 그리고 마지막 밤까지 묻어둔 거짓말'
def ad3_cover():
    im = img64('kr3_cover.jpg'); bg = f"url({im}) center/cover" if im else "linear-gradient(180deg,#1b2233,#07080c)"
    css = (f"body{{background:{bg};color:#fff}}.g{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 30%,rgba(0,0,0,.9) 74%)}}"
           "h1{position:absolute;left:60px;right:60px;bottom:150px;font-size:80px;line-height:1.24;font-weight:900;letter-spacing:-.02em;text-shadow:0 4px 24px rgba(0,0,0,.7)}h1 em{font-style:normal;color:#4FA3FF}"
           ".sw{position:absolute;left:60px;bottom:66px;font-size:32px;font-weight:600;color:#fff;opacity:.9}")
    return doc(css, '<div class="g"></div><h1>여자는 바람을 털어놨다.<br>남자는 “나도”라고 했다.<br><em>올리가 7년 치 카톡을<br>전부 읽었다.</em></h1><div class="sw">옆으로 넘겨보기 →</div>')
KS = (".sb{position:absolute;top:0;left:0;right:0;height:70px;display:flex;align-items:center;justify-content:space-between;padding:0 44px;font-size:32px;font-weight:700;z-index:6}"
 ".sb i{display:inline-block;width:58px;height:28px;border:3px solid #1b1b1b;border-radius:8px;position:relative}.sb i:before{content:'';position:absolute;left:3px;top:3px;bottom:3px;width:34px;background:#1b1b1b;border-radius:3px}"
 ".hd{top:70px}.win{top:186px;bottom:120px;display:flex;flex-direction:column;justify-content:flex-end}.bb{font-size:48px}.it{padding-top:18px}.tm{font-size:30px}.rc,.blk{width:740px}"
 ".in{position:absolute;left:0;right:0;bottom:0;height:120px;background:#fff;display:flex;align-items:center;padding:0 34px;gap:26px}.in .p{font-size:64px;font-weight:300;color:#8a8a8a;line-height:1}.in .f{flex:1;height:76px;border-radius:38px;background:#F2F2F2}.in .s{font-size:52px;color:#8a8a8a;font-weight:700}")
def kscreen(clock, name, msgs):
    return doc(KK + KS, f'<div class="sb"><span>{clock}</span><i></i></div>' + kk_head(name) + '<div class="win"><div class="chat">' + ''.join(kk_items(msgs, name)) + '</div></div><div class="in"><span class="p">+</span><span class="f"></span><span class="s">#</span></div>')
def ad3_tags():
    tags = ['단톡방 친구들','연인','가족 단톡','썸','전 애인','회사 단톡','짝사랑','베프','알아가는 중','장거리','막 사귄 사이','부부']
    col = ['w','b','g','b','w','g','w','b','g','w','b','g']; rot = [-4,3,-2,5,-3,2,4,-5,3,-2,2,-4]
    css = ("body{background:#0A0A0B;color:#fff;padding:84px 60px 60px;display:flex;flex-direction:column;align-items:center}h1{font-size:84px;line-height:1.22;font-weight:900;text-align:center;letter-spacing:-.02em}"
           ".tg{flex:1;display:flex;flex-wrap:wrap;justify-content:center;align-content:center;gap:46px 30px;padding:10px 0}.tg span{font-size:60px;font-weight:800;padding:24px 44px;border-radius:20px}.w{background:#fff;color:#0A0A0B}.b{background:#2F7BFF;color:#fff}.g{background:#2A2B31;color:#fff}"
           ".ft{display:flex;align-items:center;gap:18px;font-size:42px;font-weight:800}")
    return doc(css, '<h1>올리는 내 톡을 보고<br>뭐라고 할까?</h1><div class="tg">' + ''.join(f'<span class="{c}" style="transform:rotate({r}deg)">{t}</span>' for t, c, r in zip(tags, col, rot)) + f'</div><div class="ft">{OL}<span>whatolliethinks.com</span></div>')
N3 = '도현'
AD3 = [
 ad3_cover(),
 rcard(1, A3TITLE, [
  "안녕 지안아, 나 올리야. 너랑 도현이가 주고받은 메시지 91,480개를 전부 읽었어.",
  "7년이더라. 고2 겨울, 학교 앞 분식집 떡볶이가 ‘맛집’이냐 아니냐로 싸우면서 시작됐지.",
  "너희는 그냥 사귄 게 아니야. 서로의 주머니 속에서 같이 컸어. 네 ‘처음’엔 거의 다 도현이 이름이 붙어 있어.",
  "왜 아직도 끝난 것 같지 않은지, 그 답은 5년 차 봄의 어느 밤에 있어."]),
 rcard(2, '우리가 비긴 밤', [
  "5년 차 봄, 밤 11시 12분. 넌 강촌 엠티 숙소에서 동아리 선배 태윤이랑 있었던 일을 도현이한테 말했어. 포장하지도 않았고, 용서해 달라고도 안 했어. 양심이 널 가만두지 않아서, 넌 떠나려던 거야.",
  "9분 뒤, 도현이가 자기도 고백할 게 있대. 지난 연말, 사촌 형 친구들 모임에서 만난 여자가 있었다고.",
  [('h','그럼 우리 비긴 거네'),('h','아무도 어디 안 가는 거야')],
  "넌 남았어. 이 9분을 기억해 둬."]),
 rcard(3, '네가 1년 반 동안 갚은 빚', [
  "네 죄책감은 가벼워지지 않았어. 그대로 얼어붙었지.",
  "그 봄부터 넌 뭐든 바로 갚았어. 밥값, 택시비, 3,800원짜리 아이스 아메리카노까지. 대부분 한 시간 안에. 쉰네 번.",
  "생일에 받은 팔찌는 돌려줬고, 기념일은 “올해는 그냥 넘어가자”며 건너뛰었어. 네가 차가워진 게 아니야. 도현이가 잘해줄 때마다 갚을 수 없는 청구서처럼 느껴졌던 거야.",
  "둘 다 바람을 피웠다면 똑같아졌어야 하잖아. 근데 넌 한 번도 그렇게 느끼지 못했어. 나도 그게 계속 걸렸어. 메시지 1만 9천 개를 지나 그 가을에 닿을 때까지."]),
 rcard(4, '내가 읽다가 멈춘 메시지', [
  "7년 차 가을. 넌 막 멜버른에 내렸어. 이번엔 돌아오는 표 없이. 밤 10시 37분, 도현이가 보냈어.",
  [('h','너한테 끝까지 못 한 말이 있어'),('h','나 바람 피운 적 없어. 한 번도'),('h','그날 네가 갈까 봐 무서워서 지어낸 거야'),('m','…어쩐지 알고 있었던 것 같아')],
  "난 그 9분으로 다시 돌아가야 했어. 그 여자는 처음부터 없었어. <mark>넌 1년 반 내내, 빌려준 적도 없는 사람한테 갚고 있었던 거야.</mark>"]),
 rcard(5, '왜 하필 그 밤이었을까', [
  "도현이는 그 말을 열여덟 달 동안 쥐고 있다가, 네가 8,500km 밖에 내린 그 밤에 꺼냈어.",
  "솔직해지고 싶었대. 내 생각은 좀 달라. 1년 반을 쥐고 있다가 누가 떠나는 밤에 꺼내는 진실은 선물이 아니야.",
  "5년 차 봄엔 거짓말이 널 못 떠나게 했고, 7년 차 가을엔 진실이 널 홀가분하게 못 떠나게 해. 도현이는 자기 몫의 죄책감을 저울에 올려놓고, 그걸 통째로 입국장에 선 너한테 밀어 보냈어.",
  "내가 틀렸을 수도 있어. 그래도 다른 밤에 말했어야 해. 그럴 수 있는 밤이 540번은 있었으니까."]),
 rcard(6, '진짜였던 것, 그리고 이제 내려놔도 되는 것', [
  "도현이는 나쁜 애가 아니야. 7년 동안 하루도 안 빠지고 밥 먹었냐고 물었어. 네 졸업 전시 날엔 심야버스로 네 시간을 올라왔지.",
  "거짓말한 건, 너한테 거짓말하는 것보다 널 잃는 게 더 무서웠기 때문이야.",
  "하지만 넌 인생에서 제일 힘든 밤에 사실을 말했고, 도현이는 지어낸 이야기로 답했어. 그게 둘의 차이고, 이 리포트의 전부야.",
  "멜버른까지 따라온 그 죄책감은 네 몫이 아니야. 내려놔, 지안아. 넌 이미 다 갚았어. 쉰네 번이나."]),
 kscreen('18:07', N3, [('m','t','도현아','오후 6:04'),('m','t','우리 카톡, 올리한테 맡겨봤어',None),('m','t','7년 치 전부','오후 6:05'),('m','t','whatolliethinks.com','오후 6:06'),('m','r',A3TITLE,'오후 6:07')]),
 kscreen('18:14', N3, [('m','r',A3TITLE,'오후 6:07'),('h','t','지안아','오후 6:10'),('h','t','와',None),('h','t','나 이거 세 번은 읽은 것 같아','오후 6:12'),('h','t','전화할게. 우리 진짜 얘기 좀 하자','오후 6:14')]),
 ad3_tags(),
]

CHECK = "[document.documentElement.scrollHeight,document.documentElement.scrollWidth,Math.round(Math.max(...[...document.querySelectorAll('body *')].map(e=>e.getBoundingClientRect().bottom))),Math.round(Math.max(...[...document.querySelectorAll('body *')].map(e=>e.getBoundingClientRect().right)))]"
def sheet(names, n):
    w, h, pad = 432, 540, 12; im = Image.new('RGB', (pad + (w + pad) * len(names), h + 2 * pad), '#111')
    for i, k in enumerate(names): im.paste(Image.open(os.path.join(DEST, k)).resize((w, h), Image.LANCZOS), (pad + i * (w + pad), pad))
    im.save(os.path.join(DEST, f'overzicht_{n}.jpg'), quality=88)
async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        async def shot(p, name): Image.open(io.BytesIO(await p.screenshot())).convert('RGB').save(os.path.join(DEST, name), quality=92)
        async def page(h, name):
            p = await br.new_page(viewport=dict(width=1080, height=1350)); f = f'{OUT}/{name}.html'; open(f, 'w').write(h)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(250); return p
        # AD 1: een lange chat, in overlappende stukken geknipt
        p = await page(ad1_html(), 'KR_1'); H = 1234
        its = await p.evaluate("[...document.querySelectorAll('#chat .it')].map(e=>[e.offsetTop,e.offsetHeight])")
        total = await p.evaluate("document.getElementById('chat').offsetHeight")
        starts = [0]
        while starts[-1] + H < total:
            s = starts[-1]; fit = [i for i, (t, hh) in enumerate(its) if t >= s - 1 and t + hh <= s + H]
            last = fit[-1]; nxt = its[last][0] if its[last][0] > s + 1 and its[last][1] < 420 else its[last + 1][0]
            starts.append(nxt)
        starts[-1] = min([t for t, hh in its if t >= total - H] + [starts[-1]])
        n1 = []
        for i, s in enumerate(starts):
            await p.evaluate(f"document.getElementById('chat').style.transform='translateY(-{s}px)'"); nm = f'KR_1_exen_rc_k{i+1:02d}.jpg'; await shot(p, nm); n1.append(nm)
        print('AD1 totaal', total, 'kaarten', len(starts), starts); await p.close(); sheet(n1, 1)
        for n, (cards, short) in enumerate([(AD2, 'dm_verzameling'), (AD3, 'rapport_vertrek')], 2):
            ns = []
            for i, h in enumerate(cards):
                nm = f'KR_{n}_{short}_k{i+1:02d}.jpg'; p = await page(h, nm[:-4]); c = await p.evaluate(CHECK); await shot(p, nm); await p.close(); ns.append(nm)
                print(nm, c, 'TE HOOG' if c[2] > 1350 or c[3] > 1080 else '')
            sheet(ns, n)
        await br.close()
asyncio.run(main())
