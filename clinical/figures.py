from pathlib import Path
import pandas as pd,numpy as np,matplotlib.pyplot as plt,json
from matplotlib.patches import Patch
from matplotlib.colors import ListedColormap
from matplotlib import font_manager
for font in ['Arial','Arial Bold']:
 font_manager.fontManager.addfont('/System/Library/Fonts/Supplemental/'+font+'.ttf')
plt.rcParams.update({'font.family':'Arial','font.size':8.2,'axes.edgecolor':'#cccccc','axes.linewidth':.6,'xtick.major.size':0,'ytick.major.size':0,'axes.axisbelow':True,'pdf.fonttype':42})
R=Path('clinical')
r=pd.read_csv(R/'trends.csv').set_index('topic')
r['label']=[f'{i:02}  {x}' for i,x in r.label.items()]
c=pd.read_csv(R/'counts.csv',index_col=0);c.columns=c.columns.astype(int)
s=pd.read_csv(R/'shares.csv',index_col=0);s.columns=s.columns.astype(int)
r['classOrder']=r['class'].map({'Emerging':0,'Hot':1,'Stable':2,'Cold':3})
r=r.sort_values(['classOrder','slope'],ascending=[True,False])
cols={'Emerging':'#2ca02c','Hot':'#e41a1c','Stable':'#4878cf','Cold':'#777777'}
def legend(fig):
 fig.legend(handles=[Patch(color=v,label=k) for k,v in cols.items()],loc='lower center',ncol=4,title='Research trend',frameon=True,fancybox=False,edgecolor='#cccccc',borderpad=.55,columnspacing=1.9,fontsize=8.4,title_fontsize=8.4)
def save(fig,i):
 for ext in ('pdf','png'):fig.savefig(f'clinical/figures/Figure_{i+1}.'+ext,dpi=330,bbox_inches='tight',pad_inches=.045)
 plt.close(fig)
for i in [1,2,4]:
 a=r.sort_values('n',ascending=False) if i==1 else r.sort_values('slope',ascending=False) if i==2 else r
 y=np.arange(len(a));fig,ax=plt.subplots(figsize=(10.7,12.8))
 fig.subplots_adjust(left=.495,right=.965 if i!=4 else .875,bottom=.084,top=.994)
 colors=a['class'].map(cols)
 if i==4:
  v=np.array([c.loc[j:j+3,a.index].sum()/a.n*100 for j in range(2006,2026,4)]).T
  im=ax.imshow(v,aspect='auto',cmap='YlOrRd',vmin=0,vmax=100,interpolation='nearest')
  ax.set_xticks(range(5),[f'{j}–{str(j+3)[-2:]}' for j in range(2006,2026,4)],fontsize=8.3)
  ax.set_xlabel('Time period',fontsize=9)
  ax.imshow(np.arange(len(a)).reshape(-1,1),aspect='auto',cmap=ListedColormap(colors.tolist()),extent=[-.60,-.53,52.5,-.5],interpolation='nearest')
  ax.set_xlim(-.61,4.5)
  fig.colorbar(im,cax=fig.add_axes([.894,.345,.021,.38]),label='Within-topic publication share (%)')
 else:
  ax.grid(axis='x',color='#ebebeb',linewidth=.45)
  if i==1:
   bars=ax.barh(y,a.n,color=colors,height=.73)
   ax.bar_label(bars,padding=1.6,fontsize=7.4)
   ax.set(xlim=(0,740),xlabel='Number of documents')
  else:
   ax.axvline(0,color='#969696',lw=.65)
   bars=ax.barh(y,a.slope,color=colors,height=.73)
   ax.bar_label(bars,labels=['*' if q<.05 else '' for q in a.q],padding=1,fontsize=9)
   ax.set(xlim=(-.36,.72),xlabel='Annual change in publication share (percentage points)')
 ax.set_yticks(y,a.label,fontsize=9.3);ax.set_ylim(52.65,-.65)
 legend(fig);save(fig,i)
fig,ax=plt.subplots(figsize=(10.2,6.9))
fig.subplots_adjust(left=.10,right=.98,top=.99,bottom=.34)
for j,t in enumerate(r.nlargest(10,'n').index):
 ax.plot(c.index,s[t],label=r.at[t,'label'],marker='o',ms=3,lw=1.35,ls='--' if r.at[t,'class']=='Cold' else '-')
ax.set(xlim=(2005.6,2025.4),ylim=(0,18),xlabel='Year',ylabel='Annual publication share (%)')
print('peak',s[r.nlargest(10,'n').index].max().max())
ax.set_xticks([2006,2008,2010,2012,2014,2016,2018,2020,2022,2025])
ax.grid(color='#ebebeb',lw=.55)
fig.legend(loc='lower center',ncol=2,fontsize=9,frameon=True,fancybox=False,columnspacing=1.4)
save(fig,3)

"""Render study flow and analysis in two panels."""
from pathlib import Path
import matplotlib.pyplot as plt, pandas as pd
from matplotlib.patches import FancyBboxPatch
from matplotlib import font_manager
for name in ['Arial','Arial Bold']:
 p=Path('/System/Library/Fonts/Supplemental/'+name+'.ttf')
 if p.exists():font_manager.fontManager.addfont(p)
