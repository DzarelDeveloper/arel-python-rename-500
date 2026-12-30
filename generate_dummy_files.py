from pathlib import Path
from PIL import Image,ImageDraw
from shutil import copyfileobj
import random
root=Path(__file__).resolve().parent
orig=root/'photos_original'
work=root/'photos_working'
orig.mkdir()
work.mkdir()
for i in range(500):
 rng=random.Random(i)
 name=['IMG_20261201_%03d','DSC_%04d','photo_%d','camera_%04d'][i%4]%(i+1)+'.jpg'
 im=Image.new('RGB',(160,108),rng.choice(['#7bdaf4','#ffb392','#bdc0fd','#ffe0ad']))
 d=ImageDraw.Draw(im)
 x=rng.randrange(15,130)
 d.ellipse((x,12,x+25,37),fill='#fff6b4')
 for j,c in enumerate(['#698ab2','#375f87','#166674']):
  for a in range(-25,180,65):
   d.polygon([(a-55,108),(a,rng.randrange(32,70)+j*14),(a+74,108)],fill=c)
 d.rectangle((0,91,160,108),fill='#53b6b9')
 with (orig/name).open('xb') as f:im.save(f,'JPEG',quality=91)
 with (orig/name).open('rb') as a,(work/name).open('xb') as b:copyfileobj(a,b)
