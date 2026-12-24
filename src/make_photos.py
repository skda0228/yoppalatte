"""원본 사진을 사이트 크기로. python3 src/make_photos.py 원본폴더
원본 이름은 photos.json의 "orig"(파일 이름). 만들 때만 Pillow 필요. 원본의 부가 정보(위치 등)는 옮기지 않음."""
import os
import sys

from PIL import Image, ImageOps

import photos

ROOT = os.path.dirname(photos.HERE)
total = 0


def make(p, size, path):
    global total
    im = ImageOps.exif_transpose(Image.open(os.path.join(sys.argv[1], p['orig']))).convert('RGB')
    x, y, *z = (float(v.strip('%')) / 100 for v in p.get('pos', '50% 50%').split())
    if z:                                                                      # 셋째 숫자: 원본에서 쓸 넓이(%)
        w, h = im.width * z[0], im.height * z[0]
        im = im.crop(tuple(round(v) for v in ((im.width - w) * x, (im.height - h) * y, (im.width - w) * x + w, (im.height - h) * y + h)))
    if im.width < size[0] * .9:
        print('  작은 원본', path, im.size)
    path = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    ImageOps.fit(im, size, Image.LANCZOS, centering=(x, y)).save(path, 'JPEG', quality=74, optimize=True, progressive=True)
    total += os.path.getsize(path)


for p in photos.BAND.values():
    make(p, photos.SIZE['band'], p['file'])
for k, p in photos.CARD.items():
    make(p, photos.SIZE['card'], p['file'])
    if k == 'sul':
        make(p, photos.SIZE['wide'], photos.wide(p))
for r in photos.ROWS.values():
    for p in r:
        make(p, photos.SIZE[len(r)], p['file'])
print(len(photos.ALL), '자리', round(total / 1048576, 1), 'MB')
