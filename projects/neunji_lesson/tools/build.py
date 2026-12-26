import os
ROOT = '/home/user/ppt-master/projects/neunji_lesson'
IMG = ROOT + '/images'
CSS = open(ROOT + '/tools/design.css', encoding='utf-8').read() + '''
.who2 { display: inline-block; min-width: 40px; font-weight: 900; color: #6a4cc9; }
.ex3 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.cardq { display: flex; flex-direction: column; gap: 6px; }
.cardq .q { font-size: 15.5px; font-weight: 700; line-height: 1.45; display: flex; justify-content: space-between; gap: 10px; align-items: flex-end; }
.cardq .q i { font-style: normal; white-space: nowrap; color: #6a4cc9; font-weight: 800; }
.txtc { border-radius: 16px; padding: 10px 14px 10px 44px; font-size: 15px; line-height: 1.7; position: relative; }
.txtc .no { position: absolute; left: 10px; top: 11px; width: 26px; height: 26px; border-radius: 50%; background: #16121f; color: #fff; font-size: 13px; font-weight: 900; text-align: center; line-height: 26px; }
.choice { font-size: 15px; line-height: 1.6; }
.choice b { display: block; font-size: 15.5px; margin-bottom: 2px; }
.choice div { padding-left: 14px; }
.match { display: grid; grid-template-columns: 1fr 90px 1fr; font-size: 16px; line-height: 2.1; }
.match .r { text-align: left; }
.hint { display: inline-block; font-size: 12px; font-weight: 800; color: #fff; background: linear-gradient(135deg,#7b5ae0,#c06fd6); border-radius: 6px; padding: 0 8px; margin-right: 8px; }
.ftbl td, .ftbl th { height: 40px; }
.ftbl td.rowh { text-align: left; }
.ql2 ol { columns: 2; column-gap: 18px; font-size: 15px; }
.ql2 li { break-inside: avoid; }
td { white-space: nowrap; }
.page.p1 { gap: 10px; }
.vocab li { font-size: 16.5px; line-height: 2.4; white-space: nowrap; }
.vocab { width: 100%; min-width: 0; } .vocab .col { min-width: 0; overflow: hidden; }
.vocab ul { column-gap: 8px; }
.p1 .dlg { font-size: 15.5px; row-gap: 2px; }
.p1 .cards span { font-size: 14.5px; padding: 3px 12px; }
'''
TITLE = '7과 · -은지/는지 알다'


def deco(k):
    spots = [('g', 18, 90 + k * 37 % 300, 'right', 20), ('b', 11, 140 + k * 53 % 280, 'right', 52),
             ('g', 12, 700 + k * 41 % 250, 'left', 16), ('b', 9, 420 + k * 29 % 200, 'left', 20)]
    s = ''.join(f'<i class="gem {c}" style="width:{w}px;height:{w}px;top:{t}px;{side}:{v}px"></i>' for c, w, t, side, v in spots)
    d = 90 + k * 7 % 40
    pos = 'bottom:-30px;left:-30px' if k % 2 else 'bottom:-30px;right:-30px'
    return s + f'<i class="orb" style="width:{d}px;height:{d}px;{pos}"></i>'


def doc(pages, title):
    return (f'<!DOCTYPE html>\n<html lang="ru"><head><meta charset="utf-8"><title>{title}</title>'
            f'<style>{CSS}</style></head><body>\n' + '\n'.join(pages) + '\n</body></html>\n')


def conv(items):
    out = ''
    for a, mid, b in items:
        m = f' : {mid}' if mid else ''
        out += f'<span>{a}{m}<span class="arrow">→</span><b>{b}</b></span>'
    return f'<div class="conv">{out}</div>'


def card(ko, ru):
    return f'<div class="card">{ko}<span class="tr">{ru}</span></div>'


# ================= FILE 1: grammar =================
gp = []


def gpage(body, cls='g'):
    k = len(gp)
    gp.append(f'''<section class="page {cls}">{deco(k + 5)}
  <div class="topbar"><b>{TITLE}</b><span>ЗНАТЬ / НЕ ЗНАТЬ, ЧТО…</span></div>
  {body}
  <div class="pnum">{k + 1}</div>
</section>''')


