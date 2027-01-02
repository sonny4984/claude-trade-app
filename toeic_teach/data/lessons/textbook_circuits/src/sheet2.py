import sys
from PIL import Image, ImageDraw
a, b, name = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 6
ims = [Image.open(f'out/book_p{i}.png') for i in range(a, b + 1)]
w, h = ims[0].size; W = 300; H = int(h * W / w)
rows = (len(ims) + cols - 1) // cols
sh = Image.new('RGB', (W*cols, (H+18)*rows), 'white')
d = ImageDraw.Draw(sh)
for k, im in enumerate(ims):
    x, y = (k % cols)*W, (k//cols)*(H+18)
    sh.paste(im.resize((W, H)), (x, y+18)); d.text((x+4, y+2), str(a+k), fill='red')
    d.rectangle([x, y+18, x+W-1, y+18+H-1], outline='#999')
sh.save(f'out/{name}.png')
