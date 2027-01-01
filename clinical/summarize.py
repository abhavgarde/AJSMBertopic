"""Reproduce clinical summaries without fitting embeddings or clusters. Run from the repository root."""
from pathlib import Path
import sys
import pandas as pd, numpy as np
R=Path('clinical')
a=pd.read_csv(R/'assignments.csv',dtype={'clinical_id':str})
raw=pd.read_csv('results/assignments.csv')
assert a.PMID.is_unique and len(a)==6664 and np.array_equal(a[['PMID','Year','model_id']],raw[['pmid','year','topic']])
a['topic']=a.clinical_id.astype(int)
assert (a.topic.eq(-1) & a.model_id.ge(0)).sum()==81 and a.topic.eq(-1).sum()==1505
assert (a.loc[a.model_id.isin([1,30]),'topic']==1).all()
assert (a.loc[a.model_id.eq(-1),'topic']==-1).all()
assert a.topic.nunique()==54 and not set(a.topic)&{16,30,55}
labs=a.drop_duplicates('topic').set_index('topic').clinical_label
d=a.rename(columns={'Year':'year'})[['year','topic']]
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
years = np.arange(2006, 2026)
counts = pd.crosstab(d.year, d.topic).reindex(years, fill_value=0)
n = counts.sum(axis=1).values
share = counts.div(n, axis=0) * 100
assert np.array_equal(n, pd.read_csv(Path('results/annual.csv')).eligible)
counts.to_csv(R / "counts.csv")
share.to_csv(R / "shares.csv")
x = years - years.mean()
X = sm.add_constant(x)
rows = []
for t in counts.columns:
    if t < 0:
        continue
    y = counts[t].values
    s = share[t].values
    fit = sm.OLS(s, X).fit()
    curve = sm.OLS(s, np.column_stack([X, x * x])).fit()
    mu = sm.GLM(y, X, family=sm.families.Poisson(), offset=np.log(n)).fit().fittedvalues
    alpha = max(1e-8, np.sum((y - mu) ** 2 - y) / np.sum(mu**2))
    nb = sm.GLM(
        y, X, offset=np.log(n), family=sm.families.NegativeBinomial(alpha=alpha)
    ).fit()
    rows.append(
        dict(
            topic=t,
            recent=y[-10:].sum() / y.sum(),
            slope=fit.params[1],
            low=fit.conf_int()[1, 0],
            high=fit.conf_int()[1, 1],
            p=fit.pvalues[1],
            p_curve=curve.pvalues[2],
            dispersion=alpha,
            log_rate=nb.params[1],
            p_nb=nb.pvalues[1],
        )
    )
r = pd.DataFrame(rows)
for suffix in ["", "_nb", "_curve"]:
    r["q" + suffix] = multipletests(r["p" + suffix], method="fdr_bh")[1]


def classify(b, q, recent):
    if q >= 0.05:
        return "Stable"
    if b < 0:
        return "Cold"
    return "Emerging" if recent >= 0.60 else "Hot"


r["class"] = [classify(a, b, c) for a, b, c in zip(r.slope, r.q, r.recent)]
r["nb_class"] = [classify(a, b, c) for a, b, c in zip(r.log_rate, r.q_nb, r.recent)]

r['n']=r.topic.map(d.topic.value_counts())
r['label']=r.topic.map(labs)
r['peak']=r.topic.map(counts.idxmax())
r['early']=r.topic.map(counts.iloc[:4].sum()/counts.sum())
r.to_csv(R/'trends.csv',index=False)
dom=pd.read_csv('labels.csv').set_index('topic').domain
v=a.loc[a.topic>=0].copy()
v['domain']=v.topic.map(dom)
v['decade']=np.where(v.Year<=2015,'2006–2015','2016–2025')
pd.crosstab(v.domain,v.decade).to_csv(R/'domains.csv')
print(r.groupby('class').n.agg(['size','sum']),len(v),sum(r['class']==r.nb_class),sum(r.q_curve<.05))
if '--terms' not in sys.argv:sys.exit(0)
# Recompute descriptors from saved vectors and fixed assignments only.
from sklearn.metrics import silhouette_score
from sklearn.feature_extraction.text import CountVectorizer
from itertools import combinations
import json
sys.path.insert(0,str(Path.cwd()))
from model import make,stop
P=Path('private')
docs=pd.read_json(P/'corpus.jsonl',lines=True)
assert docs.pmid.equals(a.PMID)
x=np.load(P/'complete.npy')
m=make()
m.topics_=a.topic.tolist()
m._extract_topics(pd.DataFrame({'Document':docs.title+'. '+docs.abstract,'Topic':a.topic,'ID':a.index}),embeddings=x)
terms=[]; reps=[]
for k,g in v.groupby('topic'):
 for word,score in m.topic_representations_[k]:terms.append((k,word,score))
 center=x[g.index].mean(0)
 for j in g.index[np.argsort(-(x[g.index]@center))[:15]]:reps.append((k,a.PMID[j],a.Year[j],a.Title[j]))
terms=pd.DataFrame(terms,columns=['topic','term','weight'])
terms.to_csv(R/'terms.csv',index=False)
pd.DataFrame(reps,columns=['topic','pmid','year','title']).to_csv(R/'representatives.csv',index=False)

words = sorted(set(terms.term))
x = CountVectorizer(
    stop_words=stop,
    token_pattern=r"(?u)\b[a-z][a-z]+\b",
    binary=True,
    vocabulary=words,
    ngram_range=(1, 2),
).fit_transform(docs.title + ". " + docs.abstract)
joint = (x.T @ x).toarray() / len(docs)
freq = joint.diagonal()
rows = []
for i, g in terms.groupby("topic"):
    vals = []
    for a, b in combinations([words.index(w) for w in g.term], 2):
        p = joint[a, b]
        vals.append(np.log(p / (freq[a] * freq[b])) / -np.log(p) if p > 0 else -1)
    rows.append(dict(topic=i, document_npmi=np.mean(vals)))
pd.DataFrame(rows).to_csv(R / "coherence.csv", index=False)

metrics={'document_npmi':float(np.mean([z['document_npmi'] for z in rows])),'diversity':len(words)/len(terms),'silhouette_5d':float(silhouette_score(np.load(P/'projection.npy')[v.index],v.topic,sample_size=5000,random_state=42))}
(R/'metrics.json').write_text(json.dumps(metrics,indent=2))
print(metrics)
