"""Rebuild the illustrated proof from a checked five-vertex example."""
import argparse
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VERTICES = {"m":[-1.6,0.00,-0.04],"v":[-.68,.13,.42],"p":[.14,-.70,.36],
            "a":[.20,.79,-.14],"c":[1.19,.02,-.12]}
EDGES = [("m","v"),("v","p"),("v","a"),("c","p"),("c","a"),("p","a")]
ORDER = "vcpam"
STAGES = [
    {"title":"Keep the two observed labels","detail":["p is positive.  m is negative.","c sees p and avoids m."],"focus":"pc","core":"p","pack":"","chosen":"","arrows":[],"result":"Stored sample:  p+    m−"},
    {"title":"The first pack is blocked","detail":["The pack contains v alone.","Its residual {v,a} meets c’s at a."],"focus":"av","core":"p","pack":"v","chosen":"","arrows":[["v","a"],["c","a"]],"result":"Working set:  {p}"},
    {"title":"Infer a without storing it","detail":["Stored m points directly to v.","A local index in {v,a} picks a."],"focus":"a","core":"pa","pack":"v","chosen":"","arrows":[["m","v"],["v","a"]],"result":"Working set:  {p,a}"},
    {"title":"Reuse the same negative","detail":["The new residuals are {v} and {c}.","m names v. Its successor is c."],"focus":"c","core":"pa","pack":"vc","chosen":"","arrows":[["m","v"]],"result":"Ordered pack:  v, c"},
    {"title":"Return the true neighborhood","detail":["N[c] contains exactly c, p and a.","It includes p and excludes m."],"focus":"cpa","core":"pa","pack":"","chosen":"cpa","arrows":[["c","p"],["c","a"]],"result":"Output:  N[c] = {c,p,a}"}]
def validate():
    out={v:{v} for v in ORDER}
    closed={v:{v} for v in ORDER}
    for u,v in EDGES:
        out[u].add(v); closed[u].add(v); closed[v].add(u)
    def packing(core):
        taken=set(); group=[]
        for v in ORDER:
            r=out[v]-core
            if core<=out[v] and r and not r&taken:
                taken.update(r); group.append(v)
        return group
    assert max(len(s)-1 for s in out.values())==2
    assert next(v for v in ORDER if "p" in closed[v] and "m" not in closed[v])=="c"
    assert packing({"p"})==["v"]
    assert out["v"]-{"p"}=={"v","a"} and (out["v"]&out["c"])-{"p"}=={"a"}
    assert out["m"]-{"m"}=={"v"}
    assert packing({"p","a"})==["v","c"] and closed["c"]=={"c","p","a"}

def make_frame(step,theta,font_path):
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new("RGB",(960,490),"#faf7ee")
    d=ImageDraw.Draw(im); scene=STAGES[step]
    def text(pos,value,size,color="#203b42"):
        d.text(pos,value,font=ImageFont.truetype(font_path,size),fill=color)
    def project(v):
        x,y,z=VERTICES[v]
        return (254+139*(x*math.cos(theta)+z*math.sin(theta)),252-125*y+22*(x*math.sin(theta)-z*math.cos(theta)))
    text((32,18),"A closed neighborhood from two labels",32)
    text((34,69),"Positive  p+     Negative  m−",19,"#456468")
    d.rounded_rectangle((27,107,466,397),16,fill="#edf0e6")
    d.line([(489,113),(489,390)],fill="#c9d4c8",width=2)
    for u,v in EDGES:
        x,y=project(u); X,Y=project(v); mag=math.hypot(X-x,Y-y)
        dx,dy=(X-x)/mag,(Y-y)/mag
        h=([u,v] in scene["arrows"]); col="#a14e37" if h else "#7c9791"
        tip=(X-19*dx,Y-19*dy)
        d.line([(x+17*dx,y+17*dy),tip],width=5 if h else 3,fill=col)
        d.polygon([tip,(tip[0]-10*dx+4*dy,tip[1]-10*dy-4*dx),
                   (tip[0]-10*dx-4*dy,tip[1]-10*dy+4*dx)],fill=col)
    for v in ORDER:
        x,y=project(v)
        if v in scene["core"]:
            d.ellipse([x-22,y-22,x+22,y+22],outline="#d29e39",width=3)
        if v in scene["chosen"]: col="#1d7064"
        elif v=="m":col="#a34c39"
        elif v=="p":col="#1d7064"
        else:col="#415a63"
        d.ellipse([x-15,y-15,x+15,y+15],fill=col)
        d.text((x,y-1),v,anchor="mm",font=ImageFont.truetype(font_path,21),fill="white")
    text((512,135),scene["title"],25)
    for j,s in enumerate(scene["detail"]):text((512,199+37*j),s,21)
    text((512,302),scene["result"],21,"#157267")
    for i in range(5):
        d.rounded_rectangle((34+i*37,420,64+i*37,426),3,fill="#147667" if i==step else "#c6d3c9")
    text((34,449),"Gold ring: shared working set F.   Arrows: the fixed orientation.",18,"#456468")
    return im

def main():
    validate()
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("--font",required=True)
    args=ap.parse_args()
    frames=[]
    for i in range(75):
        frames.append(make_frame(i//15,.12+.36*math.sin(2*math.pi*i/75),args.font))
    frames[0].save(ROOT/"guide.gif",save_all=True,append_images=frames[1:],duration=210,loop=0,optimize=True)
    content={"vertices":VERTICES,"edges":EDGES,"stages":STAGES}
    (ROOT/"explore.html").write_text((ROOT/"viewer-template.html").read_text().replace("/*MODEL*/null",json.dumps(content,ensure_ascii=False)))
if __name__=="__main__":main()
