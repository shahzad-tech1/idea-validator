"""Render actual Word-exported PDF pages for layout inspection, not evidence."""
import json
from pathlib import Path

import pymupdf
from PIL import Image, ImageDraw

root = Path(__file__).resolve().parents[1] / 'docs/submission/final'
out = root / 'render-inspection'
out.mkdir(exist_ok=True)
pdf = pymupdf.open(root / 'FINAL_PROJECT_REPORT.pdf')
pages = []
for index, page in enumerate(pdf):
    pix = page.get_pixmap(matrix=pymupdf.Matrix(0.8, 0.8))
    path = out / f'page-{index+1:02}.png'
    pix.save(path)
    pages.append({'page': index+1, 'images': len(page.get_images()), 'text_chars': len(page.get_text()), 'has_appendix': 'Appendix A. Authentic screenshot evidence' in page.get_text()})
for start in range(0, len(pdf), 6):
    sheet = Image.new('RGB', (1080, 1560), '#dddddd')
    draw = ImageDraw.Draw(sheet)
    for offset in range(min(6, len(pdf)-start)):
        image = Image.open(out / f'page-{start+offset+1:02}.png')
        image.thumbnail((530, 480))
        x, y = (offset % 2)*540, (offset//2)*520
        sheet.paste(image,(x,y+25))
        draw.text((x+10,y+5),f'Actual PDF page {start+offset+1}',fill='black')
    sheet.save(out / f'contact-{start//6+1}.png')
(out/'page-audit.json').write_text(json.dumps(pages,indent=2),encoding='utf-8')
print(json.dumps({'pages':len(pdf),'appendix_start':[p['page'] for p in pages if p['has_appendix']], 'empty_pages':[p['page'] for p in pages if p['text_chars']<50]},indent=2))