plt.rcParams.update({'font.family':['Arial','DejaVu Sans'],'pdf.fonttype':42})
R=Path('clinical/figures')
f,ax=plt.subplots(figsize=(7.2,8.95));f.subplots_adjust(0,0,1,1);ax.set(xlim=(0,720),ylim=(895,0));ax.axis('off')
blue='#DCE6F0';gray='#E8EDF2';green='#DFEADF';red='#F5E7E7';ink='#566474'
def box(cx,cy,w,h,t,color=gray):
 ax.add_patch(FancyBboxPatch((cx-w/2,cy-h/2),w,h,boxstyle='round,pad=0,rounding_size=8',ec='#74849A',fc=color,lw=1))
 ax.text(cx,cy,t,ha='center',va='center',size=9.4,linespacing=1.18,color='#141414')
def arrow(x,y,X,Y):
 ax.annotate('',xy=(X,Y),xytext=(x,y),arrowprops=dict(arrowstyle='-|>',color=ink,shrinkA=0,shrinkB=0,lw=1,mutation_scale=9))
def title(y,t):ax.text(8,y,t,va='center',size=14,weight='bold')
title(20,'A. Study flow')
box(204,83,382,74,'PubMed records retrieved December 29, 2026\nPublication dates from 2006 through 2025\nn = 7,775',blue)
box(204,176,382,62,'Duplicate PMIDs removed (n = 93)\nUnique records (n = 7,682)')
box(204,264,382,64,'Records screened for eligibility\nn = 7,682')
box(563,266,292,153,'Excluded (n = 1,018)\nNo abstract (n = 998)\nExcluded article type (n = 17)\nAbstract <50 words (n = 2)\nDuplicate DOI and title (n = 1)',red)
box(204,366,382,85,'Articles analyzed (n = 6,664)\n2006–2015 (n = 2,834)\n2016–2025 (n = 3,830)',green)
for y,z in [(120,145),(207,232),(296,323)]:arrow(204,y,204,z)
arrow(395,264,417,264)
title(461,'B. Analysis pipeline')
left=['Input\n6,664 titles and abstracts\n2,609 documents required two windows','Semantic embedding\nPubMedBERT (abstract-only)\n768 dimensions per document','Dimensionality reduction\nUMAP, 768 to 5 dimensions\n10 neighbors, cosine distance',f'Density-based clustering\nHDBSCAN, minimum cluster size of 20\n56 clusters, 21.4% unassigned']
right=['Topic representation\nClass-based TF–IDF\n10 terms and 15 articles per topic','Primary analysis of 56 topics\nAnnual publication share with 95% CIs\nNegative binomial sensitivity analysis',f'Benjamini–Hochberg correction\n12 Emerging, 0 Hot, 28 Stable, 16 Cold\n10 clustering configurations','Clinical review\n2 groups pooled, 2 redistributed\n53 clinical groups (5,159 articles)']
for cx,lines in [(174,left),(546,right)]:
 for i,line in enumerate(lines):
  y=548+i*99
  box(cx,y,322,80,line,blue if cx==174 and i==0 else green if cx==546 and i==3 else gray)
  if i<3:arrow(cx,y+40,cx,y+59)
ax.plot([335,360,360,546],[845,845,487,487],color=ink,lw=1)
arrow(546,487,546,508)
for ext in ['png','pdf']:f.savefig(R/('Figure_1.'+ext),dpi=400)

plt.rcdefaults()
plt.rcParams.update(
    {
        "font.size": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#B9C6CC",
        "axes.labelcolor": "#193849",
        "text.color": "#15354C",
        "axes.titlecolor": "#15354C",
        "font.family": "DejaVu Sans",
        "pdf.fonttype": 42,
    }
)
def new(title, subtitle, w=11, h=7):
    fig, ax = plt.subplots(figsize=(w, h))
    fig.text(0.04, 1 - 0.37 / h, title, fontsize=17, weight="bold")
    fig.text(0.04, 1 - 0.66 / h, subtitle, fontsize=10, color="#425C6A")
    return fig, ax


def save(fig, key):
    h = fig.get_figheight()
    fig.tight_layout(rect=(0.025, 0.25 / h, 0.98, 1 - 0.85 / h))
    fig.text(
        0.04,
        0.15 / h,
        "AJSM    /     2006–2025                                      Exploratory analysis     •     Clinically grouped articles",
        fontsize=8,
        color="#526976",
    )
    fig.savefig(R / (key + ".pdf"))
    fig.savefig(R / (key + ".png"), dpi=400 if key=="Figure_6" else 160)
    plt.close(fig)


def ticks(ax):
    ax.set_xticks([2006, 2010, 2015, 2020, 2025])
    ax.grid(axis="y", alpha=0.18)


years=c.index.to_numpy()
r["domain"]=pd.read_csv("labels.csv").set_index("topic").domain
g = c[r.index].T.groupby(r.domain).sum().T
g = g.div(g.sum(axis=1), axis=0) * 100
g.to_csv(Path("clinical/domains_annual.csv"))
fig, ax = new(
    "Clinical domains across 20 years",
    "Each clinical group contributes to one domain. Percentages use the articles assigned to clinical groups in each year.",
    12,
)
ax.stackplot(
    years,
    g.T.to_numpy(),
    labels=g.columns,
    colors=plt.cm.tab20(np.linspace(0, 1, 20))[::2].tolist() + ["#644C81", "#EFAC76", "#23495F"],
)
ax.set(xlim=(2006, 2025), ylim=(0, 100), ylabel="Clinically grouped articles (%)")
ticks(ax)
ax.legend(loc="center left", bbox_to_anchor=(1, 0.5), frameon=False, reverse=True)
save(fig, "Figure_6")