gpage(f'''
<div class="sec">
  <h1>-은지 / -는지 알다<small>«знать, где / когда / кто / что / как / почему / сколько…»</small></h1>
  <div class="glass intro"><ul>
    <li>Выражает, что человек <b>знает</b> что-то.</li>
    <li>Употребляется с вопросительными словами: <b>언제, 어디, 누구, 무엇, 어떻게, 왜, 몇</b> и т.п.</li>
    <li>Чаще всего звучит в вопросе <b>-은지/는지 아세요?</b> — «Вы знаете, …?»</li>
  </ul></div>
</div>
<div class="sec">
  <h2>1) Прилагательные: -은지 알다</h2>
  <p style="font-size:16.5px">Основа на согласную → <b>-은지 알다</b>, основа на гласную → <b>-ㄴ지 알다</b>.</p>
  {conv([("높다", "", "높은지 알다"), ("아프다", "", "아픈지 알다")])}
  <div class="ex3">{card("설악산이 얼마나 <b>높은지</b> 아세요?", "Вы знаете, какой высоты гора Сораксан?")}
  <div class="card"><span class="who2">소라</span>미나 씨가 어디가 <b>아픈지</b> 아세요?<br><span class="who2">지훈</span>배가 아프다고 했어요.<span class="tr">— Вы знаете, что болит у Мины? — Сказала, что живот.</span></div></div>
</div>
<div class="sec">
  <h2>2) Глаголы и 있다/없다: -는지 알다</h2>
  <p style="font-size:16.5px">К основе глагола и к <b>있다 / 없다</b> добавляется <b>-는지 알다</b>.</p>
  {conv([("찾다", "", "찾는지 알다"), ("좋아하다", "", "좋아하는지 알다"), ("없다", "", "없는지 알다")])}
  <div class="ex3">{card("소라 씨가 지금 뭘 <b>찾는지</b> 아세요?", "Вы знаете, что сейчас ищет Сора?")}
  {card("앤디 씨가 무슨 운동을 제일 <b>좋아하는지</b> 아세요?", "Вы знаете, какой спорт Энди любит больше всего?")}</div>
  <div class="card"><span class="who2">A</span>내일 왜 수업이 <b>없는지</b> 아세요?<br><span class="who2">B</span>글쎄요. 선생님한테 물어보세요.<span class="tr">— Вы знаете, почему завтра нет занятий? — Не знаю. Спросите у учителя.</span></div>
</div>''')

gpage(f'''
<div class="sec">
  <h2>3) Прошедшее время: -았/었는지 알다</h2>
  <p style="font-size:16.5px">В основе <b>ㅏ</b> или <b>ㅗ</b> → <b>-았는지 알다</b>, в остальных случаях → <b>-었는지 알다</b>, <b>하다</b> → <b>했는지 알다</b>.</p>
  {conv([("가다", "", "갔는지 알다"), ("울다", "", "울었는지 알다"), ("적다", "", "적었는지 알다"), ("전화하다", "", "전화했는지 알다")])}
  <div class="ex3">{card("제니 씨가 언제 집에 <b>갔는지</b> 아세요?", "Вы знаете, когда Дженни ушла домой?")}
  {card("리엔 씨가 무엇 때문에 <b>울었는지</b> 아세요?", "Вы знаете, из-за чего плакала Лиен?")}
  {card("어제 파티에 온 사람이 왜 <b>적었는지</b> 아세요?", "Вы знаете, почему на вчерашнюю вечеринку пришло мало людей?")}
  {card("조금 전에 누가 <b>전화했는지</b> 아세요?", "Вы знаете, кто сейчас звонил?")}</div>
</div>
<div class="sec">
  <h2>Особые случаи</h2>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;align-items:start">
    <div class="block"><h3><span class="n">①</span>Основа на ㄹ</h3>
      <p style="font-size:16px;line-height:1.55;min-height:50px"><b>ㄹ</b> выпадает.</p>
      {conv([("살다", "", "사는지"), ("멀다", "", "먼지")])}
      {card("미나 씨가 어디에 <b>사는지</b> 아세요?", "Вы знаете, где живёт Мина?")}
      {card("인천이 서울에서 얼마나 <b>먼지</b> 아세요?", "Вы знаете, далеко ли Инчхон от Сеула?")}</div>
    <div class="block"><h3><span class="n">②</span>Основа на ㅂ</h3>
      <p style="font-size:16px;line-height:1.55;min-height:50px"><b>ㅂ</b> меняется на <b>우</b>.</p>
      {conv([("덥다", "", "더운지")])}
      {card("한국에서 몇 월에 날씨가 제일 <b>더운지</b> 아세요?", "Вы знаете, в каком месяце в Корее жарче всего?")}</div>
  </div>
</div>''')

