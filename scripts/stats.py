import json,os,urllib.request,collections,pathlib
from theme import *
q='''query($u:String!){user(login:$u){followers{totalCount}
contributionsCollection{contributionCalendar{totalContributions}}
repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){totalCount nodes{stargazerCount languages(first:10){edges{size node{name}}}}}}}'''
r=urllib.request.Request("https://api.github.com/graphql",json.dumps({"query":q,"variables":{"u":os.environ["GH_USER"]}}).encode(),{"Authorization":"bearer "+os.environ["GH_TOKEN"]})
u=json.load(urllib.request.urlopen(r))["data"]["user"]
repos=u["repositories"]; L=collections.Counter()
for n in repos["nodes"]:
    for x in n["languages"]["edges"]: L[x["node"]["name"]]+=x["size"]
items=[(u["contributionsCollection"]["contributionCalendar"]["totalContributions"],"contributions / year"),(repos["totalCount"],"public repos"),(sum(n["stargazerCount"] for n in repos["nodes"]),"stars"),(u["followers"]["totalCount"],"followers")]
b=''
for i,(v,l) in enumerate(items):
    x,y=36+(i%2)*350,62+(i//2)*96
    b+=t(x,y,str(v),44,(C,P,M,T)[i],'d')+t(x,y+30,l,20,D)
total=sum(L.values()) or 1
for i,(name,size) in enumerate(L.most_common(4)):
    y=240+i*40; c=(C,P,M,D)[i]; pct=size/total
    b+=t(36,y,name[:16],20)+f'<rect x="250" y="{y-13}" width="{max(4,340*pct):.0f}" height="12" fill="{c}"/>'+t(684,y,f"{pct:.0%}",20,D,'m','text-anchor="end"')
svg(pathlib.Path(__file__).parent.parent/"assets/stats.svg",400,b)
