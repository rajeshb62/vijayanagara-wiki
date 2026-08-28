from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math

OUT = Path(__file__).resolve().parent
W,H = 1800,1100
BG=(246,239,220); INK=(54,45,36); RED=(156,55,46); BLUE=(54,95,135); GREEN=(73,122,87); GOLD=(210,154,58); PURPLE=(112,79,132); STONE=(156,146,123); WATER=(91,143,170); DARK=(76,59,45)

def font(size,bold=False):
    paths=["/System/Library/Fonts/Supplemental/Arial Unicode.ttf","/System/Library/Fonts/Supplemental/Arial.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for p in paths:
        try: return ImageFont.truetype(p,size=size)
        except: pass
    return ImageFont.load_default()
F={s:font(s) for s in [20,22,24,25,26,30,34,42,54,62]}

def canvas(title,sub):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    d.rectangle([35,35,W-35,H-35],outline=INK,width=5)
    d.text((70,58),title,fill=INK,font=F[54])
    d.text((72,126),sub,fill=DARK,font=F[26])
    return im,d

def text_box(d,xy,text,fill=(255,250,235),outline=INK,fs=24,leading=32,width=38):
    x,y=xy; words=text.split(); lines=[]; cur=''
    for w in words:
        if len(cur)+len(w)+1>width:
            lines.append(cur); cur=w
        else: cur=(cur+' '+w).strip()
    if cur: lines.append(cur)
    tw=max(d.textlength(l,font=F[fs]) for l in lines) if lines else 0
    h=len(lines)*leading+24
    d.rounded_rectangle([x,y,x+tw+32,y+h],radius=16,fill=fill,outline=outline,width=3)
    for i,l in enumerate(lines): d.text((x+16,y+12+i*leading),l,fill=INK,font=F[fs])
    return (x,y,x+tw+32,y+h)

def person(d,x,y,scale=1,color=BLUE,skin=(139,92,62),robe=None,arms=True):
    r=18*scale; d.ellipse([x-r,y-r*2.2,x+r,y-r*.2],fill=skin,outline=INK,width=max(1,int(2*scale)))
    d.polygon([(x-25*scale,y),(x+25*scale,y),(x+40*scale,y+95*scale),(x-40*scale,y+95*scale)],fill=robe or color,outline=INK)
    d.line([x-22*scale,y+25*scale,x-60*scale,y+62*scale],fill=INK,width=max(2,int(4*scale)))
    if arms: d.line([x+22*scale,y+25*scale,x+64*scale,y+58*scale],fill=INK,width=max(2,int(4*scale)))
    d.line([x-17*scale,y+95*scale,x-35*scale,y+145*scale],fill=INK,width=max(2,int(4*scale)))
    d.line([x+17*scale,y+95*scale,x+35*scale,y+145*scale],fill=INK,width=max(2,int(4*scale)))

def horse(d,x,y,s=1,color=(133,90,55)):
    d.ellipse([x,y,x+155*s,y+65*s],fill=color,outline=INK,width=3)
    d.polygon([(x+135*s,y+12*s),(x+190*s,y-20*s),(x+180*s,y+45*s),(x+135*s,y+42*s)],fill=color,outline=INK)
    for lx in [25,60,105,140]: d.line([x+lx*s,y+58*s,x+(lx-12)*s,y+125*s],fill=INK,width=5)
    d.line([x+4*s,y+22*s,x-40*s,y-15*s],fill=INK,width=5)
    d.arc([x+167*s,y-28*s,x+198*s,y+5*s],200,320,fill=INK,width=3)

def elephant(d,x,y,s=1,color=(120,117,108)):
    d.ellipse([x,y,x+210*s,y+115*s],fill=color,outline=INK,width=4)
    d.ellipse([x+160*s,y-22*s,x+250*s,y+72*s],fill=color,outline=INK,width=4)
    d.line([x+232*s,y+48*s,x+250*s,y+125*s],fill=color,width=int(18*s))
    for lx in [35,80,135,180]: d.rectangle([x+lx*s,y+88*s,x+(lx+18)*s,y+165*s],fill=color,outline=INK)
    d.rectangle([x+70*s,y-12*s,x+155*s,y+28*s],fill=GOLD,outline=INK)

# 1 Krishna portrait
im,d=canvas('Kṛṣṇa Deva Rāya: Paes’s Emperor','Medium height, fair complexion, stout build, smallpox marks, white cloth embroidered with gold roses, diamond pateca, brocade cap.')
d.ellipse([260,250,610,620],fill=(153,104,74),outline=INK,width=6)
for px,py in [(345,365),(410,430),(500,350),(450,520),(550,470),(325,500),(530,560)]: d.ellipse([px,py,px+22,py+22],fill=(91,55,45))
d.polygon([(300,250),(570,250),(520,145),(360,145)],fill=GOLD,outline=INK,width=5); d.text((355,170),'brocade cap',fill=INK,font=F[22])
d.rectangle([210,610,660,940],fill=(248,247,235),outline=INK,width=5)
for i in range(8): d.arc([250+i*44,665,340+i*44,730],0,180,fill=GOLD,width=7)
d.ellipse([365,645,510,725],outline=BLUE,width=8); d.text((376,690),'diamond\npateca',fill=BLUE,font=F[22],align='center')
d.line([680,320,680,955],fill=INK,width=10); d.polygon([(640,320),(720,320),(680,160)],fill=RED,outline=INK,width=4); d.text((705,240),'state\numbrella',fill=INK,font=F[22])
d.line([720,640,950,910],fill=INK,width=8); d.polygon([(945,900),(990,960),(930,945)],fill=STONE,outline=INK,width=3); d.text((790,735),'sword',fill=INK,font=F[26])
text_box(d,(1040,260),'Paes gives the physical man: medium height, fair skin, stout / well proportioned, smallpox marks on face.',fs=26,width=35)
text_box(d,(1040,475),'Court poetry gives the ideal: radiant, majestic, lion-shouldered, always victorious.',fs=26,width=35)
text_box(d,(1040,690),'Caption: Kṛṣṇa Deva Rāya as Paes described him, with court dress recorded during the Portuguese reception.',fs=24,width=43)
im.save(OUT/'krishna-deva-raya-appearance.png',quality=95)

# 2 royal morning routine
im,d=canvas('The King’s Pre-Dawn Regimen','Oil, clay weights, sword exercise, wrestling, riding, ritual washing, shrine, then court.')
steps=[('gingelly oil','drink + anoint',RED),('clay weights','vyāyāma',GOLD),('sword-work','sweat out oil',BLUE),('wrestling pit','mallayuddha',GREEN),('horse riding','before dawn',PURPLE),('Vyāsarāya wash','snāna',WATER),('private shrine','pūjā',STONE),('court begins','ōlaga',DARK)]
for i,(a,b,c) in enumerate(steps):
    x=95+i*205; y=330
    d.rounded_rectangle([x,y,x+160,y+360],radius=26,fill=(255,249,233),outline=INK,width=4)
    d.ellipse([x+55,y+45,x+105,y+95],fill=c,outline=INK,width=3)
    if i==1: d.ellipse([x+38,y+155,x+122,y+235],outline=INK,width=8)
    elif i==2: d.line([x+45,y+225,x+130,y+130],fill=INK,width=7)
    elif i==3: d.ellipse([x+30,y+180,x+130,y+250],outline=INK,width=6); person(d,x+75,y+125,.45,c)
    elif i==4: horse(d,x+15,y+155,.62)
    elif i==5: d.arc([x+50,y+120,x+120,y+260],210,330,fill=WATER,width=8); person(d,x+82,y+140,.45,c)
    elif i==6: d.polygon([(x+80,y+135),(x+130,y+240),(x+30,y+240)],fill=GOLD,outline=INK,width=3)
    elif i==7: d.rectangle([x+35,y+155,x+125,y+245],fill=STONE,outline=INK,width=3)
    d.text((x+18,y+275),a,fill=INK,font=F[24])
    d.text((x+18,y+310),b,fill=DARK,font=F[22])
    if i<7: d.line([x+165,y+510,x+200,y+510],fill=INK,width=4)
text_box(d,(150,790),'Caption: Kṛṣṇa Deva Rāya’s morning sequence: the royal body trained before daylight, purified at sunrise, then seated for government.',fs=26,width=85)
im.save(OUT/'krishna-deva-raya-morning-regimen.png',quality=95)

# 3 ratnabhiseka
im,d=canvas('Ratnābhiṣēka: Jewels over Vyāsarāya','The emperor serves the guru: diamonds, rubies, pearls, and emeralds poured as ritual offering.')
d.rectangle([170,785,1630,890],fill=STONE,outline=INK,width=5)
d.rectangle([700,505,1120,790],fill=(185,137,70),outline=INK,width=5); d.text((762,735),'golden throne',fill=INK,font=F[30])
person(d,910,370,1.25,GOLD,skin=(130,86,58)); d.ellipse([875,327,945,367],outline=INK,width=3); d.text((830,515),'Vyāsarāya',fill=INK,font=F[34])
person(d,540,460,1.05,RED,skin=(150,98,70)); d.text((415,665),'Kṛṣṇa Deva Rāya',fill=INK,font=F[34])
d.arc([610,330,835,535],210,345,fill=INK,width=8)
for i in range(90):
    x=735+int(math.sin(i)*80)+(i%9)*17; y=285+(i*9)%310; col=[GOLD,RED,BLUE,GREEN,PURPLE][i%5]
    d.ellipse([x,y,x+16,y+16],fill=col,outline=INK)
text_box(d,(1140,310),'This reverses ordinary hierarchy: the king’s wealth flows downward, but spiritual authority flows upward from guru to empire.',fs=26,width=37)
text_box(d,(1140,595),'Caption: Kṛṣṇa Deva Rāya bathes Vyāsarāya in precious stones in the palace.',fs=26,width=35)
im.save(OUT/'ratnabhisheka-vyasaraya.png',quality=95)

# 4 queens and jeweled attendants
im,d=canvas('Principal Queen and Jeweled Attendants','Armlets, bracelets, seed-pearls, diamonds, silk, gold vessels, and palace retinue.')
d.rectangle([120,775,1680,900],fill=(196,169,120),outline=INK,width=5)
person(d,860,300,1.55,PURPLE,skin=(143,86,62)); d.ellipse([795,255,925,325],outline=GOLD,width=10); d.text((765,560),'principal queen',fill=INK,font=F[42])
for x in [270,425,580,1140,1295,1450]:
    person(d,x,430,.9,GOLD if x%2 else RED,skin=(135,88,63))
    d.ellipse([x-50,405,x+50,450],outline=GOLD,width=5)
    d.line([x-62,500,x-110,445],fill=GOLD,width=6); d.ellipse([x-125,420,x-95,450],fill=GOLD,outline=INK)
for x in [330,490,650,1210,1370,1530]: d.text((x-55,650),'maiden',fill=INK,font=F[22])
text_box(d,(135,185),'Paes: each principal queen had separate house, treasure, twenty armlets, bracelets, seed-pearls, pearls, and diamonds.',fs=24,width=50)
text_box(d,(1040,185),'Caption: A principal queen’s household represented status through jewels, attendants, vessels, and controlled movement.',fs=24,width=45)
im.save(OUT/'principal-queen-jeweled-attendants.png',quality=95)

# 5 female guards musicians procession
im,d=canvas('Women Who Guarded and Moved the Palace','Sword-and-shield guards, musicians, bearers, closed litters, and eunuch gatekeepers.')
d.rectangle([90,800,1710,900],fill=STONE,outline=INK,width=5)
for x in [145,1550]: d.rectangle([x,310,x+85,800],fill=(150,111,80),outline=INK,width=5)
d.arc([145,220,1635,700],180,360,fill=INK,width=5)
for x in [330,460]:
    person(d,x,480,.85,BLUE); d.line([x+45,520,x+110,435],fill=INK,width=7); d.ellipse([x-115,500,x-55,565],fill=STONE,outline=INK,width=4)
    d.text((x-90,675),'sword + shield',fill=INK,font=F[20])
for x,lab in [(690,'trumpet'),(820,'drum'),(950,'pipe')]:
    person(d,x,500,.75,GOLD); d.text((x-45,665),lab,fill=INK,font=F[22])
d.line([720,535,805,500],fill=GOLD,width=8); d.ellipse([790,485,835,515],fill=GOLD,outline=INK)
d.ellipse([790,540,850,610],outline=RED,width=8); d.line([970,520,1020,480],fill=INK,width=6)
d.rounded_rectangle([1130,440,1470,620],radius=45,fill=PURPLE,outline=INK,width=5); d.rectangle([1170,470,1430,570],fill=(70,48,78),outline=INK,width=3); d.text((1190,505),'closed litter',fill=(245,235,210),font=F[30])
for x in [1110,1490]: person(d,x,540,.65,GREEN)
text_box(d,(250,180),'Paes describes a female city: guards with sword and shield, women wrestlers, trumpeters, pipers, bearers, washing-folk, and closed queenly litters.',fs=25,width=78)
im.save(OUT/'palace-women-guards-musicians-procession.png',quality=95)

# 6 Chettiyar merchant
im,d=canvas('Ceṭṭiyār Gem Merchant','Turban, shaven beard, stretched ear-holes, jewels, pouches, scales and weights.')
person(d,520,350,1.65,GREEN,skin=(154,101,70))
d.rectangle([430,255,615,305],fill=GOLD,outline=INK,width=5); d.text((454,263),'turban',fill=INK,font=F[22])
for x in [455,590]: d.ellipse([x,410,x+58,468],outline=GOLD,width=11); d.ellipse([x+16,426,x+42,452],fill=BG)
d.line([720,350,720,700],fill=INK,width=6); d.line([635,420,805,420],fill=INK,width=5); d.polygon([(635,420),(590,535),(680,535)],outline=INK,fill=None); d.polygon([(805,420),(760,535),(850,535)],outline=INK,fill=None)
for i,(x,y,c) in enumerate([(1030,410,RED),(1110,500,BLUE),(1210,420,GREEN),(1300,510,GOLD),(1170,635,PURPLE)]): d.ellipse([x,y,x+65,y+65],fill=c,outline=INK,width=4)
d.rounded_rectangle([1000,720,1375,850],radius=25,fill=(120,72,45),outline=INK,width=5); d.text((1040,760),'pouch of scales\nand trade weights',fill=(250,235,200),font=F[34])
text_box(d,(120,805),'Caption: A Ceṭṭiyār/Chati gem merchant as Barbosa described: turbaned, heavy ear ornaments, precious stones, and portable measuring kit.',fs=25,width=70)
im.save(OUT/'chettiyar-gem-merchant.png',quality=95)

# 7 coracle crossing
im,d=canvas('Coracles on the Tungabhadra','Circular leather boats between Anegundi and Vijayanagar; animals mostly swam across.')
d.rectangle([70,230,1730,910],fill=(207,191,144),outline=None)
d.polygon([(80,250),(400,210),(620,300),(870,250),(1120,310),(1400,230),(1720,280),(1720,430),(80,440)],fill=(152,139,112))
d.text((165,255),'Anegundi / Nagumdym\nnorth bank',fill=INK,font=F[30])
d.polygon([(80,760),(360,700),(620,805),(920,720),(1220,830),(1510,740),(1720,805),(1720,910),(80,910)],fill=(152,139,112))
d.text((1170,810),'Vijayanagar / Hampi\nsouth bank',fill=INK,font=F[30])
d.rectangle([70,430,1730,760],fill=WATER)
for x in range(100,1700,180): d.arc([x,455,x+160,735],200,345,fill=(210,231,238),width=5)
for cx,cy in [(520,570),(835,615),(1125,535)]:
    d.ellipse([cx-95,cy-60,cx+95,cy+60],fill=(101,73,48),outline=INK,width=5)
    d.ellipse([cx-70,cy-40,cx+70,cy+40],fill=(189,151,96),outline=INK,width=3)
    for px in [cx-30,cx+25]: person(d,px,cy-20,.34,RED)
horse(d,1320,585,.55); d.text((1265,705),'horses swim',fill=INK,font=F[24])
text_box(d,(250,930),'Caption: Circular cane-and-leather coracles carried fifteen or twenty people; horses and oxen usually swam beside them.',fs=25,width=80)
im.save(OUT/'tungabhadra-coracle-crossing.png',quality=95)

# 8 campaign map
im,d=canvas('Kṛṣṇa Deva Rāya’s Campaign Arc','Udayagiri, Kondavidu, Odisha marriage alliance, Raichur, and the northern river frontier.')
d.rectangle([120,220,1680,890],fill=(232,219,178),outline=INK,width=4)
# coast and rivers
pts=[(240,250),(210,450),(245,640),(220,840)]; d.line(pts,fill=BLUE,width=10)
d.line([470,640,800,600,1140,615,1510,565],fill=WATER,width=7); d.text((1190,535),'Krishna River',fill=BLUE,font=F[24])
d.line([360,755,720,730,1050,695,1450,700],fill=WATER,width=7); d.text((1130,713),'Tungabhadra',fill=BLUE,font=F[24])
places={'Vijayanagar':(650,735),'Raichur':(955,650),'Udayagiri':(1280,770),'Kondavidu':(1200,680),'Odisha / Orya':(1420,410),'Goa':(300,560)}
for name,(x,y) in places.items():
    d.ellipse([x-13,y-13,x+13,y+13],fill=RED if name!='Vijayanagar' else GOLD,outline=INK,width=3)
    d.text((x+18,y-18),name,fill=INK,font=F[26])
# arrows
for end in ['Raichur','Udayagiri','Kondavidu','Odisha / Orya']:
    x1,y1=places['Vijayanagar']; x2,y2=places[end]
    d.line([x1,y1,x2,y2],fill=RED,width=5)
    ang=math.atan2(y2-y1,x2-x1); d.polygon([(x2,y2),(x2-30*math.cos(ang-.4),y2-30*math.sin(ang-.4)),(x2-30*math.cos(ang+.4),y2-30*math.sin(ang+.4))],fill=RED)
text_box(d,(155,265),'Military expansion: siege, road-cutting through rocky hills, doab warfare, eastern campaigns, and marriage diplomacy.',fs=25,width=43)
text_box(d,(980,805),'Caption: Major campaign geography associated with Kṛṣṇa Deva Rāya’s reign.',fs=25,width=44)
im.save(OUT/'krishna-deva-raya-campaign-map.png',quality=95)

# contact sheet
imgs=['krishna-deva-raya-appearance.png','krishna-deva-raya-morning-regimen.png','ratnabhisheka-vyasaraya.png','principal-queen-jeweled-attendants.png','palace-women-guards-musicians-procession.png','chettiyar-gem-merchant.png','tungabhadra-coracle-crossing.png','krishna-deva-raya-campaign-map.png']
thumbs=[]
for n in imgs:
    im=Image.open(OUT/n); im.thumbnail((430,265)); thumbs.append((n,im.copy()))
sheet=Image.new('RGB',(1840,1320),BG); sd=ImageDraw.Draw(sheet)
sd.text((50,35),'Vijayanagara Visual Batch 2 — people, dress, ritual, transport, campaigns',fill=INK,font=F[42])
for idx,(n,im) in enumerate(thumbs):
    x=50+(idx%4)*445; y=120+(idx//4)*565
    sheet.paste(im,(x,y)); sd.rectangle([x,y,x+im.width,y+im.height],outline=INK,width=3)
    # wrap long filenames so adjacent labels do not collide
    label=n.replace('.png','')
    parts=[]; cur=''
    for piece in label.split('-'):
        test=(cur+'-'+piece).strip('-')
        if len(test)>24 and cur:
            parts.append(cur); cur=piece
        else:
            cur=test
    if cur: parts.append(cur)
    for j,line in enumerate(parts[:3]):
        sd.text((x,y+275+j*25),line,fill=INK,font=F[20])
sheet.save(OUT/'visual-batch-2-contact-sheet.png',quality=95)
print('generated',len(imgs),'images')