gpage(f'''
<div class="sec">
  <h2>Summary</h2>
  <div class="tbl"><table>
    <tr><th></th><th>Настоящее</th><th>Прошедшее</th></tr>
    <tr><td class="rowh">동사 · глагол</td><td><b>-는지 알다</b><br>먹는지 알다 · 가는지 알다</td><td><b>-았/었는지 알다</b><br>먹었는지 · 갔는지</td></tr>
    <tr><td class="rowh">형용사 · прилагательное</td><td><b>-은지 알다</b><br>좋은지 알다 · 나쁜지 알다</td><td>좋았는지 · 나빴는지</td></tr>
    <tr><td class="rowh">있다 / 없다</td><td><b>-는지 알다</b><br>있는지 알다 · 없는지 알다</td><td>있었는지 · 없었는지</td></tr>
    <tr><td class="rowh">이다 / 아니다</td><td><b>-ㄴ지 알다</b><br>인지 알다 · 아닌지 알다</td><td>(선물)이었는지 · (선물이) 아니었는지</td></tr>
  </table></div>
</div>
<div class="sec">
  <h2>BONUS: -은지/는지 모르다</h2>
  <div class="glass intro"><ul>
    <li><b>-은지/는지 모르다</b> — «не знать, где / что / как…».</li>
  </ul></div>
  <div class="card"><span class="who2">A</span>앤디 씨가 방에서 뭐 해요?<br><span class="who2">B</span>글쎄요. 뭐 <b>하는지 몰라요</b>.<span class="tr">— Что Энди делает в комнате? — Не знаю, что он делает.</span></div>
  <div class="glass intro"><ul>
    <li><b>-은지/는지</b> сочетается не только с <b>알다</b> и <b>모르다</b>, но и с глаголами <b>잊어버리다, 생각나다, 물어보다, 말하다, 이야기하다</b> и т.п.</li>
  </ul></div>
  <div class="ex3">{card("그 사진을 어디에 <b>놓았는지</b> 잊어버렸어요.", "Я забыл, куда положил ту фотографию.")}
  {card("이거 한국말로 어떻게 <b>말하는지</b> 선생님한테 물어봅시다.", "Давайте спросим у учителя, как это сказать по-корейски.")}</div>
</div>''')

open(ROOT + '/grammar.html', 'w', encoding='utf-8').write(doc(gp, '7과 — грамматика -은지/는지 알다'))

# ================= FILE 2: practice =================
OFFSET = len(gp)
pages = []


def page(body, label, tracks=(), cls=''):
    t = ''.join(f'<div class="track" style="top:{tp}px"><small>AUDIO</small>{n}</div>' for n, tp in tracks)
    pages.append(f'''<section class="page {cls}">{deco(len(pages))}
  <div class="topbar"><b>{TITLE}</b><span>{label}</span></div>
  {t}
  {body}
  <div class="pnum">{len(pages) + 1 + OFFSET}</div>
</section>''')


def img(code, h, w='100%', no=None):
    n = f'<span class="no">{no}</span>' if no else ''
    return f'<div class="imgcard" style="height:{h}px;width:{w}"><img src="file://{IMG}/{code}.png">{n}</div>'


def sect(chip, title=''):
    return f'<div class="sect"><span class="chip">{chip}</span>' + (f'<h2>{title}</h2>' if title else '') + '</div>'


def dlg(lines):
    return '<div class="dlg">' + ''.join(f'<span class="n">{a}</span><span>{b}</span>' for a, b in lines) + '</div>'


def task(letter, title, inner):
    return f'<div class="task"><h3><span class="l">{letter}</span>{title}</h3>{inner}</div>'


def chips(items):
    return '<div class="cards">' + ''.join(f'<span>{x}</span>' for x in items) + '</div>'


def prompt(text, k=''):
    kk = f'<span class="k">{k}</span>' if k else ''
    return f'<div class="prompt">{kk}{text}</div>'


def ql(items):
    return '<ol class="q">' + ''.join(f'<li>{x}</li>' for x in items) + '</ol>'


def lines(n, h=34):
    return '<div class="lines">' + f'<div style="height:{h}px"></div>' * n + '</div>'


