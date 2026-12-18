import xml.etree.ElementTree as ET, json, sys, re
r=ET.parse(sys.argv[1]).getroot()
def T(p): return ''.join((e.text or '') if e.tag=='text' else ('\n' if e.tag in('br','hardBreak') else '') for e in p.iter() if e is not p and e.tag in ('text','br','hardBreak'))
def ital(p): return ' '.join((e.text or '') for e in p.iter('italic'))
items=[];cur=None;section='poems';started=False
for p in r:
    h=p.attrib.get('heading')
    t=T(p)
    if h=='2' and t.strip()=='Под вопросом':
        section='notes';cur=None;continue
    if h in('2','3') and (section=='poems' and h=='2' or section=='notes' and h=='3'):
        cur={'title':t.strip(),'meta':'','stanzas':[],'kind':section};items.append(cur);started=True;continue
    if not started or cur is None: continue
    it=ital(p)
    if it and not cur['stanzas'] and not cur['meta']:
        cur['meta']=it.strip();continue
    cur['stanzas'].append(t.rstrip())
for c in items:
    while c['stanzas'] and not c['stanzas'][0].strip(): c['stanzas'].pop(0)
    while c['stanzas'] and not c['stanzas'][-1].strip(): c['stanzas'].pop()
items=[c for c in items if c['stanzas']]
json.dump(items,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(sum(c['kind']=='poems' for c in items), sum(c['kind']=='notes' for c in items))
for c in items: print(c['kind'],c['title'],'|',c['meta'])
