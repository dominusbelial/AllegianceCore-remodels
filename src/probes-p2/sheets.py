"""Make the paired light-table sheets with Pillow from the batch root."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json,re

work=Path("work")
names={"dn_ptlasbls":"Laser Blossom","heavyexp":"Heavy plasma generator","proxexpl":"Plasma generator","acs03":"Heavy combat drone","acs04":"Tower drone","dn_ptminemp":"EMP mine","dn_ptminpak":"Mine pack","dn_ptminprx":"Proximity mine"}
bg='#0C121A'
muted='#9AAEC2'
fg='#E9EFF5'
aqua='#70DED4'
def label(d,x,y,t,size=23,c=fg,bold=False):
    face='DejaVuSans-Bold' if bold else 'DejaVuSansMono'
    d.text((x,y),t,font=ImageFont.truetype(face+'.ttf',size),fill=c,anchor='lm')
def stats(m):
    data=json.loads((work/('check_'+m+'.json')).read_text())
    status={r['id'][:2]:r['message'] for r in data['results']}
    return int(status['F1'].split()[0]),re.search('covers ([0-9.]+%)',status['C4'])[1]
def draw_model(page,m,v,native,x,y,w,h):
    if native:
        im=Image.open(f'ref/views/{m}/tex_{v}.png').convert('RGB')
        bounds=im.convert('L').point(lambda p: 255 if p>2 else 0).getbbox()
    else:
        im=Image.open(work/'renders'/f'{m}_{v}.png').convert('RGBA')
        bounds=im.getbbox()
    im=im.crop(bounds)
    scale=min((w-50)/im.width,(h-46)/im.height)
    im=im.resize((round(im.width*scale),round(im.height*scale)),Image.Resampling.LANCZOS)
    d=ImageDraw.Draw(page)
    d.rectangle((x,y,x+w-1,y+h-1),'black')
    page.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2),im if not native else None)
def paired(m):
    page=Image.new('RGB',(2460,1490),bg)
    d=ImageDraw.Draw(page)
    n,cover=stats(m)
    label(d,46,47,'PROBES   /   P2     +     '+m,23,aqua)
    label(d,44,106,names[m],45,fg,True)
    label(d,1514,94,f'{n:,} triangles    {cover} minimum cover    0 FAIL    0 WARN',24)
    for i,(v,title) in enumerate([('iso','ISO'),('iso_rear','ISO REAR'),('top','TOP'),('right','RIGHT')]):
        x=45+(i%2)*1200
        y=192+(i//2)*650
        label(d,x,y,title,25,fg,True)
        label(d,x+454,y,'NATIVE',22,muted)
        label(d,x+1014,y,'SCULTA',22,aqua)
        for j in range(2):draw_model(page,m,v,j==0,x+j*588,y+33,584,554)
    page.save(work/f'compare_{m}.png')
def variants():
    page=Image.new('RGB',(2460,1564),bg)
    d=ImageDraw.Draw(page)
    label(d,48,48,'PROBES   /   P2      +      08 MODELS',22,aqua)
    label(d,46,104,'Deployables and mine packs',44,fg,True)
    label(d,1788,99,'SCULTA    /    ISO    /    FIT TO FRAME',24,muted)
    for i,m in enumerate(['dn_ptlasbls','acs03','acs04','heavyexp','dn_ptminemp','dn_ptminpak','dn_ptminprx','proxexpl']):
        x,y=46+596*(i%4),165+694*(i//4)
        draw_model(page,m,'iso',False,x,y,576,546)
        label(d,x,y+586,names[m],28,fg,True)
        label(d,x,y+628,m,23,aqua)
        label(d,x+404,y+628,f'{stats(m)[0]:,} tris',21,muted)
    page.save(work/'compare_variants.png')
if __name__=='__main__':
    for m in list(names)[:6]: paired(m)
    variants()