def pron(text):
    return f'<div class="box" style="padding:6px 14px;font-size:14.5px;align-self:flex-end"><span class="lbl">발음</span>{text}</div>'


# --- 1. 문법1 + 대화1
page(f'''{sect("말하기 · 문법1", "(형용사) -은지 알다, (동사) -는지 알다")}
{prompt("질문해 보세요.")}
<div class="row" style="gap:10px;align-items:center"><span class="bubble">한국 여행할 때 어디가 제일 좋은지 아세요?</span></div>
<div class="ql2">{ql(["(한국 여행할 때 / 어디 / 제일 좋다) 아세요?", "(소라 씨 / 어떤 선물 / 좋아하다) 아세요?", "(경찰서 전화번호 / 몇 번이다) 아세요?", "(한스 씨 / 어제 / 왜 / 학교에 안 왔다) 아세요?", "(리엔 씨 / 어렸을 때 / 어디 / 살았다) 아세요?"])}</div>
{prompt("같이 이야기해 보세요.")}
<div class="card" style="font-size:16px"><span class="who2">A</span>한국에서 어느 섬이 제일 큰지 아세요?<br><span class="who2">B</span>네, 알아요. 제주도요. &nbsp;/&nbsp; 아니요, 어느 섬이 제일 큰지 몰라요.</div>
{chips(["✓ 한국에서 어느 섬이 제일 큰지 아세요?", "서울에서 부산까지 비행기로 얼마나 걸리는지 아세요?", "한국에서 어느 산이 제일 높은지 아세요?", "춘천이 어디에 있는지 아세요?", "한국에서 월드컵을 언제 했는지 아세요?"])}
{sect("말하기 · 대화1", "정보 물어보기")}
{prompt("친구에 대한 좋은 소식을 들었습니다. 그때 어떻게 말합니까?")}
<div class="row" style="align-items:flex-end">{dlg([("제니", "수잔 씨가 다음 달에 결혼한다고 들었어요."), ("투안", "네, 저도 들었어요."), ("제니", "누구하고 결혼하는지 아세요?"), ("투안", "네, 회사 동료하고 결혼한다고 해요."), ("제니", "수잔 씨는 정말 좋겠어요.")])}{pron("동료 [동뇨]<br>좋겠어요 [조케써요]")}</div>
<div class="box"><span class="lbl">다음을 이용해서 대화를 만들어 보세요</span>
<div class="row" style="margin-top:6px;align-items:flex-start"><div style="flex:1">{chips(["“다음 달에 결혼해요.”", "“여행 가요.”", "“좋은 회사에 취직했어요.”", "“큰 집으로 이사했어요.”"])}</div>
<div style="flex:1;font-size:15px;line-height:1.85">누구하고 결혼해요? (회사 동료)<br>어디로 여행 가요? ( <span class="blank" style="min-width:70px"></span> )<br>어느 회사에 취직했어요? ( <span class="blank" style="min-width:70px"></span> )<br>어디로 이사했어요? ( <span class="blank" style="min-width:70px"></span> )</div></div></div>
''', '말하기', tracks=[(44, 560)], cls='p1 spread')

