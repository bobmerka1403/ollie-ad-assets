import sys,re
src=open(sys.argv[1],encoding='utf8').read()
def rep(a,b,n=1):
    global src
    assert src.count(a)>=1,a[:60]
    src=src.replace(a,b) if n==0 else src.replace(a,b,n)
KR="'Inter','Noto Sans CJK KR','Noto Color Emoji',sans-serif"
rep('<html>','<html lang="ko">')
rep("font-family:'Inter','Noto Color Emoji',sans-serif",f"font-family:{KR}")
rep("#hook{position:absolute;left:0;right:0;top:99.8px;text-align:center;color:#fff;font-family:Inter;font-weight:700;font-size:19.3px;letter-spacing:-.55px;line-height:26.3px",
    f"#hook{{position:absolute;left:0;right:0;top:98.6px;text-align:center;color:#fff;font-family:{KR};font-weight:700;font-size:19.6px;letter-spacing:-.9px;line-height:26.4px")
rep("#up h3{position:absolute;left:0;right:0;top:17px;text-align:center;font-size:19.6px;font-weight:700;letter-spacing:-.45px","#up h3{position:absolute;left:0;right:0;top:15px;text-align:center;font-size:20.5px;font-weight:700;letter-spacing:-.9px")
rep(".h{position:absolute;left:24px;font-family:Gara;font-weight:500;white-space:nowrap;-webkit-text-stroke:.6px #1d1a17;letter-spacing:-.4px;font-size:35px;line-height:33px}",
    f".h{{position:absolute;left:24px;font-family:{KR};font-weight:900;white-space:nowrap;letter-spacing:.4px;font-size:30px;line-height:33px;color:#111}}")
rep(".p{position:absolute;left:24px;font-size:14.9px;line-height:23.4px;letter-spacing:-.05px",".p{position:absolute;left:24px;font-size:15px;line-height:23.4px;letter-spacing:.15px")
rep(".lab{position:absolute;font-size:14px;font-weight:600;",".lab{position:absolute;font-size:15px;font-weight:500;letter-spacing:0;")
rep(".chip{position:absolute;left:24px;height:27px;border-radius:5px;background:#e9e4da;font-size:13.6px;line-height:27px;padding:0 9px;",".chip{position:absolute;left:24px;height:30px;border-radius:6px;background:#e9e4da;font-size:14.8px;line-height:29px;padding:0 10px;letter-spacing:-.4px;")
rep(".yc{position:absolute;height:25px;font-size:17.5px;font-weight:800;line-height:25px;padding:0 5px;white-space:nowrap;letter-spacing:-.4px}",".yc{position:absolute;height:28px;font-size:18px;font-weight:900;line-height:27px;padding:0 5px;white-space:nowrap;letter-spacing:-.2px;color:#111}")
rep("#st{left:0;right:0;top:214px;text-align:center;color:#fff;font-size:15.3px;line-height:22px;font-weight:600;letter-spacing:-.1px}","#st{left:0;right:0;top:213px;text-align:center;color:#fff;font-size:15.6px;line-height:22px;font-weight:700;letter-spacing:-.6px}")
rep(".m{position:absolute;border-radius:9px;background:#221e1a;color:#e9e5de;font-size:12.8px;line-height:15px;white-space:nowrap;padding:4.5px 9px 5px}",".m{position:absolute;border-radius:9px;background:#221e1a;color:#e9e5de;font-size:13.2px;line-height:15px;letter-spacing:-.3px;white-space:nowrap;padding:4.5px 9px 5px}")
rep("#end{position:absolute;inset:0;background:#000;color:#fff;text-align:center;font-family:Inter;font-weight:700}",f"#end{{position:absolute;inset:0;background:#000;color:#fff;text-align:center;font-family:{KR};font-weight:700}}")
exec(open(''+__import__('os').path.dirname(__file__)+'/gezamenlijk.py',encoding='utf8').read())
exec(open(sys.argv[2],encoding='utf8').read())
open(sys.argv[3],'w',encoding='utf8').write(src)
