import os,re,base64,glob,shutil
from PIL import Image,ImageOps
U='/mnt/user-data/uploads'
M={'portrait':'54_35','saree':'55_36','road':'59_50','hills':'59_49_PM__1_','water':'59_45','together':'59_46','laughter':'05_57','winter':'59_48','rain':'59_49_PM.','evening':'59_51','back':'18_41','smile':'18_28','red':'17_37','peach':'17_13','collage':'17_02','steps':'16_27','pamper':'16_00'}
for n,k in M.items():
    im=ImageOps.exif_transpose(Image.open([f for f in glob.glob(U+'/*') if k in f][0])).convert('RGB')
    if n=='evening': im=im.crop((0,430,960,1235))
    im.thumbnail((1300,1500)); im.save(f'images/{n}.jpg',quality=80,optimize=True)
h=open('index.html').read()
h=h.replace('<link rel="stylesheet" href="style.css">','<style>'+open('style.css').read()+'</style>')
h=h.replace('<script src="script.js"></script>','<script>'+open('script.js').read()+'</script>')
h=re.sub(r'images/(\w+)\.jpg',lambda m:'data:image/jpeg;base64,'+base64.b64encode(open(m[0],'rb').read()).decode(),h)
os.makedirs('/mnt/user-data/outputs',exist_ok=True)
open('/mnt/user-data/outputs/for-mum.html','w').write(h)
shutil.make_archive('/mnt/user-data/outputs/for-mum-project','zip','.')
