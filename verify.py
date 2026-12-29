from collect import R, json
import pandas as pd, numpy as np

d = pd.read_csv(R / "screen.csv")
q = json.loads((R / "search.json").read_text())
assert set(d.pmid) == {int(i) for block in q for i in block["idlist"]}
assert d.pmid.is_unique and len(d) == 7682
c = d.query("reason=='included'")
assert c.doi.notna().all() and c.doi.is_unique and len(c) == 6664
assert c.combined_pass.all() and c.words.min() >= 50
assert d.query("reason=='duplicate'").pmid.tolist() == [28075145]
a = pd.read_csv(R / "assignments.csv")
assert a[["pmid", "year"]].equals(c[["pmid", "year"]].reset_index(drop=True))
s = pd.read_csv(R / "shares.csv", index_col=0)
assert np.allclose(s.sum(axis=1), 100) and list(s.index) == list(range(2006, 2026))
t = pd.read_csv(R / "trends.csv")
assert t.n.sum() + a.topic.eq(-1).sum() == len(c)
assert t.q.between(0, 1).all() and t.q_nb.between(0, 1).all()
assert np.allclose(t.slope, [np.polyfit(s.index, s[str(i)], 1)[0] for i in t.topic])
assert len(pd.read_csv(R / "representatives.csv")) == 5 * len(t)
print(
    "Verified screening, year denominators, topic assignments, slopes and adjusted tests."
)
