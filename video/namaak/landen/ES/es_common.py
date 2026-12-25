# Gedeelde ES-vervangingen voor de generaal-reeks (upload, lader, eindscherm, maten gemeten op Brandons ES-originelen).
class Doc:
    def __init__(s,p): s.p=p; s.s=open(p,encoding='utf-8').read()
    def R(s,a,b,n=1):
        assert s.s.count(a)==n,(a[:60],s.s.count(a)); s.s=s.s.replace(a,b)
    def opt(s,a,b):
        if a in s.s: s.s=s.s.replace(a,b); return True
        return False
    def save(s): open(s.p,'w',encoding='utf-8').write(s.s)
def common(d,file_label):
    R=d.R
    R('Drop your conversation here','Suelta tu chat aquí')
    R('or click to upload','o haz clic para elegirlo')
    R('Strong signal','Señal fuerte')
    R('Continue →','Continuar →')
    R('Your report is ready','Tu informe está listo')
    R('Read the report →','Leer el informe →')
    R('Every chat<br>hides a story.','Cada chat esconde<br>una historia.')
    R('Investigate yours.','Investiga el tuyo.')
    R("f<183?'Uploading…':'Checking messages…'","f<183?'Enviando…':'Comprobando los mensajes…'")
    R('<em>Page ${n} of 6</em>','<em>Página ${n} de 6</em>')
    i=d.s.index('<div class="lb">');j=d.s.index('</div>',i)
    d.s=d.s[:i]+'<div class="lb" style="left:-10px;width:180px">'+file_label+d.s[j:]
    # maten
    R('font-size:19.3px;letter-spacing:-.55px;line-height:26.3px','font-size:19.3px;letter-spacing:-.09px;line-height:26.3px')
    R('#up h3{position:absolute;left:0;right:0;top:17px;text-align:center;font-size:19.6px;font-weight:700;letter-spacing:-.45px','#up h3{position:absolute;left:0;right:0;top:16px;text-align:center;font-size:21.5px;font-weight:700;letter-spacing:-.2px')
    R('.m{position:absolute;border-radius:9px;background:#221e1a;color:#e9e5de;font-size:12.8px;','.m{position:absolute;border-radius:9px;background:#221e1a;color:#e9e5de;font-size:13.1px;font-weight:500;')
    R('.m.r{right:37px;border-radius:11px}.m.l{left:30px}','.m.r{right:33px;border-radius:11px}.m.l{left:35px}')
    R('font-size:15.3px;line-height:22px;font-weight:600;letter-spacing:-.1px}','font-size:16px;line-height:22px;font-weight:600;letter-spacing:-.1px}')
    R('font-weight:800;letter-spacing:-1.5px;white-space:nowrap','font-weight:800;letter-spacing:-.6px;white-space:nowrap')
    R('width="${big?38:31}" height="${big?38:31}"','width="${big?44:35}" height="${big?44:35}"')
    R("$('num').style.fontSize=(big?55:43)+'px';$('num').style.top=(big?38:48)+'px'","$('num').style.fontSize=(big?60:47)+'px';$('num').style.top=(big?33:44)+'px'")
    R('top:204px;font-size:29.5px;line-height:38.5px;letter-spacing:-1px','top:205.5px;font-size:32.5px;line-height:38.5px;letter-spacing:-.8px')
    R('top:299px;font-size:27.5px;line-height:38px;color:#ffe033;letter-spacing:-.9px','top:299px;font-size:32.3px;line-height:38px;color:#ffe033;letter-spacing:-.9px')
    R('top:413px;font-weight:400;font-size:13.4px','top:412px;font-weight:400;font-size:15.5px')
def block(d,start,end,new):
    i=d.s.index(start);j=d.s.index(end,i);d.s=d.s[:i]+new+d.s[j:]
