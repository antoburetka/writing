import json, sys, html, re
items=json.load(open(sys.argv[1]))
E=lambda s: html.escape(s, quote=True)
def date(meta):
    d=meta.split('·')[0].strip(); d=re.sub(r'\s*\(.*?\)','',d); return d
def year(meta):
    m=re.search(r'(20\d\d)',meta); return m.group(1) if m else ''
def title(t): return t.strip('«»')
poems=[c for c in items if c['kind']=='poems']
notes=[c for c in items if c['kind']=='notes']
for i,c in enumerate(poems): c['id']='p%02d'%(i+1)
for i,c in enumerate(notes): c['id']='n%d'%(i+1)

def listing(arr):
    out=[];cy=None
    for c in reversed(arr):
        y=year(c['meta'])
        if y!=cy:
            if cy is not None: out.append('</ol>')
            out.append(f'<h3>{y}</h3><ol>'); cy=y
        out.append(f'<li><a href="#{c["id"]}"><span>{E(title(c["title"]))}</span><time>{E(date(c["meta"]).replace(" "+y,""))}</time></a></li>')
    out.append('</ol>'); return '\n'.join(out)

def articles(arr):
    out=[]
    for i,c in enumerate(arr):
        prev=arr[i-1]['id'] if i>0 else None
        nxt=arr[i+1]['id'] if i<len(arr)-1 else None
        body=''.join(f'<p>{E(s) if s.strip() else "&nbsp;"}</p>' for s in c['stanzas'])
        nav=f'<nav class="pn">{"<a href=#%s>← раньше</a>"%prev if prev else "<span></span>"}<a href="#top">все</a>{"<a href=#%s>позже →</a>"%nxt if nxt else "<span></span>"}</nav>'
        out.append(f'<article id="{c["id"]}"><h2>{E(title(c["title"]))}</h2><time>{E(date(c["meta"]))}</time><div class="t">{body}</div>{nav}</article>')
    return '\n'.join(out)

tpl=open(sys.argv[2]).read()
page=(tpl.replace('{{POEMS}}',listing(poems)).replace('{{NOTES}}',listing(notes))
      .replace('{{ARTICLES}}',articles(poems)+'\n'+articles(notes))
      .replace('{{NP}}',str(len(poems))).replace('{{NN}}',str(len(notes))))
open(sys.argv[3],'w').write(page); print(len(page))
