"""Cut the item art out of a Frosthaven shop item card (120+, with price coin) and centre it on a 1600x900 #EAEAEA canvas.

Usage: python cut_item_shop.py <card.png> <output.png> <shop_template.png> [T=30] [OPEN=1] [KEEP=0.08]
Like cut_item.py, but with a larger art box and a round mask over the price coin. See SKILL.md.
"""
import sys
from PIL import Image, ImageFilter
import numpy as np
from scipy import ndimage
src,dst,tmpl=sys.argv[1],sys.argv[2],sys.argv[3]
box=(2,62,389,292)
a=np.asarray(Image.open(src).convert('RGB')).astype(float)[box[1]:box[3],box[0]:box[2]]
t=np.asarray(Image.open(tmpl).convert('RGB')).astype(float)[box[1]:box[3],box[0]:box[2]]
d=np.sqrt(((a-t)**2).sum(-1))
T=float(sys.argv[4]) if len(sys.argv)>4 else 30
OP=int(sys.argv[5]) if len(sys.argv)>5 else 1
KP=float(sys.argv[6]) if len(sys.argv)>6 else 0.08
fg=d>T
yy,xx=np.mgrid[box[1]:box[3],box[0]:box[2]]
fg&=((xx-318)**2+(yy-255)**2)>44**2
if OP: fg=ndimage.binary_opening(fg,iterations=OP)
lab,n=ndimage.label(fg)
sizes=ndimage.sum(fg,lab,range(1,n+1))
keep=[i+1 for i,s in enumerate(sizes) if s>KP*sizes.max()]
fg=ndimage.binary_fill_holes(np.isin(lab,keep))
alpha=Image.fromarray((fg*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
o=Image.fromarray(a.astype(np.uint8)).convert('RGBA');o.putalpha(alpha)
o=o.crop(alpha.getbbox())
W,H=1600,900;f=min(H*0.8/o.height,W*0.9/o.width)
o=o.resize((round(o.width*f),round(o.height*f)),Image.LANCZOS)
c=Image.new('RGBA',(W,H),(234,234,234,255));c.alpha_composite(o,((W-o.width)//2,(H-o.height)//2))
c.convert('RGB').save(dst,'PNG')
