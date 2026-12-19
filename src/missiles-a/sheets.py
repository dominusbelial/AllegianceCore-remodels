"""Assemble the review sheets from studio.py and the supplied texture views."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.dont_write_bytecode = True
from build import families, models

studio = Path(sys.argv[1])
base = Path("work")
title = dict(mis01="EMP", mis03="Killer Swarm",mis06="Seeker",mis05="Dumbfire",
             mis07="Hunter",mis08="Hunter Killer / Quickfire",mis09="Killer",
             mis10="Nerve Gas",mis11="Anti-Base",mis15="MRT Anti-Base",
             mis12="Cruise",mis13="Tactical Nuke",mis14="Seismic / Torpedo",
             mis02="Aleph Resonator",artifact="Artifact")
ink="#10151c"
ice="#e6edf3"
aqua="#74dcd5"
mute="#9cafc1"
line="#2b3742"

def label(x,y,text,size,color=ice,face='-M',anchor='lm'):
    font=ImageFont.truetype('/usr/share/fonts/truetype/ubuntu/Ubuntu'+face+'.ttf',size)
    pen.text((x,y),text,fill=color,font=font,anchor=anchor)

def plate(n,view,native=False):
    # The supplied top render crops the ends of the slender missiles.
    if native and not (view=='top' and n in ('mis01','mis05')):
        im=Image.open(f'ref/views/{n}/tex_{view}.png').convert('RGB')
        rect=im.convert('L').point(lambda c:255 if c>5 else 0).getbbox()
    else:
        im=Image.open(studio/f'{"ref" if native else "work"}_{n}_{view}.png').convert('RGBA')
        rect=im.getbbox()
    im=im.crop(rect)
    return im.transpose(Image.Transpose.ROTATE_90) if view=='top' else im

def place(im,x,y,w,h):
    scale=min(w/im.width,h/im.height)
    im=im.resize((round(im.width*scale),round(im.height*scale)),Image.Resampling.LANCZOS)
    page.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2),im if im.mode=='RGBA' else None)

def triangles(n):
    report=json.loads((base/f'check_{n}.json').read_text())
    return next(r['message'].split()[0] for r in report['results'] if r['id']=='F1 budget')

for n in families:
    heights = [580,580,290,270]
    if n=='artifact': heights=[750,750,730,710]
    elif n=='mis02': heights=[635,635,544,544]
    elif n in ['mis12','mis13']: heights=[602,602,520,293]
    page=Image.new('RGB',(1792,230+sum(heights)+18),ink)
    pen=ImageDraw.Draw(page)
    label(40,44,'MISSILES A'+'    /    MESH REVIEW',23,aqua,'Mono-B')
    label(40,108,n+'    '+title[n],52)
    label(1750,103,'  ·  '.join(families[n]),28,mute,'Mono-R','rm')
    label(458,191,'NATIVE',26,mute,'Mono-B','mm')
    label(1334,191,'SCULTA    /    '+triangles(n)+' TRIANGLES',26,aqua,'Mono-B','mm')
    y=222
    for k,(key,desc) in enumerate(zip(['iso','iso_rear','top','right'],['ISO','ISO REAR','TOP','RIGHT'])):
        h=heights[k]
        for j in [0,1]:
            x=24+j*876
            pen.rectangle((x,y,x+867,y+h-8),'black')
            label(x+19,y+29,desc,20,mute,'Mono-R')
            place(plate(n,key,j==0),x+32,y+44,804,h-74)
        y+=h
    page.save(base/f'compare_{n}.png')

page=Image.new('RGB',(2112,2674),ink)
pen=ImageDraw.Draw(page)
label(41,53,'MISSILES A    /    SCULTA',26,aqua,'Mono-B')
label(40,120,'Identification colours',59)
label(2071,118,'06 MESHES    /    15 MODELS',28,mute,'Mono-R','rm')
for i,n in enumerate(models):
    x=32+686*(i%3)
    y=187+493*(i//3)
    pen.rectangle((x,y,x+675,y+482),'#1c2530')
    label(x+26,y+39,n,27,aqua,'Mono-B')
    label(x+649,y+39,title[n],27,ice,'-M','rm')
    pen.line((x+24,y+74,x+652,y+74),line,2)
    place(plate(n,'iso'),x+30,y+86,616,377)
page.save(base/'compare_variants.png')
