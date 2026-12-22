import cv2,subprocess,sys
f,y0,y1,x0,x1=sys.argv[1],*map(int,sys.argv[2:6])
im=cv2.imread(f)[y0:y1,x0:x1];im=cv2.resize(im,None,fx=3,fy=3);g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);_,t=cv2.threshold(g,120,255,cv2.THRESH_BINARY);cv2.imwrite('/tmp/o.png',t)
print(subprocess.run(['tesseract','/tmp/o.png','-','--psm','7','-c','tessedit_char_whitelist=0123456789,'],capture_output=True,text=True).stdout.strip())
