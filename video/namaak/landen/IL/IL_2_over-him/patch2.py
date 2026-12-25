# patch2.py: maakt IL_2_over-him/src/ad.html. Origineel 2 is in Israël op de officier na beeld voor beeld gelijk aan origineel 1
# (alle 748 frames vergeleken op 25-12: buiten de officier-banden alleen compressieruis), dus de inhoud komt uit patch1.py van IL_1.
import os,subprocess,sys
T=os.path.dirname(os.path.abspath(__file__))
subprocess.check_call([sys.executable,T+'/../IL_1_hope-ur-good/patch1.py',T])