# --- 2. 대화2 + 대화3
page(f'''{sect("말하기 · 대화2", "축하하기")}
{prompt("회사 동료의 결혼 소식을 들었습니다. 축하할 때는 어떻게 말합니까?")}
<div class="row" style="align-items:flex-end">{dlg([("영호", "안녕하세요? 다음 달에 결혼하신다고 들었어요."), ("수잔", "네, 맞아요."), ("영호", "축하합니다. 기쁘시겠어요."), ("수잔", "네, 축하해 주셔서 감사합니다. 같이 식사 한번 해요."), ("영호", "네, 그래요."), ("수잔", "제가 한턱 낼게요.")])}{pron("한턱 낼게요<br>[한텅낼게요]")}</div>
<div class="box"><span class="lbl">다음을 이용해서 대화를 만들어 보세요</span>
<div class="row" style="margin-top:6px;align-items:flex-start;gap:10px"><div style="flex:.8">{chips(["다음 달", "다음 주", "지난달", "어제"])}</div><div style="flex:1.6">{chips(["결혼하시다", "약혼하시다", "좋은 회사에 취직하셨다", "승진하셨다", "월급이 오르다"])}</div><div style="flex:.8">{chips(["기쁘시다", "좋으시다"])}</div></div></div>
<div style="height:14px"></div>
{sect("말하기 · 대화3", "걱정 표현하기")}
{prompt("친구가 요즘 학교에 안 나와서 소식을 묻습니다. 그때 어떻게 말합니까?")}
<div class="row" style="align-items:flex-end">{dlg([("제임스", "히로미 씨가 요즘 학교에 안 나와요.<br>왜 안 나오는지 아세요?"), ("완", "네, 아버지께서 많이 편찮으시다고 들었어요."), ("제임스", "그래요? 걱정되겠어요."), ("완", "히로미 씨한테 한번 전화해 보세요."), ("제임스", "네, 그럴게요.")])}{pron("편찮으시다고<br>[편차느시다고]")}</div>
<div class="box"><span class="lbl">다음을 이용해서 대화를 만들어 보세요</span>
<div class="row" style="margin-top:6px;align-items:flex-start"><div style="flex:2">{chips(["히로미 씨가 요즘 학교에 안 나오다", "렌핑 씨가 요즘 힘이 없다", "한스 씨가 요즘 기분이 안 좋다", "타쿠야 씨가 자주 결석하다", "히로미 씨가 일본에 돌아갔다"])}</div><div style="flex:1">{chips(["걱정되다", "마음이 무겁다"])}</div></div></div>
''', '말하기', tracks=[(45, 96), (46, 590)])

# --- 읽고말하기 cards
cards = [
    ("가", "R-1", "한국 사람들이 꿈에서 돼지를 보면 왜 좋아하는지 아세요?"),
    ("나", "R-2", "설날에 왜 떡국을 먹는지 아세요?"),
    ("다", "R-3", "한국 사람들이 왜 빨간색으로 이름을 안 쓰는지 아세요?"),
    ("라", "R-4", "한국 사람들이 새로 이사한 사람한테 무엇을 선물하는지 아세요?"),
    ("마", "R-5", "한국 건물에서 왜 4층을 F층으로 쓰는지 아세요?"),
    ("바", "R-6", "다리를 떨면 왜 안 되는지 아세요?"),
    ("사", "R-7", "이가 빠지는 꿈을 꾸면<sup>1)</sup> 한국 사람들이 왜 걱정하는지 아세요?"),
    ("아", "R-8", "한국 사람들이 아침에 까치 소리를 들으면 왜 좋아하는지 아세요?"),
]


def qcard(l, code, q, h=205):
    return f'<div class="cardq">{img(code, h, no=l)}<div class="q"><span>{q}</span><i>답 : ___ 번</i></div></div>'


page(f'''{sect("읽고말하기", "무엇이든지 물어보세요")}
{prompt("카드를 보고 같이 이야기해 보세요.")}
<div class="frames">{"".join(qcard(*c) for c in cards[:6])}</div>
''', '읽고말하기')

texts = [
    "한국 사람들은 보통 빨간색으로 이름을 쓰지 않아요. 빨간색으로 이름을 쓰면 나쁜 일이 생긴다고 생각해요<sup>2)</sup>. 그래서 빨간색으로 이름을 쓰는 것을 싫어해요.",
    "한국 사람들은 꿈에서 돼지를 보면 돈이 생길 거라고 생각해요. 그래서 어떤 사람은 돈을 주고 돼지 꿈을 사요.",
    "한국 사람들은 다리를 떨면 복이 나간다고 생각해요. 그래서 한국 사람들은 다리를 떠는 것을 아주 싫어해요.",
    "한국 사람들은 아침에 까치 소리를 들으면 그날 반가운 손님이 온다고 생각해요. 그래서 아침에 까치 소리를 들으면 좋아해요.",
    "한국 사람들은 건물의 4층을 표시할 때 4를 사용하지 않아요. 한국 사람들은 4를 보면 죽음을 생각해요. 왜냐하면 4가 죽음을 뜻하는 한자 死[사] 하고 소리가 같아요.",
    "새로 이사한 사람 집들이에는 보통 비누나 휴지를 선물해요. 비누를 선물 받으면 비누 거품처럼 돈을 많이 벌 거라고 생각해요. 휴지를 선물 받으면 긴 휴지처럼 오래 살 거라고 생각해요.",
    "한국 사람들은 이가 빠지는 꿈을 꾸면 친척 중에서 한 사람이 죽는다고 생각해요. 그래서 한국 사람들은 이런 꿈을 꾸면 걱정해요.",
    "떡국 떡이 길어요. 긴 떡국 떡은 오래 사는 것을 뜻해요. 그래서 한국에서는 한 해를 시작하는 설날에 떡국을 먹어요.",
]
tc = ''.join(f'<div class="txtc box"><span class="no">{i}</span>{t}</div>' for i, t in enumerate(texts, 1))
page(f'''{sect("읽고말하기")}
<div class="frames">{"".join(qcard(*c, h=190) for c in cards[6:])}</div>
{prompt("‘가~아’ 질문에 맞는 답을 찾아서 번호를 쓰세요.")}
<div class="frames" style="gap:10px">{tc}</div>
<div class="fn">1) 꿈을 꾸다 &nbsp;&nbsp; 2) -다고 생각하다</div>
''', '읽고말하기', tracks=[(47, 420)])


