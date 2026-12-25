# patch7.py : maakt IL_7_fights-man/src/ad.html. Video 7 is hetzelfde rapport als video 8, gezien vanuit de man;
# alle verschillen staan in ../IL_8_fights-woman/patch8.py (V7-takken en WAV). wa.html en wa.js staan ook daar.
import os,sys,runpy
sys.argv=['patch8.py','7']
runpy.run_path(os.path.dirname(os.path.abspath(__file__))+'/../IL_8_fights-woman/patch8.py',run_name='__main__')
