"""맨 윗줄 한가운데의 「일러두기」. 글은 여기 한 곳에만 두고, skin.shell()이 모든 쪽에 넣음.
방문한 분께 드리는 인사라 이 글만 존댓말."""
MAIL = 'skda0228@naver.com'
TEXT = [
    '저는 술을 사랑하는 사람입니다. 한때 온 세상 술을 다 맛보겠다고 마음먹었지만, 이제는 신체적 한계를 느껴, 마시는 도전에서 배우고 알아 가는 도전으로 바꾸었습니다.',
    '이 사이트는 그런 개인적인 관심과 즐거움으로 만들었습니다. 술의 세계는 너무나 넓고 방대한데 제 배움은 아직 얕아, 전문가께서 보시기에 틀리거나 부족한 내용이 많을 수 있습니다. 너그러이 봐 주시고, 언제든 연락하여 가르쳐 주시면 감사한 마음으로 배우고 고치겠습니다.',
]
BUTTON = '<button type="button" class="note-b" data-pop="note" aria-haspopup="dialog">일러두기</button>'
POP = ('<template id="pop-note"><div class="dlg-t"><h3>일러두기</h3></div>' + ''.join(f'<p class="kw">{x}</p>' for x in TEXT)
       + f'<p><a class="mail" href="mailto:{MAIL}">{MAIL}</a></p></template>')
