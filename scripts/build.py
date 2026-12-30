from theme import *
import os,pathlib,urllib.parse
os.chdir(pathlib.Path(__file__).parent.parent)
# ---- edit these, then run: python scripts/build.py ----
NAME="Hello, This is Arimz-tech"
USER="your-username"
EMAIL="you@example.com"
LINKEDIN="https://www.linkedin.com/in/your-handle"
HEADER="assets/header.svg"
STACK={"Languages I code in":["Python","C","C++","Java"],"Security basics I'm building":["Networking","Linux command line","OWASP Top 10","Authentication and access control","Log analysis"]}
PROJECTS=[("secure-file-share","Secure File Share","Sharing files without sharing more than intended.",C),
("mini-soc-lab","Mini SOC Lab","A small lab for reading logs and spotting trouble.",P),
("network-change-watcher","Network Change Watcher","Noticing when something on a network changes.",M)]
# -------------------------------------------------------
if False:
    svg("assets/header.svg",280,'<g stroke="url(#n)" fill="none" opacity=".55">'+''.join(f'<path d="M360 150L{x} 280"/>' for x in range(-240,1000,80))+''.join(f'<path d="M0 {y}H720"/>' for y in (170,188,214,250))+'</g>'+t(360,100,"your header image goes here",22,D,'m','text-anchor="middle"'))
# minimal header: glitching name and one line
body=''.join(t(360,70,NAME,42,c,'d g','text-anchor="middle" style="animation-delay:%ss"'%d) for c,d in((C,0),(M,.08)))+t(360,70,NAME,42,T,'d','text-anchor="middle"')
# typing loop: edit LINES to change what gets typed (max about 48 characters each)
LINES=["Medipol University","Python, C, Java, Networking, Linux","English, Persian, Turkish, German","Recently built: Secure File Share"]
W=13.2; now=0.0; events=[]
for i,line in enumerate(LINES):
    for n in range(len(line)+1): events.append((now,i,n)); now+=.07
    now+=1.8
    for n in range(len(line)-1,-1,-1): events.append((now,i,n)); now+=.035
    now+=.4
times=";".join(f"{x/now:.5f}" for x,_,_ in events)
def anim(attr,vals): return f'<animate attributeName="{attr}" values="{";".join(vals)}" keyTimes="{times}" dur="{now:.2f}s" calcMode="discrete" repeatCount="indefinite"/>'
left=[360-(len(l)+2)*W/2 for l in LINES]
body+='<g class="live">'
for i,line in enumerate(LINES):
    x=left[i]+2*W
    body+=f'<clipPath id="c{i}"><rect x="{x}" y="88" height="34" width="0">'+anim("width",[f"{n*W:.1f}" if j==i else "0" for _,j,n in events])+f'</rect></clipPath><g clip-path="url(#c{i})">'+t(x,112,line,22,T,'m',f'textLength="{len(line)*W:.1f}"')+'</g>'
body+=f'<text y="112" font-size="22" fill="{C}" class="m">&gt;'+anim("x",[f"{left[j]:.1f}" for _,j,_ in events])+'</text>'
body+=f'<rect class="b" y="94" width="11" height="22" fill="{C}">'+anim("x",[f"{left[j]+(n+2)*W+2:.1f}" for _,j,n in events])+'</rect></g>'
body+=t(360,112,"> "+LINES[0],22,C,'m still','text-anchor="middle"')
body+='<path d="M24 24H70M24 24V56M696 126H650M696 126V94" stroke="url(#n)" stroke-width="2" fill="none"/>'
svg("assets/hero.svg",150,body,'.still{display:none}@media(prefers-reduced-motion:reduce){.live{display:none}.still{display:inline}}')
for key,title in [("stack","Toolkit"),("projects","On the workbench"),("stats","Signal"),("contact","Open a channel")]:
    svg(f"assets/t-{key}.svg",72,t(30,47,title,32,T,'d r')+f'<path class="f" d="M30 61H690" stroke="url(#n)" stroke-width="2" stroke-dasharray="180 14"/>',
        '.f{animation:f 9s linear infinite}@keyframes f{to{stroke-dashoffset:-194}}')
