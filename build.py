"""Build semantic CSS and verify the intended opaque sRGB pairs."""
from pathlib import Path
import argparse
import json
import re
D = Path(__file__).resolve().parent
PAIRS = [("text","surface",4.5),("muted","surface",4.5),("on-action","action",4.5),("border","surface",3),("focus","surface",3)]
def luminance(hexcolor):
    if not re.fullmatch(r"#[0-9a-fA-F]{6}",hexcolor):raise ValueError(hexcolor)
    def linear(v):
        v=int(v,16)/255
        return v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4
    return sum(w*linear(hexcolor[i:i+2]) for w,i in zip((0.2126,0.7152,0.0722),(1,3,5)))
def ratio(a,b):
    lo,hi=sorted((luminance(a),luminance(b)))
    return (hi+0.05)/(lo+0.05)
def generate():
    palettes=json.loads((D/"tokens.json").read_text())
    css=[];results={}
    assert ratio("#000000","#ffffff")==21 and ratio("#abcdef","#abcdef")==1
    for theme,colors in palettes.items():
        css.append((":root" if theme=="light" else '[data-theme="dark"]')+" {")
        css.extend("  --ui-"+name+": "+color+";" for name,color in colors.items())
        css.append("}")
        for fg,bg,limit in PAIRS:
            value=ratio(colors[fg],colors[bg])
            if value<limit:raise ValueError(f"{theme} {fg}/{bg} below {limit}")
            results[f"{theme} {fg}/{bg}"]={"ratio":round(value,4),"minimum":limit}
    tw=['@theme inline {']+["  --color-"+k+": var(--ui-"+k+");" for k in palettes["light"]]+["}"]
    return {"tokens.css":"\n".join(css)+"\n","tailwind-v4.css":"\n".join(tw)+"\n","contrast.json":json.dumps(results,indent=2)+"\n"}
if __name__=="__main__":
    p=argparse.ArgumentParser()
    mode=p.add_mutually_exclusive_group()
    mode.add_argument("--check",action="store_true")
    mode.add_argument("--table",nargs=3,metavar=("TEXT","ODD_ROW","EVEN_ROW"),help="Check normal text on two opaque row fills")
    args=p.parse_args()
    if args.table:
        fg,odd,even=args.table
        try:ratios=[ratio(fg,bg) for bg in (odd,even)]
        except ValueError as exc:p.error(f"Expected a six-digit hex color: {exc}")
        for label,value in zip(("odd","even"),ratios):
            print(f"{label} {value:.4f}:1 {'PASS' if value>=4.5 else 'FAIL'}")
        raise SystemExit(0 if min(ratios)>=4.5 else 1)
    check=args.check
    if check:
        assert ratio("#767676","#ffffff")>=4.5>ratio("#777777","#ffffff")
    for name,text in generate().items():
        if check:
            if (D/name).read_text()!=text:raise SystemExit(name+" differs from build")
        else:(D/name).write_text(text,encoding="utf-8")
