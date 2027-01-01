"""Build the standalone AJSM review page from public clinical tables."""
from pathlib import Path
from html import escape as e
import csv,sys,collections
b=Path(__file__).resolve().parent
def read(n):return list(csv.DictReader(open(b/(n+'.csv'),encoding='utf8')))
a={x['PMID']:x for x in read('assignments')}
t=read('trends')
rep=collections.defaultdict(list);terms=collections.defaultdict(list);moves=collections.defaultdict(list)
for x in read('representatives'):rep[x['topic']].append(x['pmid'])
for x in read('terms'):terms[x['topic']].append(x['term'])
for x in read('changes'):moves[x['clinical_id']].append(x['PMID'])
url='https://github.com/abhavgarde/AJSMBertopic/blob/main/clinical/'
page="""<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>AJSM topic review, 2006–2025</title>
<style>body{max-width:1000px;margin:36px auto;padding:0 20px;color:#17364a;font:16px/1.55 system-ui}details{border-top:1px solid #bac6cc;padding:13px 0}summary{cursor:pointer;font-weight:600}a{color:#00675c}small{color:#436275;display:block}li{margin:8px 0}button{cursor:pointer;padding:7px 14px;margin:10px 8px 18px 0}input{font:inherit;border:1px solid #91aab8;border-radius:5px;padding:9px;width:95%}h1{line-height:1.2}h3{font-size:1rem}mark{background:#fff0c9}h2{margin-top:1.6em}</style>
<h1>AJSM topic review, 2006–2025</h1>
<strong>53 clinical groups · 795 representative articles · 5,166 grouped articles</strong>
<p>Group 01 combines the 390 systematic reviews and meta-analyses in Topic 01 with the 45 return-to-sport reviews in Topic 30. Articles from Topics 16 and 55 have been redistributed. The group numbers preserve the original IDs.</p>
<p>Each group lists the 15 articles closest to its revised centroid, followed by any additional transfers. Highlighted notes identify the original topic. The final section lists 74 articles outside these groups. The 1,424 originally unclustered articles remain unclustered.</p>
"""+f'<p><a href="{url}AJSM_Manuscript.docx">Manuscript</a> · <a href="{url}changes.csv">Article transfers</a> · <a href="{url}assignments.csv">All 6,664 articles</a> · <a href="{url}figures/Figure_6.pdf">Clinical domains</a></p>'+"""
<input type="search" placeholder="Find a displayed article, PMID or group" aria-label="Search displayed articles"><br>
<button onclick="toggleAll(true)">Expand all</button><button onclick="toggleAll(false)">Collapse all</button><span id="found" aria-live="polite"></span>"""
seen=set()
def articles(ids,k):
 out='<ol>'
 for p in ids:
  assert p not in seen and a[p]['clinical_id']==k
  seen.add(p);x=a[p];old=x['model_id']
  note=f'<small><mark>From Topic {int(old):02} · {e(x["placement_source"])}</mark></small>' if k!=old else ''
  out+=f'<li><a target="_blank" rel="noopener" href="https://pubmed.ncbi.nlm.nih.gov/{p}/">{p}</a>　{e(x["Title"])} ({x["Year"]}){note}</li>\n'
 return out+'</ol>'
for r in t:
 k=r['topic'];assert len(rep[k])==15 and len(terms[k])==10
 page+=f'<details><summary>{int(k):02}　{e(r["label"])} · {r["n"]} articles · {r["class"]}</summary><p>{e(" | ".join(terms[k]))}</p><h3>Representative articles</h3>'+articles(rep[k],k)
 more=[p for p in moves[k] if p not in rep[k]]
 if more:page+='<h3>Additional transfers</h3>'+articles(more,k)
 page+='</details>'
page+='<h2>Additional clinical labels</h2><p>These articles contribute to annual publication totals and have no separate trend tests.</p>'
for k in sorted(moves):
 if k.isdigit():continue
 page+=f'<details><summary>{e(a[moves[k][0]]["clinical_label"])} · {len(moves[k])}</summary>'+articles(moves[k],k)+'</details>'
assert set(x['PMID'] for x in read('changes'))<=seen
page+='''<script>
const groups=[...document.querySelectorAll('details')];
function toggleAll(open){groups.forEach(g=>g.open=open)}
document.querySelector('input').oninput=function(){
let q=this.value.trim().toLowerCase(),n=0;
for(const g of groups){
let all=g.firstElementChild.textContent.toLowerCase().includes(q),hits=0;
for(const li of g.querySelectorAll('li')){li.hidden=!all&&!li.textContent.toLowerCase().includes(q);if(!li.hidden)hits++}
for(const h of g.querySelectorAll('h3'))h.hidden=!h.nextElementSibling.querySelector('li:not([hidden])');
g.hidden=!hits;g.open=!!q&&!!hits;n+=hits}
document.getElementById('found').textContent=q?n+' matches':''}
</script></html>'''
Path(sys.argv[1]).write_text(page,encoding='utf8')
print(len(seen),'unique displayed articles')
