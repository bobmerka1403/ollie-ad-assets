# fijnafstelling op het Italiaanse origineel (na patch6.py)
import sys,re,math
p=sys.argv[1];s=open(p,encoding='utf8').read()
def R(a,b):
    global s
    assert s.count(a)>=1,a[:60]
    s=s.replace(a,b,1)
def path(sign):
    pts=[];x=24.0
    while x<=328.01:
        y=72.5-sign*59.5*math.cos(math.pi*(x-24)/77); pts.append(f"{'M' if x==24 else 'L'}{x:.1f} {y:.1f}"); x+=2
    return ' '.join(pts)
R('.m.r{right:37px;border-radius:11px}.m.l{left:30px}','.m.r{right:34px;border-radius:11px}.m.l{left:35px}.m.w{width:254px}')
R("font-weight:700;color:#5fc7c9}","font-weight:700;color:#9e99ca}")
R("d.className='m '+(n?'l':'r');","d.className='m '+(n?'l':'r')+(w?' w':'');")
R("const X=w?15:0;","const X=w?18.5:0;");R("(w?15:0),0)","(w?18.5:0),0)")
R("const o=PER-6+(f<=340?(f-313)*4:27*4-32+(f-340)*17)","const o=PER-6+(f<=340?(f-313)*3.6+.8:88.7+(f-340)*16.71)")
R('width:160px;background:#2f6fdc','width:166px;margin-left:22px;background:#2f6fdc')
R('.yc{position:absolute;height:25px;font-size:17.5px','.yc{position:absolute;height:25px;font-size:18.1px')
R('<div class="chip" style="top:339px">','<div class="chip" style="top:341px;border-radius:9px;padding:0 12px">');R('style="left:200px;top:340px"','style="left:200px;top:342px"')
R('<div class="chip" style="top:387px">','<div class="chip" style="top:389px;border-radius:9px;padding:0 12px">');R('style="left:200px;top:388px"','style="left:200px;top:390px"')
R('left:16px;top:207px;width:320px;height:222px','left:18px;top:210px;width:322px;height:216px')
R('<span style="position:absolute;right:15px;top:0;font-size:15px">✈</span>','<svg style="position:absolute;right:16px;top:12px" width="14" height="14" viewBox="0 0 24 24"><path fill="#fff" d="M21 16v-2l-8-5V3.500a1.500 1.500 0 0 0-3 0V9l-8 5v2l8-2.500V19l-2 1.500V22l3.500-1 3.500 1v-1.500L13 19v-5.500z" transform="rotate(90 12 12)"/></svg>')
R('top:150px;border-top:1.5px dashed','top:160px;border-top:1.5px dashed')
for a in ('left:22px','left:128px','left:218px'):
    R(a+';top:160px',a+';top:176px');R(a+';top:173px',a+';top:190px')
R('<div class="p" style="top:453px">A marzo','<div class="p" style="top:458px">A marzo')
R('<div class="p" style="top:440px">Quattro','<div class="p" style="top:444px">Quattro')
R('<div class="p" style="top:472px;color:#9b9388">Abb','<div class="p" style="top:481px;color:#9b9388">Abb')
# golf: 2 perioden, bolletjes rijden mee op de punt van de lijn
s=re.sub(r'(<path id="w1" d=")[^"]*"',lambda m:m.group(1)+path(1)+'"',s,count=1)
s=re.sub(r'(<path id="w2" d=")[^"]*"',lambda m:m.group(1)+path(-1)+'"',s,count=1)
R('<svg class="a" style="left:0;top:250px" width="360" height="150">','<div class="a" style="left:24px;right:24px;top:259px;height:132px;border-top:1px solid #ece5d9;border-bottom:1px solid #ece5d9"><div class="a" style="left:0;right:0;top:43px;height:44px;border-top:1px solid #ece5d9;border-bottom:1px solid #ece5d9"></div></div><svg class="a" style="left:0;top:250px" width="360" height="150">')
R('<div class="a" style="left:303px;top:243px;','<div class="a" id="a1" style="left:303px;top:243px;');R('<div class="a" style="left:303px;top:362px;','<div class="a" id="a2" style="left:303px;top:362px;')
R("if(k==2){dash($('w1'),(f-515)/22);dash($('w2'),(f-515)/22);$('g2').style.display=f>=527?'block':'none';$('av').style.display=f>=537?'block':'none'}","if(k==2){const t=cl((f-514)/40.3,0,1),x=24+304*t,c=59.5*Math.cos(Math.PI*(x-24)/77);for(const[w,a,sg]of[['w1','a1',1],['w2','a2',-1]]){const el=$(w),n=el.getTotalLength();el.style.strokeDasharray=n;el.style.strokeDashoffset=n*(1-t);$(a).style.left=(x-22)+'px';$(a).style.top=(322.5-sg*c-22)+'px'}$('g2').style.display=f>=527?'block':'none';$('g2').style.opacity=kf(f,[[527,.3],[534,1]])}")
# foto: cirkel om de telefoon (rechtsonder)
R('<ellipse id="tc" cx="262" cy="240" rx="44" ry="27" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(-12 262 240)"/>','<ellipse id="tc" cx="281" cy="238" rx="40" ry="27" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(-14 281 238)"/>')
R('<div class="band" style="top:218px;height:203px">','<div class="band" style="top:218px;height:195px">')
# scanlijn: per frame gemeten op het Italiaanse origineel
s=re.sub(r'const SC=\[\[.*?\]\];','const SC=%s;'%'[[312,393],[313,382],[314,369],[315,354],[316,338],[317,321],[318,305],[319,288],[320,272],[321,259],[322,247],[323,238],[324,232],[325,230],[326,232],[327,238],[328,247],[329,259],[330,273],[331,288],[332,305],[333,322],[334,338],[335,354],[336,369],[337,382],[338,393],[339,402],[340,404],[341,231],[342,244],[343,269],[344,300],[345,334],[346,365],[347,390],[348,404],[349,404],[350,389],[351,363],[352,331],[353,297],[354,266],[355,243],[356,231],[357,234],[358,252],[359,279],[360,312],[361,345],[362,375],[363,397],[364,404],[365,400],[366,381],[367,352],[368,319],[369,286],[370,257],[371,237],[372,230],[373,239],[374,260],[375,290],[376,323],[377,356],[378,384],[379,402],[380,404],[381,395],[382,372],[383,341],[384,308],[385,275],[386,249],[387,233],[388,231],[389,245],[390,270],[391,301],[392,335],[393,366],[394,391],[395,402],[396,404],[397,388],[398,362],[399,330],[400,296],[401,265],[402,242],[403,231]]',s,count=1)
open(p,'w',encoding='utf8').write(s)
