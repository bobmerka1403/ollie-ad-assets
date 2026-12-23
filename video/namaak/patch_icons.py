import sys
fn,name=sys.argv[1],sys.argv[2];s=open(fn).read()
def rep(a,b):
    global s
    assert a in s,a[:70];s=s.replace(a,b,1)
rep('''<div class="a" style="left:14px;top:590px;font-size:24px;font-weight:300;line-height:22px">+</div>''','''<svg class="a" style="left:12px;top:589px" width="24" height="24"><path d="M12 4v16M4 12h16" fill="none" stroke="#111" stroke-width="1.700" stroke-linecap="round"/></svg>
 <svg class="a" style="left:281px;top:589px" width="26" height="24" viewBox="0 0 26 24"><path d="M3 8.500a2 2 0 0 1 2-2h3l1.600-2.500h6.800L18 6.500h3a2 2 0 0 1 2 2V18a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/><circle cx="13" cy="13" r="3.600" fill="none" stroke="#111" stroke-width="1.600"/></svg>''')
rep('''<div class="a" style="left:318px;top:584px;width:32px;height:32px;border-radius:50%;background:#1daa53"></div>''','''<div class="a" style="left:316px;top:583px;width:34px;height:34px;border-radius:50%;background:#1daa53"><svg width="34" height="34"><rect x="14" y="8" width="6" height="11" rx="3" fill="#fff"/><path d="M11.300 16a5.700 5.700 0 0 0 11.400 0M17 21.700v3.300" fill="none" stroke="#fff" stroke-width="1.600" stroke-linecap="round"/></svg></div>''')
I=lambda d,c:f'<svg style="position:absolute;left:14px;top:13px" width="20" height="20" viewBox="0 0 20 20"><g fill="none" stroke="{c}" stroke-width="1.500" stroke-linecap="round" stroke-linejoin="round"><path d="{d}"/></g></svg>'
G,R,K='#1d9a55','#e0322b','#111'
rows=[('<div class="row" style="top:0;color:#111">Contact details','M3 4h14v12H3zM7.500 9a1.800 1.800 0 1 0 0-.010M4.800 13.500c.600-1.600 4.800-1.600 5.400 0M12.500 8h3M12.500 11h3',K),
('<div class="row g" style="top:0">Share contact','M10 12.500V2.500M6.500 6l3.500-3.500L13.500 6M5 9.500H4v8h12v-8h-1',G),
('<div class="row g" style="top:46px">Add to Favourites','M10 2.500l2.300 4.900 5.200.700-3.800 3.700.900 5.300L10 14.600l-4.600 2.500.900-5.300L2.500 8.100l5.200-.700z',G),
('<div class="row g" style="top:92px">Add to list','M3 5h9M3 10h9M3 15h6M15 11v6M12 14h6',G),
('<div class="row g" id="exr" style="top:138px">Export chat','M4 11v6h12v-6M10 13V3M6.500 6.500L10 3l3.500 3.500',G),
('<div class="row r" style="top:184px">Clear chat','M10 2.500a7.500 7.500 0 1 0 0 15a7.500 7.500 0 1 0 0-15M6.500 10h7',R),
(f'<div class="row r" style="top:0">Block {name}','M10 2.500a7.500 7.500 0 1 0 0 15a7.500 7.500 0 1 0 0-15M4.700 4.700l10.600 10.600',R),
(f'<div class="row r" style="top:46px">Report {name}','M7 11V3.500h7.500a1.500 1.500 0 0 1 1.500 1.700l-.800 4.500A1.500 1.500 0 0 1 13.700 11H11l.500 4a1.500 1.500 0 0 1-3 .300zM3.500 3.500V11',R)]
for a,d,c in rows:
    tag,txt=a.rsplit('>',1);rep(a,tag+'>'+I(d,c)+txt)
