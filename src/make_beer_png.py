#!/usr/bin/env python3
"""계보 그림 두 장과 1933년의 연결을 한 장의 PNG로.   python3 src/make_beer_png.py
weasyprint, pypdfium2, Pillow가 필요. 계보 그림(beer_tree_*.svg)을 고쳤을 때만 다시 돌림."""
import os, tempfile
import pypdfium2, weasyprint
from PIL import Image, ImageChops
import beer
from art import lt

OUT = os.path.join(os.path.dirname(beer.HERE), 'beer', 'genealogy.png')
box = lambda t, k, sm='': f'<td style="background:{lt(beer.C[k], .82)}"><b>{t}</b>{f"<br><small>{sm}</small>" if sm else ""}</td>'
row = lambda *a: '<tr>' + '<td class="a">1933 설립<br>1945 단절</td>'.join(a[:2]) + '<td class="a">오늘</td>' + a[2] + '</tr>'
H = f'''<!DOCTYPE html><html lang="ko"><meta charset="utf-8"><style>@page{{size:1400px 9000px;margin:0}}body{{margin:0;padding:60px 50px;background:#FFFEFC;color:#2B2623;font:400 17px/1.6 "IBM Plex Sans KR",sans-serif}}
h1,h2{{font-family:"Gowun Batang",serif;margin:0}}h1{{font-size:52px}}h2{{font-size:34px;margin:70px 0 6px}}p{{margin:4px 0 24px;color:#5C5550}}svg{{display:block;width:1300px}}svg text{{font-family:"IBM Plex Sans KR"}}
table{{border-spacing:0 12px;border-collapse:separate;width:1100px}}td{{padding:14px;border-radius:12px;text-align:center}}td.a{{font-size:14px;line-height:1.4;color:#7B736C}}small{{color:#7B736C}}.f{{margin-top:50px;padding-top:20px;border-top:1px solid #EBE6DF;font-size:15px;color:#7B736C}}</style>
<h1>한일 맥주 계보도</h1><p>한 장으로 잇는 두 나라의 혈통</p>
<h2>일본 맥주 150년: 통합과 분리</h2><p>선이 모이면 합병, 갈라지면 분할</p>{beer.tree("jp")}
<h2>1933년, 일본의 두 자본이 한반도에 세운 두 회사</h2><p>설립 자본의 이야기일 뿐, 오늘의 하이트진로·OB맥주는 일본 모회사들과 지분·경영상 무관</p>
<table>{row(box("대일본맥주", "sapporo", "現 삿포로 · 아사히 계열"), box("조선맥주", "hite"), box("하이트진로", "hite"))}{row(box("기린맥주", "kirin", "現 기린홀딩스"), box("소화기린맥주", "ob"), box("OB맥주", "ob"))}</table>
<h2>한국 맥주 90년: 평행선과 엇갈린 교차</h2><p>움직이는 것은 중간에 끼어든 제3의 선, 진로뿐</p>{beer.tree("kr")}
<div class="f"><b>SK YOPPALATTE LAB</b> 제작, 2026.12.22. Google Drive 「주류학개론 / 맥주」 자료 기준. 아이콘과 제품 그림은 브랜드 로고가 아닌 자체 제작.</div></html>'''
with tempfile.TemporaryDirectory() as d:
    f = os.path.join(d, 'a.pdf')
    weasyprint.HTML(string=H).write_pdf(f)
    im = pypdfium2.PdfDocument(f)[0].render(scale=2 * 96 / 72).to_pil().convert('RGB')
bb = ImageChops.difference(im, Image.new('RGB', im.size, im.getpixel((4, im.height - 4)))).getbbox()
im = im.crop((0, 0, im.width, bb[3] + 90)).quantize(96)
im.save(OUT, optimize=True)
print(OUT, im.size, os.path.getsize(OUT) // 1024, 'KB')
