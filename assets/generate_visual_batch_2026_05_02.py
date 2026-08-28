
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch, Polygon, FancyBboxPatch, Wedge
from matplotlib.lines import Line2D
import numpy as np

OUT = Path('/Users/rajeshbhat/hermes/history/vijayanagara 15th century/wiki/assets')
OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams['font.family'] = 'DejaVu Sans'
BG='#f6eddc'; INK='#2f2418'; RED='#8b2f2f'; BLUE='#2f5f8b'; GREEN='#3f6f46'; GOLD='#b8872b'; PURPLE='#684a7a'; GRAY='#6a6258'

def save(fig, name):
    fig.savefig(OUT/name, dpi=220, bbox_inches='tight', facecolor=BG, edgecolor='none')
    plt.close(fig)

def title(ax, text, sub=None):
    ax.text(0.5, .965, text, ha='center', va='top', fontsize=22, fontweight='bold', color=INK, transform=ax.transAxes)
    if sub: ax.text(0.5, .925, sub, ha='center', va='top', fontsize=10.5, color=GRAY, transform=ax.transAxes)

def label(ax,x,y,s,fs=10,c=INK,ha='center',va='center',weight='normal',box=False):
    kw={}
    if box: kw['bbox']=dict(boxstyle='round,pad=.28', fc='#fff8e9', ec=INK, lw=.8)
    ax.text(x,y,s,fontsize=fs,color=c,ha=ha,va=va,fontweight=weight,**kw)

def arrow(ax, a,b, color=INK, lw=2, rad=0, style='-|>', ms=14, ls='-'):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle=style, mutation_scale=ms, lw=lw, color=color, connectionstyle=f'arc3,rad={rad}', linestyle=ls))

# 1 Raichur siege plan
fig,ax=plt.subplots(figsize=(13,8)); ax.set_xlim(0,100); ax.set_ylim(0,70); ax.axis('off'); ax.set_facecolor(BG); title(ax,'Raichur Siege, 1520','Fortress, doab rivers, Vijayanagara camp, Adil Shah counter-attack, and the east-side approach')
# rivers
x=np.linspace(5,95,300); ax.plot(x,60+2*np.sin(x/7), color=BLUE, lw=5, alpha=.85); label(ax,13,64,'Krishna River',fs=11,c=BLUE,ha='left',weight='bold')
ax.plot(x,9+2*np.cos(x/8), color=BLUE, lw=5, alpha=.85); label(ax,12,5,'Tungabhadra River',fs=11,c=BLUE,ha='left',weight='bold')
# doab shade
ax.add_patch(Polygon([[8,56],[92,56],[90,13],[8,13]], closed=True, fc='#ead9b8', ec='none', alpha=.55)); label(ax,50,50,'Raichur Doab\n(fertile contested wedge)',fs=13,c=GREEN,weight='bold')
# fort concentric walls
cx,cy=51,35
for r,lw in [(14,3.2),(10,2.7),(6,2.2)]:
    ax.add_patch(Circle((cx,cy),r, fill=False, ec=INK, lw=lw))
