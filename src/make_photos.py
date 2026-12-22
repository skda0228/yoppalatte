"""원본 사진을 사이트 크기로. python3 src/make_photos.py 원본폴더
원본 이름은 photos.json의 file과 같은 이름(확장자 무관). 머리 사진은 1600x640과 640x480(-s), 본문 사진은 960x640. 만들 때만 Pillow 필요."""
import glob
import os
import sys

from PIL import Image, ImageOps

import photos

ROOT = os.path.dirname(photos.HERE)


def cut(im, w, h, pos):
    x, y = (float(v.strip('%')) / 100 for v in (pos or '50% 50%').split())
    im = ImageOps.exif_transpose(im).convert('RGB')
    if im.width < w * .6:
        print('   작은 원본:', im.size)
    return ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(x, y))


def save(im, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path, 'JPEG', quality=76, optimize=True, progressive=True)          # 원본의 부가 정보(위치 등)는 옮기지 않음
    print(f'{os.path.relpath(path, ROOT):36s}{os.path.getsize(path) / 1024:6.0f} KB')


for kind, ps in (('scene', photos.SCENE.values()), ('rows', [p for r in photos.ROWS.values() for p in r])):
    for p in ps:
        src = [f for f in glob.glob(os.path.join(sys.argv[1], '*')) if os.path.splitext(os.path.basename(f))[0] == os.path.basename(p['file'])[:-4]]
        if not src:
            raise SystemExit('원본 없음: ' + p['file'])
        im = Image.open(src[0])
        out = os.path.join(ROOT, p['file'])
        if kind == 'scene':
            save(cut(im, 1600, 640, p.get('pos')), out)
            save(cut(im, 640, 480, p.get('pos')), os.path.join(ROOT, photos.small(p)))
        else:
            save(cut(im, 960, 640, p.get('pos')), out)
