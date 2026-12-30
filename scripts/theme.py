import base64,pathlib
from html import escape as e
F=pathlib.Path(__file__).parent/'fonts'
def face(n,f):
    p=F/f
    return f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{base64.b64encode(p.read_bytes()).decode()})}}" if p.exists() else ''
C,P,M,T,D='#2ff5d8','#22c55e','#b8ffe9','#dcefe6','#7f9c8e'
def t(x,y,s,size=22,fill=T,cls='m',extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" class="{cls}" {extra}>{e(s)}</text>'
def svg(path,h,body,css=''):
    pathlib.Path(path).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 {h}" width="720" height="{h}">
<style>{face('D','d.woff2')}{face('M','m.woff2')}
.d{{font-family:D,Trebuchet MS,sans-serif}}.m{{font-family:M,Consolas,monospace}}
.r{{animation:r 1.4s steps(30) both}}@keyframes r{{from{{clip-path:inset(0 100% 0 0)}}to{{clip-path:inset(0 0 0 0)}}}}
.b{{animation:b 1.2s steps(1) infinite}}@keyframes b{{50%{{opacity:0}}}}
.g{{opacity:0;animation:g 7s steps(1) infinite}}@keyframes g{{91%{{opacity:.8;transform:translate(-4px,0)}}93%{{opacity:.8;transform:translate(4px,1px)}}95%{{opacity:0}}}}
{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<defs><linearGradient id="n" gradientUnits="userSpaceOnUse" x1="0" x2="720" y1="0" y2="0"><stop stop-color="{C}"/><stop offset=".7" stop-color="{P}"/><stop offset="1" stop-color="{M}"/></linearGradient>
<pattern id="s" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#fff" opacity=".025"/></pattern></defs>
<path d="M0 0H696L720 24V{h}H24L0 {h-24}Z" fill="#000000"/>{body}<rect width="720" height="{h}" fill="url(#s)"/></svg>''')
