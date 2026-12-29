import fitz,os,io
from PIL import Image
os.makedirs('art',exist_ok=True);seen={};n=0
for s in (1,2,3):
    d=fitz.open(f's{s}.pdf')
    for p in range(1,174):
        for im in d[p-1].get_images(full=True):
            if im[2]<350 or (s,im[0]) in seen: continue
            seen[(s,im[0])]=1
            x=d.extract_image(im[0]);I=Image.open(io.BytesIO(x['image'])).convert('RGB')
            if im[1]:
                m=Image.open(io.BytesIO(d.extract_image(im[1])['image'])).convert('L').resize(I.size);I.putalpha(m);I.save(f'art/{s}-{p}-{im[0]}.png')
            else: I.save(f'art/{s}-{p}-{im[0]}.jpg',quality=94)