def ch(n, q, a, b):
    return f'<div class="choice"><b>{n}. {q}</b><div>㉮ {a}</div><div>㉯ {b}</div></div>'


chs = [
    ch(1, "한국 사람들이 왜 돼지 꿈을 좋아해요?", "돼지 꿈을 꾸면 시험을 잘 볼 거라고 생각해요.", "돼지 꿈을 꾸면 돈이 생길 거라고 생각해요."),
    ch(2, "설날에 왜 떡국을 먹어요?", "떡국 떡이 길어서 이 떡을 먹으면 오래 산다고 생각해요.", "떡국을 먹으면 걱정이 없어진다고 생각해요."),
    ch(3, "한국 사람들이 왜 빨간색으로 이름을 안 써요?", "빨간색으로 이름을 쓰면 나쁜 일이 생긴다고 생각해요.", "빨간색으로 이름을 쓰면 나쁜 사람이 된다고 생각해요."),
    ch(4, "한국 사람들이 왜 새로 이사한 사람한테 비누를 선물해요?", "비누를 선물하면 선물을 받은 사람이 돈을 많이 벌 거라고 생각해요.", "비누를 선물하면 선물을 받은 사람이 오래 살 거라고 생각해요."),
    ch(5, "한국 건물에 왜 4층이 없어요?", "4를 보면 죽음이 생각나서 4를 싫어해요.", "4를 보면 사장님이 생각나서 4를 싫어해요."),
    ch(6, "한국 사람들이 왜 다리를 떠는 것을 싫어해요?", "다리를 떨면 머리가 나빠진다고 생각해요.", "다리를 떨면 복이 나간다고 생각해요."),
    ch(7, "한국 사람들이 이가 빠지는 꿈을 꾸면 어떻게 생각해요?", "이가 빠지는 꿈을 꾸면 친척한테 안 좋은 일이 생겨요.", "이가 빠지는 꿈을 꾸면 친한 친구하고 싸워요."),
    ch(8, "한국 사람들이 아침에 까치 소리를 들으면 어떻게 생각해요?", "좋은 손님이 올 거라고 생각해요.", "그날 날씨가 좋을 거라고 생각해요."),
]
page(f'''{sect("읽고말하기")}
{task("가", "알맞은 답을 고르십시오.", '<div class="box"><div class="ex3" style="gap:12px 18px">' + "".join(chs) + '</div></div>')}
{task("나", "묻고 대답하십시오.", ql(["한국 사람들이 왜 돼지 꿈을 좋아하는지 아세요?", "한국 사람들이 왜 빨간색으로 이름을 안 쓸까요?", "한국에서 보통 이사한 사람한테 어떤 선물을 하는지 아세요?", "한국 사람들이 아침에 까치 소리를 들으면 왜 좋아하는지 말해 보세요.", "위에서 읽은 이야기 중에서 여러분 나라하고 비슷한 것이 있어요?"]))}
{task("다", "소리 내서 읽으십시오. <span class='hint'>발음</span><span class='hint'>끊어 읽기</span>", '<div class="box" style="font-size:16px">긴 떡국 떡은 오래 사는 것을 뜻해요.<br>그래서 한국에서는 한 해를 시작하는 설날에 떡국을 먹어요.</div>')}
''', '읽고말하기', cls='spread')

