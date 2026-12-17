import re, os, urllib.request
css=open('/tmp/gf.css').read()
blocks=re.findall(r'/\*\s*([\w\-\[\]]+)\s*\*/\s*@font-face\s*\{(.*?)\}', css, re.S)
os.makedirs('assets/fonts', exist_ok=True)
out=[]
def pick(sub):
    return sub in ('latin','cyrillic','arabic')
for subset, body in blocks:
    if not pick(subset): continue
    fam=re.search(r"font-family:\s*'([^']+)'", body).group(1)
    wt=re.search(r"font-weight:\s*(\d+)", body).group(1)
    url=re.search(r"url\((https://[^)]+)\)", body).group(1)
    ur=re.search(r"unicode-range:\s*([^;]+);", body)
    slug=fam.lower().replace(' ','-')
    fn=f"{slug}-{wt}-{subset}.woff2"
    path=os.path.join('assets/fonts',fn)
    if not os.path.exists(path):
        req=urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=30) as r, open(path,'wb') as f:
            f.write(r.read())
    out.append(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{wt};font-display:swap;src:url('../fonts/{fn}') format('woff2');unicode-range:{ur.group(1).strip()};}}")
    print(fn, os.path.getsize(path))
open('assets/css/fonts.css','w').write("/* Self-hosted subsets: Inter, Playfair Display, IBM Plex Sans Arabic */\n"+"\n".join(out)+"\n")
print('faces:', len(out))
