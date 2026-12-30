"""맨 윗줄 한가운데의 「일러두기」. 글은 여기 한 곳에만 두고, skin.shell()이 모든 쪽에 넣음.
방문한 분께 드리는 인사라 이 글만 존댓말."""
MAIL = 'skda0228@naver.com'
TEXT = [
    '술은 사람의 삶과 역사, 문화가 녹아 있는 참 특별한 마실거리입니다. 그리고 무엇보다 즐거워야 한다는 것이 제 생각입니다.',
    '술의 종류와 역사는 너무나 방대해서, 듣고도 잊어버리기 쉽습니다. 그래서 제가 아는 술의 세계를 이곳에 하나씩 정리하고, 더 즐겁게 마시기 위해 지식을 넓혀 가고 있습니다.',
    '부족하거나 틀린 부분이 있더라도 너그러이 봐 주시고, 언제든 알려 주시면 감사한 마음으로 배우고 고치겠습니다.',
]
BUTTON = '<button type="button" class="note-b" data-pop="note" aria-haspopup="dialog">일러두기</button>'
POP = ('<template id="pop-note"><div class="dlg-t"><h3>일러두기</h3></div>' + ''.join(f'<p class="kw">{x}</p>' for x in TEXT)
       + f'<p><a class="mail" href="mailto:{MAIL}">{MAIL}</a></p></template>')
