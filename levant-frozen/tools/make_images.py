from PIL import Image
import os, glob
SRC='/tmp/src'; OUT='assets/img'
os.makedirs(OUT, exist_ok=True)
SIZES=[480,900,1400]
for f in sorted(glob.glob(SRC+'/*.jpg')):
    slug=os.path.splitext(os.path.basename(f))[0]
    im=Image.open(f).convert('RGB')
    for w in SIZES:
        if w> im.width: w=im.width
        h=round(im.height*w/im.width)
        r=im.resize((w,h), Image.LANCZOS)
        r.save(f'{OUT}/{slug}-{w}.webp','WEBP',quality=80,method=6)
        if w==900:
            r.save(f'{OUT}/{slug}-900.jpg','JPEG',quality=78,optimize=True,progressive=True)
    print(slug, im.size)
# OG image 1200x630 from hero
im=Image.open(SRC+'/hero-frozen-mix.jpg').convert('RGB')
tw,th=1200,630
s=max(tw/im.width, th/im.height)
r=im.resize((round(im.width*s), round(im.height*s)), Image.LANCZOS)
l=(r.width-tw)//2; t=(r.height-th)//2
r.crop((l,t,l+tw,t+th)).save(f'{OUT}/og-cover.jpg','JPEG',quality=82,optimize=True)
print('og done')