for slug,title,line,c in PROJECTS:
    svg(f"assets/p-{slug}.svg",150,f'<rect x="0" y="0" width="6" height="126" fill="{c}"/>'+t(34,52,title,34,T,'d')+t(34,90,line,20,D)+f'<circle class="b" cx="40" cy="120" r="5" fill="{c}"/>'+t(56,127,"recently built" if slug=="secure-file-share" else "in progress",18,c))
svg("assets/footer.svg",110,t(360,52,"Trust nothing. Stay curious.",28,"url(#n)",'d','text-anchor="middle"')+t(360,86,"end of transmission",18,D,'m','text-anchor="middle"'))
if not pathlib.Path("assets/stats.svg").exists():
    svg("assets/stats.svg",100,t(360,58,"Waiting for the first stats run.",22,D,'m','text-anchor="middle"'))
def img(src,alt): return f'<img src="{src}" width="100%" alt="{e(alt)}">'
def head(k,a): return f'\n<br>\n\n{img(f"assets/t-{k}.svg",a)}\n\n'
def badge(s,c): return f'<img src="https://img.shields.io/badge/{urllib.parse.quote(s)}-000000?style=for-the-badge&labelColor=000000&color={c[1:]}" alt="{s}">'
md=img(HEADER,"Header")+"\n\n"+img("assets/hero.svg",NAME+": "+". ".join(LINES))+"\n"
md+=head("stack","Toolkit")
for (k,v),c in zip(STACK.items(),(C,P)): md+=f"**{k}**<br>\n"+"\n".join(badge(s,c) for s in v)+"\n\n"
md+=head("projects","On the workbench")
for slug,title,line,c in PROJECTS: md+=f'<a href="https://github.com/{USER}/{slug}">{img(f"assets/p-{slug}.svg",title+": "+line)}</a>\n\n'
md+=head("stats","GitHub statistics")+img("assets/stats.svg","GitHub statistics")+"\n"
md+=head("contact","Contact")+f'<p align="center">\n<a href="mailto:{EMAIL}">{badge("Email",C)}</a>\n<a href="{LINKEDIN}">{badge("LinkedIn",P)}</a>\n<a href="https://github.com/{USER}?tab=repositories">{badge("Repositories",M)}</a>\n</p>\n\n'+img("assets/footer.svg","Trust nothing. Stay curious.")+"\n"
pathlib.Path("README.md").write_text(md)

# animated wrapper around your untouched header.png (crops only the empty top and bottom bars)
import base64
png=base64.b64encode(pathlib.Path("assets/header.png").read_bytes()).decode()
def dot(d): return f'<rect class="k" x="507" y="319" width="6" height="9" fill="#eafffa" style="animation-delay:{d}s"/>'
pathlib.Path("assets/header.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 85 1116 456" width="1116" height="456">
<style>.k{{opacity:0;animation:k 6s linear infinite}}@keyframes k{{0%{{opacity:0;transform:translate(0,0)}}8%{{opacity:1}}35%{{opacity:1;transform:translate(125px,-16px)}}45%,100%{{opacity:0;transform:translate(125px,-16px)}}}}
.w{{animation:w 9s linear infinite}}@keyframes w{{from{{transform:translateY(0)}}to{{transform:translateY(580px)}}}}
@media(prefers-reduced-motion:reduce){{.k,.w{{animation:none;opacity:0}}}}</style>
<defs><linearGradient id="v" x1="0" x2="0" y1="0" y2="1"><stop stop-color="#2ff5d8" stop-opacity="0"/><stop offset=".5" stop-color="#2ff5d8" stop-opacity=".07"/><stop offset="1" stop-color="#2ff5d8" stop-opacity="0"/></linearGradient></defs>
<image width="1116" height="627" href="data:image/png;base64,{png}"/>
<rect class="w" y="10" width="1116" height="60" fill="url(#v)"/>{dot(0)}{dot(.12)}{dot(.24)}</svg>''')
