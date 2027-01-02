import sys, glob
from PIL import Image
a, b = int(sys.argv[1]), int(sys.argv[2]); name = sys.argv[3]
ims = [Image.open(f'out/book_p{i}.png') for i in range(a, b + 1)]
w, h = ims[0].size; s = 0.62; W, H = int(w*s), int(h*s)
cols = 3; rows = (len(ims) + cols - 1) // cols
sh = Image.new('RGB', (W*cols, H*rows), 'white')
for k, im in enumerate(ims):
    sh.paste(im.resize((W, H)), ((k % cols)*W, (k//cols)*H))
sh.save(f'out/{name}.png')
