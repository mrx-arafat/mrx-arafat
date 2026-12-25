"""Film an animated SVG into PNG frames, exactly one seamless loop long.
Usage: film.py in.svg outdir T fps [start end]   (seconds; frame files are numbered over the whole loop)"""
import sys,os
from playwright.sync_api import sync_playwright
FLAGS=["--no-sandbox"]
SEEK="""([t,T,RS])=>{for(const a of document.getAnimations()){const g=a.effect.getTiming();let c=g.duration;if(g.direction==='alternate')c*=2;
 const k=Math.max(1,Math.round(T/c));a.pause();const q=a.animationName==='rain'?Math.floor(t/T*RS+1e-6)*T/RS:t;a.currentTime=q*k*c/T}}"""   # every side loop fits a whole number of times
RAIN=float(os.environ.get('RAIN',6))   # falling code ticks this many times a second
def film(src,out,T,fps,t0=0,t1=None):
    os.makedirs(out,exist_ok=True); N=round(T*fps)
    svg=open(src).read()
    import re; W,H=map(int,re.search(r'width="(\d+)" height="(\d+)"',svg).groups())
    with sync_playwright() as p:
        b=p.chromium.launch(channel="chrome",args=FLAGS); pg=b.new_page(viewport={"width":W,"height":H},device_scale_factor=2)
        pg.set_content("<style>body{margin:0}svg{display:block}</style>"+svg)
        for i in range(round(t0*fps),round((t1 or T)*fps)):
            pg.evaluate(SEEK,[i/N*T*1000,T*1000,round(T*RAIN)]); pg.screenshot(path=f"{out}/{i:04d}.png",omit_background=True)
        b.close()
if __name__=='__main__':
    a=sys.argv; film(a[1],a[2],float(a[3]),int(a[4]),*(map(float,a[5:7])))