rep('.row{position:absolute;left:0;right:0;height:46px;font-size:15.2px;line-height:46px;padding-left:15px;','.row{position:absolute;left:0;right:0;height:46px;font-size:15.2px;line-height:46px;padding-left:46px;')
rep('.ln{position:absolute;left:15px;','.ln{position:absolute;left:46px;')
rep('border:1.500px solid #aaa;border-radius:3px;background:#fff"></div>','border:1.500px solid #aaa;border-radius:3px;background:#fff;font-size:8.500px;font-weight:700;color:#0a7aff;line-height:50px;text-align:center">ZIP</div>')
W=lambda d:f'<svg style="position:absolute;left:13px;top:13px" width="32" height="32" viewBox="0 0 32 32"><g fill="none" stroke="#fff" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"><path d="{d}"/></g></svg>'
rep('<span>AirDrop</span>',W('M16 19.500a1.600 1.600 0 1 0 0-.010M10.500 22a8 8 0 1 1 11 0M6.500 26a13.500 13.500 0 1 1 19 0')+'<span>AirDrop</span>')
rep('<span>Messages</span>','<svg style="position:absolute;left:13px;top:13px" width="32" height="32" viewBox="0 0 32 32"><path d="M16 5C9 5 4 9.300 4 14.800c0 3.200 1.800 6 4.600 7.800L7.500 27l5-2.800c1.100.300 2.300.400 3.500.400 7 0 12-4.300 12-9.800S23 5 16 5z" fill="#fff"/></svg><span>Messages</span>')
rep('<span>Mail</span>',W('M4 8h24v16H4zM4 9l12 9 12-9')+'<span>Mail</span>')
rep('<span>Notes</span>','<svg style="position:absolute;left:0;top:0" width="58" height="58"><path d="M12 28h34M12 37h34M12 46h24" stroke="#c9c9ce" stroke-width="1.600" fill="none"/></svg><span>Notes</span>')
rep('<div class="row" style="top:0;color:#111">Copy</div>','<div class="row" style="top:0;color:#111;padding-left:15px">Copy<svg style="position:absolute;right:14px;top:13px" width="20" height="20"><g fill="none" stroke="#111" stroke-width="1.500" stroke-linejoin="round"><path d="M7 6h9v11H7zM4 14V3h9"/></g></svg></div>')
rep('<div class="ln" style="top:46px"></div><div class="row" style="top:46px;color:#111">Save to Files</div>','<div class="ln" style="top:46px;left:15px"></div><div class="row" style="top:46px;color:#111;padding-left:15px">Save to Files<svg style="position:absolute;right:14px;top:13px" width="20" height="20"><g fill="none" stroke="#111" stroke-width="1.500" stroke-linejoin="round"><path d="M2.500 5h5l1.500 2h8.500v9h-15z"/></g></svg></div>')
import re
m=re.search(r'<div class="a" style="left:47px;top:586px[^>]*>Message</div>',s);assert m
s=s.replace(m.group(0),m.group(0)+'<svg class="a" style="left:242px;top:593px" width="18" height="18" viewBox="0 0 18 18"><path d="M11 16.500H5.500a4 4 0 0 1-4-4v-7a4 4 0 0 1 4-4h7a4 4 0 0 1 4 4V11zM11 16.500V13a2 2 0 0 1 2-2h3.500" fill="none" stroke="#111" stroke-width="1.500" stroke-linejoin="round"/></svg>',1)
a='<div class="full" id="chatS" style="background:#efe9df">';assert a in s
s=s.replace(a,a+'\n <div id="wall" style="position:absolute;left:0;top:0;width:360px;height:640px;opacity:.1"></div>',1)
js=open('/home/claude/namaak/v21/src/ad.html').read();i=js.rindex("{let r=11;const rnd");j=js.rindex('</script>')
k=s.rindex('</script>');s=s[:k]+'\n'+js[i:j]+s[k:]
open(fn,'w').write(s);print('ok')