sums = [("한국 사람들은 왜 돼지 꿈을 꾸면 좋아해요?", "꿈 / 돼지 / 보다 / 돈 / 생기다 / 생각하다"),
        ("왜 빨간색으로 이름을 쓰는 것을 싫어해요?", "빨간색 / 이름 / 쓰다 / 나쁘다 / 일 / 생기다 / 생각하다"),
        ("한국 건물에는 왜 4층이 없어요?", "‘4’ / 죽음 / 뜻하다 / 한자 / 소리 / 같다"),
        ("다리를 떨면 왜 안 돼요?", "다리 / 떨다 / 복 / 나가다 / 생각하다"),
        ("이가 빠지는 꿈을 꾸면 어떻게 돼요?", "이 / 빠지다 / 꿈 / 꾸다 / 친척 / 죽다 / 생각하다")]
sm = ''.join(f'<div style="font-size:16px;line-height:1.6;margin-bottom:6px"><b>{i}. {q}</b><br><span class="hint">대답</span>{h}<div class="lines"><div style="height:30px"></div></div></div>' for i, (q, h) in enumerate(sums, 1))
page(f'''{sect("읽고말하기")}
{task("라", "다음 단어를 이용해서 내용을 요약하십시오.", '<div class="box"><div style="font-size:15px;margin-bottom:6px">• 한국 문화를 설명해 보세요.</div>' + sm + '</div>')}
{task("마", "해 봅시다.", '<div class="prompt">여러분 나라 문화에 대해서 이야기해 보세요. 여러분 나라에는 어떤 미신이 있어요?</div>')}
{task("바", "써 봅시다.", '<div class="box"><div style="font-size:15.5px;font-weight:700">여러분 나라 문화를 소개해 보세요. ‘-은지/는지 아세요?’를 이용해서 질문을 쓰세요. 그리고 대답을 써 보세요.</div>' + lines(5, 36) + '</div>')}
''', '읽고말하기', cls='spread')

# --- 듣고말하기
left = ["보통 돌잔치 때 하는 선물은", "아기가 연필을 집으면", "아기가 돈을 집으면", "아기가 실을 집으면", "미나 씨가 돌잔치 때 집은 것은"]
right = ["돈을 잘 벌겠다고 해요.", "오래 살겠다고 해요.", "금반지예요.", "실이에요.", "공부를 잘 하겠다고 해요."]
mt = '<div class="match">' + ''.join(f'<span>{i}. {l} &nbsp;•</span><span></span><span class="r">• {r}</span>' for i, (l, r) in enumerate(zip(left, right), 1)) + '</div>'
page(f'''{sect("듣고말하기", "돌잔치 때 뭐 집었어요?")}
{prompt("무슨 파티인 것 같아요? 아기가 뭐 하는 것 같아요?")}
{img("L-1", 520)}
<div class="row" style="gap:10px;align-items:center"><span class="bubble">어떤 것이 있어요?</span><span class="bubble">상 위에 있는 물건 중에서 아기가 뭘 집었어요?</span></div>
{task("가", "알맞은 것을 찾아서 줄을 그으십시오.", '<div class="box">' + mt + '</div>')}
''', '듣고말하기', tracks=[(48, 730)])

fillm = ('한국에서는 아기의 첫 번째 생일 잔치를 크게 합니다. 이 생일 잔치를 (ㄷ <span class="blank"></span>)라고 부릅니다. '
         '그날 사람들이 보통 아기한테 (ㄱ <span class="blank"></span>)를 선물합니다. 그리고 아기가 나중에 어떻게 살지 알아보려고 상 위에 여러 가지 물건들을 놓습니다. '
         '아기가 그 중에서 연필을 (ㅈ <span class="blank"></span>)면 나중에 공부를 잘 할 거라고 생각합니다. '
         '돈을 집으면 (ㅂ <span class="blank"></span>)가 되고 실을 집으면 (ㅇ <span class="blank"></span>) 산다고 생각합니다.')