label(ax,cx,cy,'RAICHUR\nthree masonry walls\ncentral spring',fs=11,weight='bold',box=True)
# rocks north/south
for xx,yy in [(39,37),(64,38),(43,25),(62,26)]: ax.add_patch(Polygon([[xx-3,yy-1],[xx,yy+4],[xx+4,yy-2]], fc='#9c8b73', ec=INK, lw=.7))
label(ax,51,20,'natural rock protects\nnorth and south',fs=9,c=GRAY)
# east approach
arrow(ax,(78,35),(66,35),RED,3); label(ax,83,37,'east approach\nonly practicable side',fs=10,c=RED,weight='bold')
# camps
ax.add_patch(FancyBboxPatch((18,18),18,9,boxstyle='round,pad=.4',fc='#fff2cc',ec=GOLD,lw=2)); label(ax,27,22.5,'Vijayanagara camp\n32,400 horses\n551 elephants',fs=10,weight='bold')
ax.add_patch(FancyBboxPatch((63,51),20,8,boxstyle='round,pad=.4',fc='#ead9ef',ec=PURPLE,lw=2)); label(ax,73,55,'Adil Shah camp\n18,000 cavalry\n150 elephants',fs=10,weight='bold')
arrow(ax,(72,51),(62,43),PURPLE,2.4,rad=-.1); label(ax,76,47,'counter-attack\nafter 3 months',fs=9,c=PURPLE)
# stone buying
for i in range(12): ax.add_patch(Rectangle((58+i*.7,28+i%2*.5),.55,.55,fc='#8b8175',ec='none'))
label(ax,67,27,'wall stones bought\n10–50 fanams each',fs=9,c=INK,box=True)
# Portuguese muskets
ax.add_patch(Rectangle((34,30),8,3,fc=RED,ec=INK)); label(ax,38,28,'Portuguese\nmusketry',fs=9,c=RED,weight='bold')
arrow(ax,(42,32),(48,34),RED,2,ls='--')
save(fig,'raichur-siege-plan.png')

# 2 army field array
fig,ax=plt.subplots(figsize=(13,8)); ax.set_xlim(0,100); ax.set_ylim(0,70); ax.axis('off'); ax.set_facecolor(BG); title(ax,'Vijayanagara Army in the Field','Fourfold army: elephants, cavalry, infantry, gunpowder troops, royal guard, and camp market')
# rows
for i,y in enumerate([52,45,38,31]):
    color=[GOLD,BLUE,GREEN,RED][i]
    names=['Elephants (gaja)','Cavalry (vaji)','Infantry (bhata)','Matchlock-men (tupakulu)'][i]
    ax.add_patch(Rectangle((10,y-3),72,5.5,fc=color,alpha=.18,ec=color,lw=1.5))
    label(ax,6,y,names,fs=10,c=color,ha='left',weight='bold')
    for x0 in np.linspace(16,76,13):
        if i==0: ax.add_patch(Circle((x0,y),1.2,fc=color,ec=INK,lw=.5))
        elif i==1: ax.plot([x0-1.5,x0+1.5],[y,y],color=color,lw=3); ax.add_patch(Circle((x0+1.7,y),.65,fc=color,ec=INK,lw=.4))
        elif i==2: ax.plot([x0,x0],[y-1.8,y+1.8],color=color,lw=1.5); ax.add_patch(Circle((x0,y+2.1),.55,fc=color,ec=INK,lw=.4))
        else: ax.plot([x0-1.5,x0+1.5],[y,y+1.3],color=color,lw=2); ax.add_patch(Circle((x0-1.7,y-.3),.45,fc=color,ec=INK,lw=.4))
# king center
ax.add_patch(Circle((50,20),4.5,fc='#fff2cc',ec=GOLD,lw=3)); label(ax,50,20,'King\nroyal guard\n6,000 horse\n40,000 foot',fs=10,weight='bold')
arrow(ax,(50,25),(50,30),GOLD,2.5)
# camp market
ax.add_patch(FancyBboxPatch((10,8),28,10,boxstyle='round,pad=.4',fc='#e8dcc7',ec=INK,lw=1.5)); label(ax,24,13,'moving city: merchants,\nwashermen, public women,\nrice, rubies, fodder',fs=9)
ax.add_patch(FancyBboxPatch((63,8),24,10,boxstyle='round,pad=.4',fc='#e6eef4',ec=BLUE,lw=1.5)); label(ax,75,13,'imported horses\nfrom Ormuz & Aden\nvia coastal ports',fs=9,c=BLUE,weight='bold')
arrow(ax,(67,18),(60,31),BLUE,2,rad=.2)
label(ax,50,63,'Paes: “a million fighting troops” — numbers represent the mobilizable military system, not one compact battlefield block',fs=10,c=GRAY)
save(fig,'vijayanagara-army-field-array.png')

