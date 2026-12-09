import sys
from PIL import Image, ImageDraw, ImageFont
out=sys.argv[1]
W,H=1080,1920
cond=fc=None
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
import glob
IT=(glob.glob("/usr/share/fonts/**/FreeSerifItalic.ttf",recursive=True)+[None])[0]
MO=(glob.glob("/usr/share/fonts/**/JetBrainsMono-Regular.ttf",recursive=True)+glob.glob("/usr/share/fonts/**/DejaVuSansMono.ttf",recursive=True))[0]
def ctext(d,y,t,f,fill):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
# end card overlay: dark gradient bottom + text
im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
for y in range(1150,H):
    a=int(235*min(1,(y-1150)/450)); d.line([(0,y),(W,y)],fill=(0,0,0,a))
f=ImageFont.truetype(B,100); t="implantes dentales"; tw=int(d.textlength(t,font=f))+20
tmp=Image.new("RGBA",(tw,160),(0,0,0,0)); ImageDraw.Draw(tmp).text((10,0),t,font=f,fill=(255,255,255,255))
tmp=tmp.resize((int(tw*0.80),160)); im.alpha_composite(tmp,(int((W-tmp.width)/2),1318))
ctext(d,1462,"en un solo plano",ImageFont.truetype(IT,78),(240,232,222,255))
d.rectangle([(W/2-55,1572),(W/2+55,1577)],fill=(200,30,30,255))
ctext(d,1608,"tus casos reales de antes y después pueden ser un video así",ImageFont.truetype(IT,40),(235,228,220,255))
m=ImageFont.truetype(MO,28)
ctext(d,1680,"[ modelo IA  ·  no es un resultado clínico ]",m,(200,200,200,255))
t="DENTAL GROWTH  ·  GENERADO CON IA  ·  ANUNCIO CONCEPTUAL"; w=d.textlength(t,font=m)+30
x=(W-w)/2; d.rectangle([(x,1745),(x+14,1759)],fill=(200,30,30,255)); d.text((x+30,1736),t,font=m,fill=(235,235,235,255))
im.save(out+"/endcard.png")
# persistent watermark
wm=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(wm); f=ImageFont.truetype(MO,24)
t="DENTAL GROWTH  ·  GENERADO CON IA"; w=d.textlength(t,font=f)+26; x=(W-w)/2
d.rectangle([(x,1803),(x+12,1815)],fill=(200,30,30,230)); d.text((x+26,1795),t,font=f,fill=(255,255,255,200))
wm.save(out+"/watermark.png")
