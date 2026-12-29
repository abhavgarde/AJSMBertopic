from collect import R, json
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

d = pd.read_csv(R / "screen.csv")
n = sum(int(q["count"]) for q in json.loads((R / "search.json").read_text()))
counts = d.reason.value_counts()
assert set(counts.index) <= set("missing type short duplicate included".split())
fig, ax = plt.subplots(figsize=(9, 9))
fig.subplots_adjust(0, 0, 1, 1)
ax.set(xlim=(0, 100), ylim=(0, 100))
ax.axis("off")
ink = "#143149"
teal = "#006D68"


def label(x, y, s, size=11, color=ink, bold=False):
    ax.text(
        x,
        y,
        s,
        fontsize=size,
        color=color,
        va="center",
        weight="bold" if bold else "normal",
    )


label(5, 95, "AMERICAN JOURNAL OF SPORTS MEDICINE     /     2006–2025", 11, teal, True)
label(5, 89, "Selection of publications for topic modeling", 21, ink, True)
label(
    5,
    84,
    "PubMed  •  Two 10-year searches  •  Journal issue year  •  English-language abstracts",
    11,
)
for i, (stage, reason, lost) in enumerate(
    [
        ("PubMed search hits", "Repeated PMIDs across searches", n - len(d)),
        ("Unique PubMed records", "No abstract text", counts.missing),
        ("Records with abstracts", "16 errata and 1 comment", counts.type),
        ("Eligible publication types", "Abstract under 50 words", counts.short),
        ("Length requirement met", "Same DOI and normalized title", counts.duplicate),
        ("Publications for BERTopic", "", 0),
    ]
):
    y = 75 - 10 * i
    ax.add_patch(
        FancyBboxPatch(
            (5, y - 3.6),
            49,
            7.2,
            boxstyle="round,pad=0.2,rounding_size=1",
            fc=teal if i == 5 else "#E7F1F4",
            ec="none",
        )
    )
    color = "white" if i == 5 else ink
    label(7, y, stage, 12, color, True)
    label(45, y, f"{n:,}", 13, color, True)
    if i < 5:
        ax.annotate(
            "",
            (29, y - 6.4),
            (29, y - 3.6),
            arrowprops=dict(arrowstyle="->", color=ink),
        )
        ax.plot([54, 58], [y, y], color="#90A8B4")
        label(59, y, f"−{lost}", 11, "#9F422D", True)
        label(65, y, reason, 10)
        n -= lost
assert n == counts.included
label(5, 16, "ANALYSIS", 10, teal, True)
label(
    5,
    12,
    "Title + abstract   →   PubMedBERT   →   UMAP   →   HDBSCAN   →   Topic keywords",
    12,
    ink,
    True,
)
label(
    5,
    8,
    "Annual shares include unclustered publications in the denominator. Trends use all 20 years.",
    10,
)
label(
    5,
    4,
    "Retrieved "
    + json.loads((R / "search.json").read_text())[0]["date"]
    + "   •   All unique records passed journal, year and language checks.",
    9,
)
for ext in ["png", "pdf"]:
    fig.savefig(R / ("01_flow." + ext), dpi=200)
