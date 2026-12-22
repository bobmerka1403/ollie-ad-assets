import cv2,subprocess,sys
for i in range(int(sys.argv[1]),int(sys.argv[2])):
    im=cv2.imread(f'/home/claude/namaak/v1/f30/{i+1:04d}.jpg')[300:330,40:215];im=cv2.resize(im,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC);g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);_,t=cv2.threshold(g,140,255,cv2.THRESH_BINARY);cv2.imwrite('/tmp/o.png',t)
    print(i,repr(subprocess.run(['tesseract','/tmp/o.png','-','--psm','7'],capture_output=True,text=True).stdout.strip()))
