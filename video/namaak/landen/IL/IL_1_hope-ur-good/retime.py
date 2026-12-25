# retime.py <off_clip.mp4> <uit.mp4>: zelfde officier-clip (v4-over-him/out/off_clip.mp4), alleen de volgorde van de beelden aangepast.
# Reden: in de clip slaat ze vanaf beeld ±62 de ogen neer tot het eind; comp_officer.py gebruikt voor band A beeld 0..103 en voor
# band B beeld 62..96, dus ze zou in het tweede shot de hele tijd omlaag kijken, terwijl Brandons officier recht in de camera staart.
# Hier: beeld 0..58 ongewijzigd (één keer knipperen), daarna langzaam terug van 58 naar 38 (ogen open). Geen nieuw beeldmateriaal.
import cv2,sys,subprocess,os,tempfile,shutil
c=cv2.VideoCapture(sys.argv[1]);v=[]
while 1:
    k,f=c.read()
    if not k:break
    v.append(f)
d=tempfile.mkdtemp()
for i in range(len(v)):
    t=i if i<=58 else max(38.0,58-(i-58)*.45)
    a=int(t);b=min(a+1,len(v)-1);w=t-a
    cv2.imwrite(f'{d}/{i:04d}.png',v[a] if w<.02 else cv2.addWeighted(v[a],1-w,v[b],w,0))
subprocess.check_call(['ffmpeg','-v','error','-y','-framerate','24','-i',d+'/%04d.png','-c:v','libx264','-crf','10','-pix_fmt','yuv420p',sys.argv[2]])
shutil.rmtree(d);print('ok',len(v))
