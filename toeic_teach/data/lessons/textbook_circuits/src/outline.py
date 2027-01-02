# 차례 → PDF 책갈피
import json, sys
from pypdf import PdfReader, PdfWriter
src, dst = sys.argv[1], sys.argv[2]
ol = json.load(open(src.replace('.pdf', '_outline.json')))
r = PdfReader(src); w = PdfWriter(clone_from=r)
w.add_outline_item('표지', 0)
toc_pg = 4
w.add_outline_item('차례', toc_pg)
parent = None
for o in ol:
    if o['page'] < 0: continue
    if o['lv'] == 1:
        parent = w.add_outline_item(o['title'].strip(), o['page'])
    else:
        w.add_outline_item(o['title'], o['page'], parent=parent)
w.page_mode = '/UseOutlines'
w.add_metadata({'/Title': '전자공학 기초 (제2판)', '/Subject': '회로 · 전자기 · 반도체 · 디지털 논리'})
w.write(dst)
print('outline', len(ol))