# 3 palm-leaf manuscript workflow
fig,ax=plt.subplots(figsize=(13,8)); ax.set_xlim(0,100); ax.set_ylim(0,70); ax.axis('off'); ax.set_facecolor(BG); title(ax,'Palm-Leaf Writing in Vijayanagara','Barbosa’s description of scribes carrying dried leaves and an iron stylus')
steps=[('1. Prepare leaf','dry, trim, smooth\nlong palm strip'),('2. Invoke gods','cut corner; write\ndivine names at dawn'),('3. Incise text','iron stylus scratches\nletters into surface'),('4. Bundle leaves','cord through holes;\nsheaf under the arm'),('5. Archive / teach','palace records, matha\nlibraries, poetry, accounts')]
xs=[12,31,50,69,88]
for x0,(h,b) in zip(xs,steps):
    ax.add_patch(FancyBboxPatch((x0-8,32),16,16,boxstyle='round,pad=.5',fc='#fff2cc',ec=GOLD,lw=2))
    # leaf
    ax.add_patch(Rectangle((x0-6,38),12,2.2,fc='#d6b56d',ec=INK,lw=.8))
    ax.add_patch(Rectangle((x0-6,34.5),12,2.2,fc='#d6b56d',ec=INK,lw=.8))
    label(ax,x0,47,h,fs=11,weight='bold')
    label(ax,x0,27,b,fs=9)
for a,b in zip(xs[:-1],xs[1:]): arrow(ax,(a+8,40),(b-8,40),INK,1.8)
# stylus
ax.plot([44,57],[57,52],color=INK,lw=3); ax.add_patch(Circle((57,52),.9,fc=INK)); label(ax,62,54,'iron stylus',fs=10,ha='left',c=INK)
# side notes
ax.add_patch(FancyBboxPatch((9,8),82,9,boxstyle='round,pad=.5',fc='#f0e3cf',ec=GRAY,lw=1)); label(ax,50,12.5,'A portable textual culture: astrologers, accountants, poets, royal testaments, temple grants, and monastic philosophical libraries',fs=10,c=GRAY)
save(fig,'palm-leaf-manuscript-workflow.png')

# 4 Tungabhadra water system
fig,ax=plt.subplots(figsize=(13,8)); ax.set_xlim(0,100); ax.set_ylim(0,70); ax.axis('off'); ax.set_facecolor(BG); title(ax,'Tungabhadra Water System at Vijayanagara','River, tanks, aqueducts, fields, gardens, and the city between rock and water')
# hills
for xx in [8,18,30,72,84,94]:
    ax.add_patch(Polygon([[xx-6,18],[xx,45+8*np.sin(xx)],[xx+8,18]],fc='#9c8b73',ec=INK,lw=.8,alpha=.85))
label(ax,18,49,'granite hills',fs=10,c=GRAY,weight='bold')
# river
x=np.linspace(0,100,300); y=56+3*np.sin(x/8); ax.plot(x,y,color=BLUE,lw=7,alpha=.85); label(ax,58,63,'Tungabhadra River',fs=13,c=BLUE,weight='bold')
# city walls
for r in [(30,25,42,18),(36,29,31,11),(43,32,17,6)]: ax.add_patch(Rectangle((r[0],r[1]),r[2],r[3],fill=False,ec=INK,lw=2))
label(ax,51,36,'Vijayanagara\ncity + palace',fs=12,weight='bold',box=True)
# tanks
ax.add_patch(Circle((20,22),7,fc='#8ecae6',ec=BLUE,lw=2)); label(ax,20,22,'Nagalapura\ntank',fs=9,c=BLUE,weight='bold')
ax.add_patch(Circle((76,24),5.5,fc='#8ecae6',ec=BLUE,lw=2)); label(ax,76,24,'outer\ntank',fs=9,c=BLUE,weight='bold')
# channels
arrow(ax,(28,24),(36,31),BLUE,2,rad=.1); arrow(ax,(73,29),(64,34),BLUE,2,rad=-.1); arrow(ax,(50,54),(43,43),BLUE,2,rad=.2); arrow(ax,(42,37),(25,26),BLUE,1.5,rad=.1,ls='--')
label(ax,33,20,'pipes / channels\nfrom 3 leagues away',fs=9,c=BLUE)
# fields/gardens
for xx in range(10,90,8): ax.add_patch(Rectangle((xx,8),5,5,fc='#99b66d',ec='none',alpha=.7))
label(ax,50,10,'rice fields, gardens, palm groves, orchards inside the outer circuit',fs=10,c=GREEN,weight='bold')
save(fig,'tungabhadra-water-system.png')