page(f'''{sect("듣고말하기")}
{task("나", "묻고 대답하십시오.", ql(["돌잔치 때 보통 어떤 선물을 해요?", "돌잔치 상에 어떤 물건들을 놓아요?", "돌잔치 상에 왜 그런 물건들을 놓아요?", "어제 돌잔치 때 아기는 무엇을 집었어요? 미나 씨가 그 말을 듣고 뭐라고 했어요?", "돌잔치 상에 있는 물건들은 뭘 뜻해요?"]))}
{task("다", "잘 듣고 빈칸을 채우십시오.", '<div class="box">' + dlg([("앤디 :", '미나 씨는 ① <span class="blank"></span> 때 뭐 집었어요?'), ("미나 :", '② <span class="blank" style="min-width:80px"></span> 이요.'), ("앤디 :", "그럼, 오래 살겠어요."), ("미나 :", "그래서 제가 공부는 못 해요.")]) + '</div>')}
{task("라", "잘 듣고 따라 하십시오. <span class='hint'>억양</span>", '<div class="box">' + dlg([("미나 :", "혹시 돈을 집으면 어떻게 되는지 아세요?"), ("앤디 :", "부자가 될 것 같은데요.")]) + '</div>')}
{task("마", "(&nbsp;&nbsp;&nbsp;)에 알맞은 말을 쓰십시오.", f'<div class="box" style="line-height:2.15;font-size:16px">{fillm}</div>')}
''', '듣고말하기', tracks=[(49, 400), (50, 580)], cls='spread')

rows = ["잔치 이름?", "언제 해요?", "뭐 해요?", "무슨 선물?", "무슨 음식?"]
ft = '<div class="tbl ftbl"><table><tr><th></th><th>여러분 나라의 잔치</th><th>다른 나라의 잔치</th></tr>' + ''.join(f'<tr><td class="rowh">{r}</td><td></td><td></td></tr>' for r in rows) + '</table></div>'
page(f'''{sect("듣고말하기")}
{task("바", "해 봅시다.", '<div class="prompt">여러분 나라의 특별한 잔치를 소개해 보세요. 그리고 다른 나라 잔치 이야기도 들어 보세요.</div><div class="row" style="gap:10px"><span class="bubble">잔치 이름이 뭐예요?</span><span class="bubble">잔치 때 무엇을 해요?</span></div>' + ft)}
{task("사", "써 봅시다.", '<div class="prompt">여러분 나라의 특별한 잔치에 대해서 써 보세요.</div>')}
<div class="box" style="flex:1;display:flex;flex-direction:column"><div class="lines" style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly">{"<div></div>" * 10}</div></div>
''', '듣고말하기')

# --- 단어
M = {"v": "■", "a": "▲", "n": "●", "d": "◆", "e": "□"}


def col(title, items):
    return f'<div class="col"><h4>{title}</h4><ul>' + ''.join(f'<li><span class="mk">{M[k]}</span>{w}</li>' for k, w in items) + '</ul></div>'


c1 = col("대화", [("v", "승진하다"), ("v", "약혼하다"), ("v", "축하하다"), ("v", "취직하다"), ("a", "편찮으시다"), ("e", "마음이 무겁다"), ("e", "월급이 오르다"), ("e", "같이 식사 한번 해요."), ("e", "걱정되겠어요."), ("e", "그럴게요."), ("e", "좋으시겠어요."), ("e", "축하해 주셔서 감사합니다."), ("e", "한턱 낼게요.")])
c2 = col("읽고 말하기", [("v", "뜻하다"), ("v", "죽다"), ("v", "표시하다"), ("n", "건물"), ("n", "까치"), ("n", "돼지"), ("n", "떡국"), ("n", "비누 거품"), ("n", "설날"), ("n", "집들이"), ("n", "층"), ("n", "한자"), ("n", "휴지"), ("e", "꿈을 꾸다"), ("e", "다리를 떨다"), ("e", "돈을 벌다"), ("e", "돈이 생기다"), ("e", "반가운 손님"), ("e", "복이 나가다"), ("e", "이가 빠지다")])
c3 = col("듣고 말하기", [("v", "놓다"), ("v", "집다"), ("n", "금반지"), ("n", "돌잔치"), ("n", "물건"), ("n", "상"), ("n", "실"), ("n", "아기"), ("n", "장난감")])
page(f'''{sect("단어 · 표현")}
<div class="legend"><span><span class="mk">■</span>동사</span><span><span class="mk">▲</span>형용사</span><span><span class="mk">●</span>명사</span><span><span class="mk">◆</span>부사</span><span><span class="mk">□</span>기타 / 표현</span></div>
<div class="vocab">{c1}{c2}{c3}</div>''', '단어 · 표현')

open(ROOT + '/practice.html', 'w', encoding='utf-8').write(doc(pages, '7과 — практика'))
print('grammar', len(gp), 'pages; practice', len(pages), 'pages')
