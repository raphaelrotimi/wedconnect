from PIL import Image, ImageDraw
S=2048
def rings(fg_only,scale=1.0):
    im=Image.new('RGBA',(S,S),(0,0,0,0) if fg_only else (251,247,239,255))
    d=ImageDraw.Draw(im); gold=(184,151,90,255); c=S/2
    r=S*0.17*scale; w=int(S*0.035*scale); off=r*0.62
    for dx in(-off,off):
        d.ellipse([c+dx-r,c+r*0.35-r,c+dx+r,c+r*0.35+r],outline=gold,width=w)
    t=c-r*1.15; s=r*0.42
    d.polygon([(c,t-s),(c+s*0.8,t),(c,t+s),(c-s*0.8,t)],fill=gold)
    return im
R=Image.LANCZOS
rings(True,0.85).resize((1024,1024),R).save('assets/icon-foreground.png')
Image.new('RGBA',(1024,1024),(251,247,239,255)).save('assets/icon-background.png')
full=rings(False,1.1).resize((1024,1024),R); full.save('assets/icon-only.png')
for n in(192,512): full.resize((n,n),R).save(f'www/icons/icon-{n}.png')