# 5 Palace women quarters
fig,ax=plt.subplots(figsize=(13,8)); ax.set_xlim(0,100); ax.set_ylim(0,70); ax.axis('off'); ax.set_facecolor(BG); title(ax,'The Antahpura: Palace Women’s Quarters','Queens’ houses, female guards, musicians, eunuch gatekeepers, and sealed processions')
# enclosure
ax.add_patch(Rectangle((12,15),76,39,fill=False,ec=INK,lw=4)); ax.add_patch(Rectangle((17,19),66,30,fill=False,ec=INK,lw=2))
label(ax,50,55.5,'sealed inner enclosure: no male entry except eunuch guards',fs=11,c=RED,weight='bold')
# queens houses
for i,(x0,y0) in enumerate([(25,39),(50,39),(75,39),(25,26),(50,26),(75,26)]):
    ax.add_patch(FancyBboxPatch((x0-8,y0-4),16,8,boxstyle='round,pad=.3',fc='#fff2cc',ec=GOLD,lw=1.8))
    label(ax,x0,y0,('principal queen' if i<3 else 'queen house'),fs=8.5,weight='bold')
# service streets
for x0 in [37.5,62.5]: ax.plot([x0,x0],[19,49],color=GRAY,lw=1.2,ls='--')
for y0 in [32.5]: ax.plot([17,83],[y0,y0],color=GRAY,lw=1.2,ls='--')
label(ax,50,31.5,'34 streets / service lanes',fs=9,c=GRAY,box=True)
# gates
gates=[(50,15,'gate'),(12,35,'gate'),(88,35,'gate')]
for x0,y0,t in gates: ax.add_patch(Circle((x0,y0),3,fc=RED,ec=INK,lw=1.5)); label(ax,x0,y0,'eunuchs\n300–400',fs=7,c='white',weight='bold')
# function groups
groups=[('sword & shield\nbodyguards',25,5.5,RED),('wrestlers\ntraining pit',43,5.5,PURPLE),('trumpets, pipes,\ndrums, viols',62,5.5,BLUE),('bearers &\nwashing-folk',80,5.5,GREEN)]
for s,x0,y0,c in groups:
    ax.add_patch(FancyBboxPatch((x0-8,y0-4),16,8,boxstyle='round,pad=.3',fc='#f4ead9',ec=c,lw=1.8)); label(ax,x0,y0,s,fs=8.5,c=c,weight='bold')
# palanquin procession
ax.add_patch(FancyBboxPatch((36,58),28,4.5,boxstyle='round,pad=.3',fc='#ead9ef',ec=PURPLE,lw=1.5)); label(ax,50,60.25,'closed queen’s litter procession',fs=9,c=PURPLE,weight='bold')
save(fig,'palace-womens-quarters.png')

print('\n'.join(str(OUT/n) for n in ['raichur-siege-plan.png','vijayanagara-army-field-array.png','palm-leaf-manuscript-workflow.png','tungabhadra-water-system.png','palace-womens-quarters.png']))
