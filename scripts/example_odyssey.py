"""Regression example, not a composition template for every topic."""
from pathlib import Path
import json, argparse, shutil
from geometry import samples as sample, transfer
from render_svg import render
parser=argparse.ArgumentParser()
parser.add_argument('--output',type=Path,required=True)
ROOT=parser.parse_args().output.resolve()
ROOT.mkdir(parents=True,exist_ok=False)
parts=[];params={}
def ink(name,start,segments):
    d,env=transfer(sample(start,segments))
    parts.append(f'<path d="{d}" fill="#141413"/>')
    params[name]=env
def ivory(d):parts.append(f'<path d="{d}" fill="#FAF9F5"/>')

# A single square sail and upturned hull distinguish an ancient voyage.
ink('mast',(187,76),[((185,119),(190,181),(188,239))])
ivory('M 133,94 C 174,89 216,94 251,90 C 247,121 262,157 249,190 C 217,185 172,197 137,188 C 148,155 145,120 133,94 Z')
ink('yard',(122,93),[((162,89),(212,94),(263,89))])
ink('sail_left',(133,103),[((140,127),(144,155),(137,181))])
ivory('M 86,230 C 147,241 222,243 293,226 L 321,204 C 312,240 292,266 263,274 C 215,285 158,284 120,269 C 103,260 92,245 86,230 Z')
ink('hull',(79,219),[((87,244),(100,263),(124,272)),((158,286),(222,284),(263,274)),((289,265),(309,245),(319,220)),((325,206),(322,196),(313,196))])
ink('gunwale',(88,231),[((144,239),(216,246),(292,228))])
for i,(x,y) in enumerate([(151,251),(191,253),(230,250)]):
    ink('oar'+str(i),(x,y),[((x-7,y+11),(x-16,y+27),(x-27,y+39))])
# One sea gesture with an unequal crest, no decorative inventory of waves.
ink('sea',(61,313),[((88,322),(113,303),(135,310)),((159,318),(180,323),(203,310)),((224,299),(234,288),(251,295)),((271,302),(275,322),(301,315)),((320,309),(332,294),(344,297))])
svg='<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1200" viewBox="0 0 1200 1200"><title>奥德赛 · 海上归途</title><rect width="1200" height="1200" fill="#BCD1CA"/><g transform="translate(190,205) scale(2)">'+''.join(parts)+'</g></svg>'
p=ROOT/'illustration.svg';p.write_text(svg,encoding='utf-8')

render(p,ROOT/'preview.png')
(ROOT/'parameters.json').write_text(json.dumps(params,indent=2),encoding='utf-8')
(ROOT/'review.md').write_text('Regression example; all visual criteria: not checked. User acceptance is not implied.\n',encoding='utf-8')
# Include a runnable source bundle; imports and fixture paths remain relative.
package=Path(__file__).resolve().parent.parent
for rel in ['scripts/example_odyssey.py','scripts/geometry.py','scripts/render_svg.py','scripts/requirements.txt','assets/line-calibration-parameters.json']:
    target=ROOT/rel
    target.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(package/rel,target)
print(ROOT)
