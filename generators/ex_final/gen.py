exec(open('data.py').read())
src=open('/home/claude/imsg_mix/gen.py').read().split("\nADS = {")[0]
g={}; exec(src,g)
SNAP='<div style="position:absolute;left:0;right:0;top:284px;background:rgba(70,70,74,.82);color:#fff;font-size:50px;font-weight:500;text-align:center;padding:24px 30px;z-index:9">{t}</div>'
for k,name,ini,op,head,body,hl,q,a,t in EN['V']:
    h=g['imsg'](name,ini,[('pad',)]*3+[('gap',),('me',op),('card',head,body,hl),('sg',),('me',q),('sg',),('them',a),('ty',)])
    h=h.replace('<div class="fade">',SNAP.format(t=g['E'](EN['cap']))+'<div class="fade">')
    open(f'out/US_{k}.html','w').write(h)
