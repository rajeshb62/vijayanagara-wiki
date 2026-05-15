from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math
OUT=Path(__file__).resolve().parent
W,H=1800,1100
BG=(246,239,220); INK=(55,45,35); GOLD=(203,151,56); RED=(145,49,43); BLUE=(45,78,125); SKIN=(166,112,79); WHITE=(248,245,232); DARK=(74,55,40); CLOTH=(255,253,242); SHADOW=(214,196,160)
def font(size):
    for p in ['/System/Library/Fonts/Supplemental/Arial Unicode.ttf','/System/Library/Fonts/Supplemental/Arial.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
        try: return ImageFont.truetype(p,size=size)
        except Exception: pass
    return ImageFont.load_default()
F={s:font(s) for s in [22,24,26,28,44,58]}
def wrap(d,text,width,font):
    words=text.split(); lines=[]; cur=''
    for w in words:
        test=(cur+' '+w).strip()
        if d.textlength(test,font=font)>width and cur:
            lines.append(cur); cur=w
        else: cur=test
    if cur: lines.append(cur)
    return lines
def callout(d,x,y,w,text,fs=26):
    lines=wrap(d,text,w-36,F[fs]); h=28+len(lines)*(fs+7)
    d.rounded_rectangle([x,y,x+w,y+h],radius=18,fill=(255,250,235),outline=INK,width=3)
    for i,l in enumerate(lines): d.text((x+18,y+14+i*(fs+7)),l,fill=INK,font=F[fs])
    return y+h
im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
d.rectangle([35,35,W-35,H-35],outline=INK,width=5)
d.text((70,56),'Kṛṣṇa Deva Rāya: Paes’s Emperor',fill=INK,font=F[58])
d.text((72,132),'Physical description, court dress, and regalia recorded in the Portuguese account.',fill=DARK,font=F[28])
d.rectangle([100,890,1080,955],fill=SHADOW,outline=INK,width=4)
d.polygon([(120,955),(1060,955),(1000,1015),(180,1015)],fill=(180,145,96),outline=INK)
# state parasol
cx,cy=280,238
d.line([cx,cy+25,cx,875],fill=INK,width=9)
d.polygon([(cx-170,cy+35),(cx+170,cy+35),(cx+125,cy-25),(cx,cy-80),(cx-125,cy-25)],fill=(172,45,40),outline=INK)
d.arc([cx-170,cy-10,cx+170,cy+80],180,360,fill=GOLD,width=8)
for x in range(cx-135,cx+160,45): d.line([x,cy+35,x-15,cy+80],fill=GOLD,width=4)
d.text((140,340),'state parasol',fill=INK,font=F[24])
# head/face
d.ellipse([495,214,745,486],fill=SKIN,outline=INK,width=5)
d.rectangle([580,455,662,540],fill=SKIN,outline=INK,width=3)
d.ellipse([552,320,575,335],fill=INK); d.ellipse([665,320,688,335],fill=INK)
d.arc([583,350,652,410],200,340,fill=DARK,width=4)
d.arc([565,397,685,455],20,160,fill=DARK,width=5)
d.line([620,335,610,382,638,382],fill=DARK,width=4)
d.arc([558,392,620,430],190,345,fill=INK,width=7); d.arc([630,392,692,430],195,350,fill=INK,width=7)
d.ellipse([470,335,515,405],fill=SKIN,outline=INK,width=3); d.ellipse([725,335,770,405],fill=SKIN,outline=INK,width=3)
for x,y,r in [(545,285,5),(700,290,4),(575,365,4),(680,372,5),(535,425,4),(710,430,4),(610,270,3),(650,450,3)]: d.ellipse([x-r,y-r,x+r,y+r],fill=(118,76,58))
# brocade cap
d.polygon([(498,245),(742,245),(708,165),(540,165)],fill=GOLD,outline=INK,width=5)
d.rectangle([525,222,718,265],fill=(235,188,81),outline=INK,width=3)
for x in range(545,705,35): d.arc([x,180,x+36,242],80,280,fill=(120,79,45),width=3)
d.text((760,204),'brocade cap',fill=INK,font=F[24]); d.line([745,236,758,226],fill=INK,width=3)
# body and garments
d.polygon([(420,535),(810,535),(935,895),(290,895)],fill=CLOTH,outline=INK,width=5)
d.polygon([(505,535),(700,535),(655,895),(445,895)],fill=WHITE,outline=SHADOW,width=4)
for x in [455,505,560,615,680,745,810]: d.line([x,560,x-45,880],fill=SHADOW,width=4)
d.polygon([(410,548),(820,552),(740,655),(500,632)],fill=(255,248,226),outline=INK,width=4)
for i,x in enumerate(range(450,800,55)):
    y=575+18*math.sin(i); d.ellipse([x,y,x+24,y+18],outline=GOLD,width=4); d.line([x+12,y+18,x+12,y+33],fill=GOLD,width=3)
d.line([420,600,315,760],fill=SKIN,width=36); d.ellipse([290,742,330,790],fill=SKIN,outline=INK,width=3)
d.line([810,600,910,770],fill=SKIN,width=36); d.ellipse([892,753,940,798],fill=SKIN,outline=INK,width=3)
# sword at hip
d.line([858,692,930,692],fill=GOLD,width=10)
d.line([905,710,1022,920],fill=INK,width=8); d.polygon([(1018,916),(1060,970),(998,952)],fill=(164,165,160),outline=INK,width=3)
d.rectangle([862,675,930,715],fill=GOLD,outline=INK,width=3); d.text((936,760),'sword',fill=INK,font=F[24])
# jewelry
d.arc([535,505,707,660],200,340,fill=GOLD,width=12)
d.ellipse([597,604,654,666],fill=BLUE,outline=GOLD,width=6)
d.text((675,640),'diamond\npateca',fill=BLUE,font=F[22])
for x,y in [(300,748),(900,760)]: d.ellipse([x,y,x+48,y+34],outline=GOLD,width=7)
callout(d,1110,240,560,'Paes’s physical description: medium height, fair complexion, stout, well-proportioned body, and smallpox marks on the face.',26)
callout(d,1110,460,560,'Reception dress: white cloth embroidered with gold roses, diamond pateca at the neck, and a brocade cap.',26)
callout(d,1110,670,560,'Court poetry gives the ideal king: radiant, majestic, lion-shouldered, and always victorious.',26)
d.text((135,1018),'Caption: Kṛṣṇa Deva Rāya as Paes described him, with court dress recorded during the Portuguese reception.',fill=INK,font=F[28])
im.save(OUT/'krishna-deva-raya-appearance.png',quality=95)
print(OUT/'krishna-deva-raya-appearance.png')
