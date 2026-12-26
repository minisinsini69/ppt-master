import os
ROOT = '/home/user/ppt-master/projects/pyeonida_lesson'
IMG = ROOT + '/images'
CSS = open(ROOT + '/tools/design.css', encoding='utf-8').read() + '''
.who2 { display: inline-block; min-width: 40px; font-weight: 900; color: #a27424; }
.ex3 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.cardq { display: flex; flex-direction: column; gap: 6px; }
.cardq .q { font-size: 15.5px; font-weight: 700; line-height: 1.45; display: flex; justify-content: space-between; gap: 10px; align-items: flex-end; }
.cardq .q i { font-style: normal; white-space: nowrap; color: #a27424; font-weight: 800; }
.txtc { border-radius: 16px; padding: 10px 14px 10px 44px; font-size: 15px; line-height: 1.7; position: relative; }
.txtc .no { position: absolute; left: 10px; top: 11px; width: 26px; height: 26px; border-radius: 50%; background: #16121f; color: #fff; font-size: 13px; font-weight: 900; text-align: center; line-height: 26px; }
.choice { font-size: 15px; line-height: 1.6; }
.choice b { display: block; font-size: 15.5px; margin-bottom: 2px; }
.choice div { padding-left: 14px; }
.match { display: grid; grid-template-columns: 1fr 90px 1fr; font-size: 16px; line-height: 2.1; }
.match .r { text-align: left; }
.hint { display: inline-block; font-size: 12px; font-weight: 800; color: #fff; background: linear-gradient(135deg,#b8893a,#dcb469); border-radius: 6px; padding: 0 8px; margin-right: 8px; }
.ftbl td, .ftbl th { height: 40px; }
.ftbl td.rowh { text-align: left; }
.ql2 ol { columns: 2; column-gap: 18px; font-size: 15px; }
.ql2 li { break-inside: avoid; }
td { white-space: nowrap; } th { white-space: nowrap; }
.page.p1 { gap: 10px; }
.vocab li { font-size: 16.5px; line-height: 2.4; white-space: nowrap; }
.vocab { width: 100%; min-width: 0; } .vocab .col { min-width: 0; overflow: hidden; }
.vocab ul { column-gap: 8px; }
.p1 .dlg { font-size: 15.5px; row-gap: 2px; }
.p1 .cards span { font-size: 14.5px; padding: 3px 12px; }
'''
TITLE = '3과 · -은/는 편이다 · -긴 하다'


def deco(k):
    spots = [('g', 18, 90 + k * 37 % 300, 'right', 20), ('b', 11, 140 + k * 53 % 280, 'right', 52),
             ('g', 12, 700 + k * 41 % 250, 'left', 16), ('b', 9, 420 + k * 29 % 200, 'left', 20)]
    s = ''.join(f'<i class="gem {c}" style="width:{w}px;height:{w}px;top:{t}px;{side}:{v}px"></i>' for c, w, t, side, v in spots)
    d = 90 + k * 7 % 40
    pos = 'bottom:-30px;left:-30px' if k % 2 else 'bottom:-30px;right:-30px'
    return s + f'<i class="orb" style="width:{d}px;height:{d}px;{pos}"></i>'


FIT = '''
<script>
function fitAll(){document.querySelectorAll('section.page').forEach(pg=>{
 const f=pg.querySelector(':scope > .fit'); if(!f) return;
 pg.style.justifyContent='flex-start';
 if(!f.classList.contains('nofit')){
  const r=f.getBoundingClientRect(); const W=r.width, H=r.height;
  f.style.flex='none'; f.style.justifyContent='flex-start';
  const ok=z=>{f.style.zoom=z; f.style.width=(W/z)+'px'; f.style.height='auto'; return f.getBoundingClientRect().height<=H+1 && [...f.querySelectorAll('.tbl, .box, .card, .glass')].every(e=>e.scrollWidth<=e.clientWidth+1);};
  let lo=0.8,hi=1.32; if(ok(hi)){lo=hi;} else {for(let i=0;i<14;i++){const m=(lo+hi)/2; if(ok(m)) lo=m; else hi=m;}}
  ok(lo); f.style.height=(H/lo)+'px'; f.style.justifyContent='space-between';}
 const pr=pg.getBoundingClientRect(); const anchors=f.querySelectorAll('.sect, .task');
 pg.querySelectorAll(':scope > .track').forEach(t=>{const a=anchors[+t.dataset.k]; if(a) t.style.top=(a.getBoundingClientRect().top-pr.top-6)+'px';});
});}
document.fonts.ready.then(fitAll);
</script>'''


def doc(pages, title):
    return (f'<!DOCTYPE html>\n<html lang="ru"><head><meta charset="utf-8"><title>{title}</title>'
            f'<style>{CSS}</style></head><body>\n' + '\n'.join(pages) + '\n' + FIT + '\n</body></html>\n')


def conv(items):
    out = ''
    for a, mid, b in items:
        m = f' : {mid}' if mid else ''
        out += f'<span>{a}{m}<span class="arrow">→</span><b>{b}</b></span>'
    return f'<div class="conv">{out}</div>'


def card(ko, ru):
    return f'<div class="card">{ko}<span class="tr">{ru}</span></div>'


def page(body, label, tracks=(), cls=''):
    t = ''.join(f'<div class="track" data-k="{k}"><small>AUDIO</small>{n}</div>' for n, k in tracks)
    nf = ' nofit' if 'flex:1;display:flex' in body else ''
    pages.append(f'''<section class="page {cls}">{deco(len(pages))}
  <div class="topbar"><b>{TITLE}</b><span>{label}</span></div>
  {t}
  <div class="fit{nf}">{body}</div>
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


EXTRA = '''
.scale { position: relative; height: 74px; margin: 4px 6px 0; }
.scale .bar { position: absolute; left: 0; right: 0; top: 30px; height: 10px; border-radius: 99px; background: linear-gradient(90deg,#efe3cc,#dcb469 60%,#9a6a14); }
.scale .t { position: absolute; top: 46px; font-size: 13.5px; font-weight: 700; color: #6b5636; }
.scale .p { position: absolute; top: 6px; font-size: 12px; font-weight: 800; color: #7a6644; transform: translateX(-50%); }
.scale .pin { position: absolute; top: 18px; width: 22px; height: 34px; transform: translateX(-50%); }
.scale .pin:before { content: "▼"; position: absolute; top: -8px; left: 2px; font-size: 20px; color: #2a2118; }
.exa { font-size: 18px; line-height: 1.5; padding: 16px 20px; display: flex; flex-direction: column; gap: 10px; }
.exa .ln { display: grid; grid-template-columns: 34px 1fr; }
.exa .tr { display: block; font-size: 15.5px; color: #7a6644; margin-top: 1px; }
.g .card { font-size: 18px; } .g .intro li { font-size: 18px; line-height: 1.6; } .g p { font-size: 17.5px !important; } .g .conv > span { font-size: 17px; } .g .card .tr { font-size: 15.5px; }
.oxm { font-weight: 900; margin-left: 8px; }
.drill { font-size: 16px; line-height: 1.6; display: grid; grid-template-columns: 26px 1fr; row-gap: 12px; }
.drill .k { font-weight: 900; }
.drill .fill { font-family: "Noto Serif CJK KR", serif; color: #8a5e14; font-weight: 700; border-bottom: 1.5px solid #a27424; padding: 0 8px; }
.wtbl { display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px 10px; font-size: 16px; font-weight: 700; }
.wtbl span { padding: 4px 10px; border-radius: 10px; background: rgba(255,255,255,.55); }
.qa td { text-align: left; height: 36px; }
.qa td.k { width: 60px; text-align: center; font-weight: 800; color: #6b5636; }
.memo td { height: 38px; text-align: left; }
.chk { font-size: 16px; display: flex; flex-wrap: wrap; gap: 8px 10px; }
.chk > span { padding: 5px 14px; border-radius: 999px; background: rgba(255,255,255,.6); font-weight: 700; }
.reading { font-size: 15.2px; line-height: 1.82; text-align: justify; }
.reading p { margin: 0 0 6px; text-indent: 1em; }
.reading .lead { color: #8a5e14; }
.sumg { display: grid; grid-template-columns: 82px repeat(5, 1fr); gap: 10px 10px; font-size: 14.5px; font-weight: 700; text-align: center; align-items: stretch; }
.sumg span { padding: 7px 6px; border-radius: 10px; background: #fffaf0; border: 1.5px solid #d8b878; display: flex; align-items: center; justify-content: center; line-height: 1.25; word-break: keep-all; }
.sumg span.h { background: #2a2118; color: #fff; border-color: #2a2118; }
.mcq { display: grid; grid-template-columns: 90px 1fr; gap: 10px 14px; align-items: center; font-size: 15.5px; line-height: 1.9; }
.mcq .h { font-weight: 900; font-size: 17px; text-align: center; background: #2a2118; color: #fff; border-radius: 12px; padding: 8px 0; }
.sq { display: inline-block; width: 15px; height: 15px; border: 1.6px solid #a27424; border-radius: 3px; vertical-align: -2px; margin-left: 10px; }
.dlg2 { display: grid; grid-template-columns: 1fr 1fr; gap: 0 18px; }
.g .sec { gap: 8px; }
.fit { flex: 1; min-height: 0; display: flex; flex-direction: column; gap: 14px; justify-content: space-between; }
.fit.nofit { justify-content: flex-start; }
.subs { display: grid; grid-template-columns: auto 22px auto 1fr; column-gap: 6px; font-size: 15.5px; line-height: 1.9; }
.subs .d { text-align: center; color: #a27424; font-weight: 800; }
.subs .r { padding-left: 30px; }
.big .dlg { font-size: 18px; row-gap: 9px; grid-template-columns: 76px 1fr; }
.chk > span { font-size: 17px; padding: 8px 20px !important; }
.vocab li { font-size: 15px !important; line-height: 1.8 !important; white-space: normal !important; break-inside: avoid; }
.vocab .col { padding-top: 10px; padding-bottom: 10px; }
'''
CSS += EXTRA

gp = []


def gpage(body, label='-은/는 편이다', cls='g'):
    k = len(gp)
    gp.append(f'''<section class="page {cls}">{deco(k + 5)}
  <div class="topbar"><b>{TITLE}</b><span>{label}</span></div>
  <div class="fit">{body}</div>
  <div class="pnum">{k + 1}</div>
</section>''')


def ln(w, ko, ru):
    return f'<div class="ln"><span class="who2">{w}</span><div>{ko}<span class="tr">{ru}</span></div></div>'


def ex(a, b, ra, rb=None):
    return f'<div class="card exa">{ln("A", a, ra)}{ln("B", b, rb)}</div>'


def sq():
    return '<span class="sq"></span>'


B = '<span class="blank" style="min-width:150px"></span>'

# ---------- 1. -은/는 편이다
gpage(f'''
<div class="sec">
  <h1>-은/는 편이다<small>«довольно…, скорее…, относительно…»</small></h1>
  <div class="glass intro"><ul>
    <li>Говорим, что что-то <b>скорее такое</b>, ближе к одной стороне — без категоричного утверждения.</li>
    <li>Если вы считаете, что Минсу высокий, можно сказать <b>“민수 씨는 큰 편이에요.”</b> — «Минсу довольно высокий / скорее высокий».</li>
  </ul></div>
  <div class="card" style="padding-bottom:6px"><div style="font-size:17px;font-weight:700">카밀라 씨는 테니스를 <b>잘 치는 편이에요</b>.<span class="tr" style="font-weight:400">Камила довольно хорошо играет в теннис.</span></div>
  <div class="scale"><div class="bar"></div><span class="p" style="left:0;transform:none">0%</span><span class="p" style="left:50%">50%</span><span class="p" style="right:0;left:auto;transform:none">100%</span>
  <div class="pin" style="left:72%"></div><span class="t" style="left:0">테니스를 못 치다</span><span class="t" style="right:0">테니스를 잘 치다</span></div></div>
</div>
<div class="sec">
  <h2>Форма</h2>
  <p style="font-size:16.5px">Используется с глаголами, прилагательными, <b>있다/없다</b> и <b>이다/아니다</b>.</p>
  <div class="tbl"><table>
    <tr><th></th><th>глагол</th><th>прилагательное</th><th>있다 / 없다</th><th>이다 / 아니다</th></tr>
    <tr><td class="rowh">настоящее</td><td><b>-는 편이다</b></td><td><b>-은 편이다</b><br><small>после гласной -ㄴ</small></td><td><b>있는 편이다</b><br><b>없는 편이다</b></td><td><b>-인 편이다</b><br><b>아닌 편이다</b></td></tr>
  </table></div>
  {conv([("먹다", "", "먹는 편이다"), ("작다", "", "작은 편이다"), ("크다", "", "큰 편이다"), ("맛있다", "", "맛있는 편이다")])}
</div>
<div class="sec">
  <h2>Ограничение</h2>
  <p style="font-size:16.5px">Не используется, когда факт <b>очевиден и ясен всем</b>.</p>
  <div class="card">그 사람은 한국 사람이니까 당연히 한국어를 <b>잘하는 편이에요</b>. <span class="oxm">✗</span><br>그 사람은 한국 사람이니까 당연히 한국어를 <b>잘해요</b>. <span class="oxm">○</span>
  <span class="tr">Он кореец, поэтому, конечно, хорошо говорит по-корейски.</span></div>
</div>
''')

gpage(f'''
<div class="sec">
  <h2>Примеры</h2>
  <div class="sec">
  {ex("왜 이렇게 학교에 일찍 왔어요?", "제가 아침에 일찍 <b>일어나는 편이어서</b> 그냥 일찍 왔어요.", "Почему ты так рано пришёл в школу?", "Я обычно встаю рано, вот и пришёл рано.")}
  {ex("한스 씨 한국어 실력은 어때요?", "말하기는 좀 힘들지만 읽고 쓰는 것은 <b>잘하는 편이에요</b>.", "Как у Ханса с корейским?", "Говорить трудновато, но читает и пишет довольно хорошо.")}
  {ex("미나 씨 성격은 어때요?", "미나 씨는 성격이 <b>밝은 편이에요</b>. 그래서 항상 웃어요.", "Какой характер у Мины?", "Она довольно жизнерадостная. Поэтому всегда улыбается.")}
  {ex("새로 이사 간 집이 어때요?", "깨끗하고 조용해요. 그런데 방값은 좀 <b>비싼 편이에요</b>.", "Как новый дом?", "Чистый и тихий. Но аренда дороговата.")}
  </div>
  {ex("그 영화 재미있었어요?", "괜찮았어요. <b>재미있는 편이었어요</b>.", "Фильм был интересный?", "Неплохой. Довольно интересный.")}
</div>
''', cls='g spread')

gpage(f'''
<div class="sec">
  <h2>Нюанс 1: глагол + наречие</h2>
  <p style="font-size:16.5px">С <b>глаголом</b> нужно наречие: <b>자주, 많이, 잘</b> и т.п.</p>
  {card("나는 매운 음식을 <b>잘 먹는 편이다</b>.", "Я довольно хорошо ем острое.")}
  {card("저는 영화를 <b>자주 보는 편이에요</b>.", "Я довольно часто смотрю фильмы.")}
  {card("민수 씨는 밥을 <b>많이 먹는 편이에요</b>.", "Минсу ест довольно много.")}
  <div class="card">저는 영화를 <b>보는 편이에요</b>. <span class="oxm">✗</span> &nbsp;→ без наречия звучит неестественно<span class="tr">Нужно: 자주 보는 편이에요 / 많이 보는 편이에요.</span></div>
</div>
<div class="sec">
  <h2>Нюанс 2: прошедшее время</h2>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start">
    <div class="block"><h3><span class="n">①</span>-은/는 편이었다</h3>
      <p style="font-size:15.5px;line-height:1.5;min-height:48px">общая ситуация в прошлом</p>
      {card("어렸을 때 나는 키가 <b>작은 편이었다</b>.", "В детстве я был довольно низким.")}
      {card("고등학교 때 나는 공부를 <b>잘하는 편이었다</b>.", "В старшей школе я учился довольно хорошо.")}</div>
    <div class="block"><h3><span class="n">②</span>-은 편이다</h3>
      <p style="font-size:15.5px;line-height:1.5;min-height:48px">одно событие, завершившееся в прошлом</p>
      {ex("어제 시험 잘 봤어?", "잘 <b>본 편이야</b>. 별로 어렵지 않았어.", "Вчера хорошо сдал экзамен?", "Довольно неплохо. Было не очень трудно.")}</div>
  </div>
</div>
''')

# ---------- 문법1 exercises
wl = ["✓ 운동하다", "음악을 듣다", "관심이 있다", "마시다", "좋아하다", "만들다", "노래를 부르다", "조용하다", "잘하다", "가깝다", "어렵다"]
gpage(f'''
{sect("말하기 · 문법1", "-은/는 편이다")}
<div class="row" style="gap:10px;flex-wrap:wrap"><span class="bubble">지금 사는 기숙사가 어때요?</span><span class="bubble">깨끗하고 편리해서 좋아요. 그런데 방이 좀 작은 편이에요.</span></div>
{prompt("연습해 보세요.")}
<div class="box"><div class="drill">
<span class="k">1</span><span><span class="who2">A</span>새로 이사 간 동네는 어때요?<br><span class="who2">B</span>산이 가까워서 공기가 <span class="fill">깨끗한</span> 편이에요.</span>
<span class="k">2</span><span><span class="who2">A</span>하숙집 음식이 맛있어요?<br><span class="who2">B</span>네, 좀 맵지만 {B} 편이에요.</span>
<span class="k">3</span><span><span class="who2">A</span>극장에 자주 가세요?<br><span class="who2">B</span>네, <span class="blank" style="min-width:300px"></span>.</span>
<span class="k">4</span><span><span class="who2">A</span>한국 음식을 잘 드세요?<br><span class="who2">B</span>네, <span class="blank" style="min-width:300px"></span>.</span>
<span class="k">5</span><span><span class="who2">A</span>음악을 자주 들으세요?<br><span class="who2">B</span>네, <span class="blank" style="min-width:300px"></span>.</span>
</div></div>
{prompt("아래 단어를 이용해서 질문하고 대답하세요.")}
<div class="box"><div class="wtbl">{"".join(f"<span>{w}</span>" for w in wl)}</div></div>
<div class="row" style="gap:10px;flex-wrap:wrap"><span class="bubble">운동을 자주 하세요?</span><span class="bubble">네, 저는 자주 운동하는 편이에요.</span><span class="bubble">아니요, 저는 시간이 없어서 잘 안 하는 편이에요.</span></div>
''', '말하기 · 문법1', cls='g spread')

# ---------- 2. -긴 하다
gpage(f'''
<div class="sec">
  <h1>-긴 하다<small>«…-то …, (но)» · «правда, что…»</small></h1>
  <div class="glass intro"><ul>
    <li>Сокращение от <b>-기는 하다</b>. Выражает <b>своё мнение</b>, которое отличается от того, что можно было ожидать.</li>
    <li>Чаще всего с <b>«но»</b>: <b>-긴 하지만</b> — «…-то …, но …». Обе части говорят <b>об одном и том же</b>.</li>
  </ul></div>
  {ex("새로 이사 간 아파트는 어때요?", "월세가 좀 <b>비싸긴 하지만</b> 깨끗하고 좋아요.", "Как новая квартира?", "Аренда, правда, дороговата, но там чисто и хорошо.")}
</div>
<div class="sec">
  <h2>Форма</h2>
  <p style="font-size:16.5px">Глаголы, прилагательные, <b>있다/없다</b>, <b>이다/아니다</b>: основа + <b>-긴 하다</b>.</p>
  {conv([("비싸다", "", "비싸긴 하다"), ("먹다", "", "먹긴 하다"), ("있다", "", "있긴 하다"), ("학생이다", "", "학생이긴 하다")])}
</div>
<div class="sec">
  <h2>Время выражается в 하다</h2>
  {card("지난번 집은 깨끗하<b>긴 했어요</b>. 하지만 값이 비쌌어요.", "Прошлый дом был, правда, чистым. Но дорогим.")}
</div>
''', '-긴 하다', cls='g spread')

gpage(f'''
<div class="sec">
  <h2>Примеры</h2>
  <div class="sec">
  {ex("요즘 공부를 열심히 하네요.", "공부를 많이 <b>하긴 하지만</b> 성적이 좋아지지 않아서 걱정이에요.", "Ты сейчас так усердно учишься.", "Учусь-то я много, но оценки не растут — переживаю.")}
  {ex("어제 산 운동화 어때요?", "가볍고 <b>좋긴 하지만</b> 값이 비싸요.", "Как кроссовки, что купил вчера?", "Лёгкие и хорошие, но дорогие.")}
  {ex("이 가방 정말 싸요.", "<b>싸긴 하지만</b> 품질은 안 좋은 것 같아요.", "Эта сумка очень дешёвая.", "Дешёвая-то дешёвая, но качество, кажется, плохое.")}
  {ex("집이 학교에서 멀지 않아요?", "네, 좀 <b>멀긴 해요</b>. 하지만 공기가 깨끗해서 좋아요.", "Дом не далеко от школы?", "Да, далековато. Зато воздух чистый.")}
  <div class="card exa">{ln("A", "체육관이 몇 시에 문을 여는지 아세요?", "Вы знаете, во сколько открывается спортзал?")}{ln("B", "잘 모르겠는데요.", "Не знаю.")}{ln("A", "이 학교 학생이 아니에요?", "Вы не студент этой школы?")}{ln("B", "제가 이 학교 <b>학생이긴 해요</b>. 하지만 체육관이 몇 시에 문을 여는지 모르겠어요.", "Студент-то студент, но не знаю, во сколько открывается спортзал.")}</div>
  </div>
</div>''', '-긴 하다')

gpage(f'''
<div class="sec">
  <h2>Нюанс 1: сначала соглашаемся</h2>
  <p style="font-size:16.5px">Вместо того чтобы прямо возразить, сначала <b>соглашаемся</b> с собеседником, а потом говорим своё мнение.</p>
  {ex("한국어 공부가 어렵지요?", "한국어 공부가 <b>어렵긴 하지만</b> 재미있어요.", "Корейский ведь трудный?", "Трудный-то трудный, но интересный.")}
</div>
<div class="sec">
  <h2>Нюанс 2: -긴 하지만 и -지만</h2>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start">
    <div class="block"><h3><span class="n">①</span>-지만</h3>
      <p style="font-size:15.5px;line-height:1.5;min-height:48px">обе части <b>равны</b> по важности</p>
      {card("눈이 오는 날은 <b>좋지만</b> 비가 오는 날은 싫어요.", "Снежные дни люблю, а дождливые — нет.")}</div>
    <div class="block"><h3><span class="n">②</span>-긴 하지만</h3>
      <p style="font-size:15.5px;line-height:1.5;min-height:48px">акцент на <b>второй части</b></p>
      {card("눈이 오는 날이 <b>좋긴 하지만</b> 길이 막혀서 싫어요.", "Снежные дни-то хорошие, но дороги стоят — не люблю.")}</div>
  </div>
</div>
<div class="sec">
  <h2>Summary</h2>
  <div class="tbl"><table>
    <tr><th></th><th>-은/는 편이다</th><th>-긴 하다</th></tr>
    <tr><td class="rowh">значение</td><td>довольно…, скорее…</td><td>…-то …, (но)</td></tr>
    <tr><td class="rowh">глагол</td><td>자주 <b>가는 편이다</b></td><td><b>가긴 하다</b></td></tr>
    <tr><td class="rowh">прилагательное</td><td><b>작은 편이다</b> · <b>큰 편이다</b></td><td><b>작긴 하다</b></td></tr>
    <tr><td class="rowh">있다 / 없다</td><td><b>재미있는 편이다</b></td><td><b>재미있긴 하다</b></td></tr>
    <tr><td class="rowh">прошедшее</td><td><b>작은 편이었다</b> · <b>잘 본 편이다</b></td><td><b>작긴 했다</b></td></tr>
  </table></div>
</div>''', '-긴 하다', cls='g spread')

# ---------- 문법2 exercises
qa = [("한국어 공부가 재미있다"), ("영화 보는 것을 좋아하다"), ("고향에 있는 친구가 보고 싶다"), ("한국 생활이 힘들다")]
qat = '<div class="tbl qa"><table>' + ''.join(f'<tr><td class="k" rowspan="2">{i}</td><td class="k">질문</td><td><b>{q}</b></td></tr><tr><td class="k">대답</td><td></td></tr>' for i, q in enumerate(qa, 1)) + '</table></div>'
gpage(f'''
{sect("말하기 · 문법2", "-긴 하다")}
<div class="row" style="gap:10px;flex-wrap:wrap"><span class="bubble">모니카 씨, 하숙집이 좋다고 들었어요. 하숙비가 비싸겠어요.</span><span class="bubble">네, 비싸긴 해요. 하지만 시설도 좋고 교통도 편리하니까 괜찮아요.</span></div>
{prompt("연습해 보세요.")}
<div class="box"><div class="drill">
<span class="k">1</span><span><span class="who2">A</span>의자가 어때요? 편해요?<br><span class="who2">B</span>네, <span class="fill">편하긴 해요</span>. 하지만 모양이 마음에 안 들어요.</span>
<span class="k">2</span><span><span class="who2">A</span>김치 자주 드세요?<br><span class="who2">B</span>네, {B}. 하지만 별로 좋아하지 않아요.</span>
<span class="k">3</span><span><span class="who2">A</span>그 식당에서 먹은 갈비가 맛있었어요?<br><span class="who2">B</span>네, {B}. 하지만 좀 비쌌어요.</span>
<span class="k">4</span><span><span class="who2">A</span>시험공부 많이 했어요?<br><span class="who2">B</span>네, {B}. 하지만 시험은 잘 못 봤어요.</span>
<span class="k">5</span><span><span class="who2">A</span>지난 주말에 여행 갔다 왔어요?<br><span class="who2">B</span>네, {B}.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;하지만 비가 와서 여행이 재미없었어요.</span>
</div></div>
{prompt("같이 이야기해 보세요.")}
{qat}
<div class="row" style="gap:10px;flex-wrap:wrap"><span class="bubble">한국어 공부가 재미있으세요?</span><span class="bubble">한국어 공부가 재미있긴 하지만 단어를 외우는 것이 힘들어요.</span></div>
''', '말하기 · 문법2', cls='g spread')

open(ROOT + '/grammar.html', 'w', encoding='utf-8').write(doc(gp, '3과 — грамматика и упражнения'))

OFFSET = len(gp)
pages = []
# ================= practice =================
# --- 대화1
page(f'''{sect("말하기 · 대화1", "집의 특징 설명하기")}
{prompt("새로 이사 간 집에 대해서 어떻게 말합니까?")}
{img("D-1", 330)}
{dlg([("미나", "앤디 씨, 이사 잘했어요?"), ("앤디", "네, 친구들이 도와줘서 잘 끝났어요."), ("미나", "이사 간 집은 어때요? 좋아요?"), ("앤디", "네, 좋아요. 지은 지 얼마 안 돼서 깨끗한 편이에요."), ("미나", "그런데 월세가 좀 비싸지 않아요?"), ("앤디", "좀 비싸긴 하지만 괜찮아요."), ("미나", "언제 집들이 한번 하세요."), ("앤디", "네, 그럴게요.")])}
<div class="box"><span class="lbl">다음을 이용해서 대화를 만들어 보세요</span>
<div class="subs" style="margin-top:6px"><span>지은 지 얼마 안 되다</span><span class="d">–</span><span>깨끗하다</span><span class="r">월세가 비싸다</span><span>주택가에 있다</span><span class="d">–</span><span>조용하다</span><span class="r">학교에서 멀다</span><span>집 근처에 산이 있다</span><span class="d">–</span><span>공기가 맑다</span><span class="r">교통이 불편하다</span><span>집 앞에 한강이 보이다</span><span class="d">–</span><span>전망이 좋다</span><span class="r">전세가 비싸다</span><span>쇼핑센터가 멀지 않다</span><span class="d">–</span><span>편리하다</span><span class="r">시끄럽다</span></div></div>
{task("✓", "활용해 보세요. 여러분이 살고 있는 집을 소개해 보세요.", '<div class="row" style="gap:10px;flex-wrap:wrap"><span class="bubble">지금 살고 있는 집이 어때요?</span><span class="bubble">우리 집은 학교에서 가까운 편이에요. 그리고 ……</span></div>')}
''', '말하기', tracks=[(18, 0)], cls='spread')

# --- 대화2
probs = ["싱크대 물이 안 내려가다", "창문이 안 닫히다", "가스가 안 들어오다", "비가 새다", "뜨거운 물이 안 나오다", "불이 안 들어오다", "난방이 안 되다", "화장실 물이 안 내려가다"]
page(f'''{sect("말하기 · 대화2", "집의 문제점 설명하기")}
{prompt("집에 문제가 생겨서 집주인에게 전화합니다. 어떻게 말합니까?")}
{img("D-2", 420)}
{dlg([("집주인", "여보세요."), ("앤디", "여보세요. 안녕하세요? 101호로 이사 온 사람인데요."), ("집주인", "안녕하세요? 방이 마음에 들어요?"), ("앤디", "네, 마음에 들긴 하는데 문제가 좀 생겼어요."), ("집주인", "무슨 문제요?"), ("앤디", "싱크대 물이 안 내려가요. 어떻게 해야 할지 잘 모르겠어요."), ("집주인", "그래요? 그럼, 잠깐만 기다리세요. 제가 지금 가 볼게요.")])}
<div class="box"><span class="lbl">다음을 이용해서 대화를 만들어 보세요</span>
<div style="margin-top:6px">{chips(probs)}</div></div>
''', '말하기', tracks=[(19, 0)], cls='spread')

# --- 과제
prep = [("집의 종류", "원룸 · 아파트 · 주택"), ("지불 방법", "보증금 · 월세/전세"), ("주변 환경", "주택가 · 쇼핑센터 · 은행 · 공원"), ("교통", "지하철역 · 버스 정류장"), ("시설", "가구 · 냉장고 · 옷장 · 침대"), ("크기(㎡)", "")]
prept = '<div class="tbl memo"><table>' + ''.join(f'<tr><td class="rowh" style="width:120px">{a}</td><td>{b}</td></tr>' for a, b in prep) + '</table></div>'
memo = '<div class="tbl memo"><table><tr><th></th><th>가나 부동산</th><th>○○ 부동산</th></tr>' + ''.join(f'<tr><td class="rowh">{a}</td><td></td><td></td></tr>' for a in ["집의 종류", "지불 방법", "주변 환경", "교통", "시설", "크기"]) + '</table></div>'
info = '<div class="box" style="font-size:15.5px;line-height:1.85"><span class="lbl">정보 카드</span><b style="font-size:17px">가나 부동산 · 명하우스</b><br>원룸 30㎡<br>월세 60만 원 (보증금 없음)<br>주택가 / 지하철역에서 걸어서 3분<br>침대, 냉장고, 옷장, 세탁기 있음<br>인터넷 사용 가능</div>'
page(f'''{sect("과제", "부동산에 가서 집을 알아보세요")}
{task("1", "준비 · 나중에 어떤 집으로 이사하고 싶으세요?", prept)}
{task("2", "활동", '<div style="font-size:15.5px;line-height:1.7;margin-bottom:6px">① 집을 소개하는 그룹 A와 집을 구하는 그룹 B로 나누세요.<br>② A는 정보 카드를 보고, B한테 집을 소개하세요. B는 정보를 모아서 마음에 드는 집을 선택하세요.</div><div class="row" style="gap:12px;align-items:flex-start"><div style="flex:1">' + info + '</div><div style="flex:1.35"><span class="lbl" style="font-size:11.5px;font-weight:800;color:#7a5a28">활동 메모지</span>' + memo + '</div></div>')}
{task("3", "정리", '<div class="prompt">어느 집으로 이사하고 싶은지, 왜 그 집을 선택했는지 이야기해 보세요.</div>')}
''', '과제', cls='spread')

d20 = [("중개인", "어서 오세요. 어떻게 오셨어요?"), ("손님", "원룸을 하나 찾고 있는데요."), ("중개인", "아, 좋은 방이 하나 있는데……."), ("손님", "월세예요? 전세예요?"), ("중개인", "월세인데 한 달에 60만 원이에요."), ("손님", "좀 비싼 편인 것 같아요. 그런데 주변 환경은 어때요?"),
       ("중개인", "주택가라서 조용한 편이에요."), ("손님", "시설은요?"), ("중개인", "가구도 다 있고 인터넷도 돼서 편할 거예요."), ("손님", "크기는요?"), ("중개인", "한 30㎡쯤 돼요."), ("손님", "지금 좀 볼 수 있을까요?"), ("중개인", "그럼요, 지금 같이 한번 가 봅시다.")]
# --- 듣고말하기
memo2 = ('<div class="tbl memo"><table><tr><th></th><th>모니카</th><th>소영</th></tr>'
         '<tr><td class="rowh">지금 살고 있는 곳</td><td></td><td></td></tr>'
         '<tr><td class="rowh">장점</td><td>1.</td><td>1.<br>2.</td></tr>'
         '<tr><td class="rowh">단점</td><td>1.<br>2.</td><td><span class="blank" style="min-width:90px"></span> 때문에<br>1.&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;2.</td></tr></table></div>')
page(f'''{sect("과제 · 실제 생활에서는 이렇게 말할 수 있어요")}
<div class="box" style="padding:16px 20px"><div class="big">{dlg(d20)}</div></div>
{sect("듣고말하기", "어떻게 원룸을 찾아야 되지?")}
{task("✓", "듣기 전 · 반 학생들이 어디에서 사는지 물어보고 ✓ 하십시오.", '<div class="chk">' + "".join(f"<span>{sq()} {w}</span>" for w in ["아파트", "주택", "원룸", "하숙집", "기숙사", "오피스텔", "기타"]) + '</div>')}
''', '과제 · 듣고말하기', tracks=[(20, 0)], cls='spread')

page(f'''{sect("듣고말하기")}
{prompt("학교 게시판 앞에서 모니카 씨와 소영 씨가 지금 살고 있는 집에 대해서 이야기합니다.<br>모니카 씨와 소영 씨는 지금 어디에서 살고 있습니까?")}
{img("L-1", 350)}
{prompt("소영 씨는 지금 살고 있는 곳을 좋아합니까?")}
{task("가", "듣고 메모하십시오.", memo2)}
{task("나", "묻고 대답하십시오.", ql(["모니카 씨는 왜 이사를 가고 싶어해요?", "소영 씨는 기숙사 생활의 장점과 단점이 뭐라고 했어요?", "소영 씨는 모니카 씨에게 무엇을 제안했어요?", "두 사람이 함께 살면 어떤 좋은 점이 있어요?", "소영 씨는 왜 집을 인터넷에서 찾아보자고 했어요?", "모니카 씨와 소영 씨는 함께 살게 될까요? 왜 그렇게 생각하세요?"]))}
''', '듣고말하기', tracks=[(21, 0)], cls='spread')

fillm = ('모니카 씨는 <span class="blank" style="min-width:170px"></span>는데 이사를 하고 싶어해요. 왜냐하면 지금 살고 있는 하숙집은 '
         '<span class="blank" style="min-width:170px"></span>서 하숙집을 옮기고 싶어요. 소영 씨는 지금 기숙사에서 살고 있는데 방 친구가 '
         '<span class="blank" style="min-width:170px"></span>서 기숙사 생활이 불편해요. 그래서 모니카 씨와 소영 씨는 원룸을 구해서 함께 살기로 했어요.')
page(f'''{sect("듣고말하기")}
{task("다", "잘 듣고 빈칸을 채우십시오.", '<div class="box">' + dlg([("소영 :", "뭘 그렇게 열심히 보고 있어?"), ("모니카 :", "응, 하숙집 광고."), ("소영 :", '하숙집 ① <span class="blank"></span> ?'), ("모니카 :", "어."), ("소영 :", "왜? 하숙집에 친구들이 많아서 재미있다고 했잖아."), ("모니카 :", '맞아. 그런데 하숙집 아줌마가 좀 ② <span class="blank"></span> .'), ("소영 :", "그래?"), ("모니카 :", '또 집도 ③ <span class="blank"></span> 편이야.')]) + '</div>')}
{task("라", "잘 듣고 따라 하십시오.", '<div class="box" style="font-size:16px">1. 어, 깜짝이야.<br>2. 우리 이렇게 하면 어떨까?</div>')}
{task("마", "다음 요약문을 완성하십시오.", f'<div class="box" style="line-height:2.2;font-size:16px">{fillm}</div>')}
{sect("듣기 후")}
{task("가", "해 봅시다.", '<div class="prompt">지금 살고 있는 집의 장단점을 이야기해 보세요.</div><div class="row" style="gap:10px;flex-wrap:wrap"><span class="bubble">지금 어디에서 살아요?</span><span class="bubble">좋은 점은 뭐예요?</span><span class="bubble">불편한 점은 없어요?</span></div>')}
''', '듣고말하기', tracks=[(22, 1), (23, 2)], cls='spread')

page(f'''{sect("듣고말하기 · 듣기 후")}
{task("✎", "써 봅시다.", '<div class="prompt">여러분은 지금 살고 있는 집을 어떻게 찾았는지 써 보세요.</div>')}
<div class="box" style="flex:1;display:flex;flex-direction:column"><div class="lines" style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly">{"<div></div>" * 13}</div></div>
''', '듣고말하기')

# --- 읽고말하기
rd = '''<p class="lead">저는 중국에서 온 조위인데 지금은 서울에 있는 서강 대학교에서 한국어를 배우고 있습니다. 저는 처음 한국에 오기 전에 어디에서 살아야 할지 걱정이 많았습니다. 유학을 준비하는 분들은 모두 집에 대해서 고민이 많을 거라고 생각합니다. 그래서 한국 유학을 생각하고 있는 분들을 위해서 1년 동안 제가 살아 본 집에 대해서 알려드리겠습니다. 제 경험이 여러분께 도움이 되면 좋겠습니다.</p>
<p>저는 한국에 오기 전에 대학교 기숙사에 대해 알아보고 인터넷으로 신청을 했습니다. 기숙사는 대학교 안에 있고 식당, 매점, 컴퓨터실 등의 시설이 있어서 편리할 것 같았습니다. 기숙사는 2인 1실, 3인 1실, 4인 1실 등이 있고, 기숙사비는 한 학기에 60~80만 원 정도였습니다. 가격도 싸고 시설도 좋아서 꼭 들어가고 싶었는데 추첨에서 떨어져서 들어갈 수 없었습니다.</p>
<p>그래서 친구가 소개해 준 하숙집에서 한국 생활을 시작했습니다. 하숙집은 개인이 운영하는 기숙사라고 생각하면 됩니다. 저는 하숙비 50만 원을 내고 살았는데, 거기에는 식사비와 전기 요금, 수도 요금이 포함됩니다. 제가 산 하숙집은 가족적인 분위기였습니다. 하숙생들이 자주 거실에 모여서 텔레비전도 같이 보고 이야기도 많이 했습니다. 그래서 한국 문화를 빨리 배울 수 있었습니다. 이런 점이 좋긴 했지만 불편한 점도 있었습니다. 화장실과 샤워실을 다른 친구들과 같이 사용해야 했습니다. 특히 아침에는 일어나는 시간이 모두 비슷하니까 화장실을 사용하려면 기다려야 했습니다.</p>
<p>6개월 후에 하숙집에서 나와서 원룸에서 혼자 살기 시작했습니다. 원룸은 30~40㎡ 정도의 작은 방인데 거실과 부엌이 같이 있습니다. 보통 한국 사람들은 전세로 사는데 저는 월세를 내고 있습니다. 원룸은 관리비와 전기 요금, 가스 요금 등을 따로 내야 해서 하숙집보다 비싼 편이긴 하지만 공동생활을 하지 않아도 되니까 좋습니다.</p>
<p>이렇게 기숙사, 하숙집, 원룸은 각각 장단점이 있으니까 여러분에게 잘 맞는 집을 찾으시기 바랍니다.</p>'''
page(f'''{sect("읽고말하기", "학생 광장")}
{prompt("지금 조위 씨는 어떤 집에 살고 있습니까?")}
{img("R-1", 330)}
<div class="box reading">{rd}</div>
''', '읽고말하기', cls='spread')

mc = [("기숙사", ["기숙사에 살려면 미리 신청해야 합니다.", "기숙사 방은 보통 혼자 사용합니다.", "가격이 싸고 시설이 좋습니다."]),
      ("하숙집", ["하숙비에 전기, 수도 요금이 포함됩니다.", "한국 문화에 빨리 익숙해질 수 있습니다.", "화장실을 혼자 쓸 수 있어서 좋습니다."]),
      ("원룸", ["원룸에는 방이 두 개 있습니다.", "하숙집보다 비쌉니다.", "공동생활을 하지 않아도 됩니다."])]
mch = '<div class="box"><div class="mcq">' + ''.join(f'<span class="h">{h}</span><div>' + ''.join(f'{i}. {t}{sq()}<br>' for i, t in enumerate(ts, 1)) + '</div>' for h, ts in mc) + '</div></div>'
sg = [("기숙사", ["시설", "기숙사비", "신청하다", "추첨", "떨어지다"]), ("하숙집", ["가족적인 분위기", "한국 문화", "샤워실과 화장실", "불편하다", ""]), ("원룸", ["작은 방", "관리비", "비싸다", "공동생활", "좋다"])]
sgh = '<div class="box"><div class="sumg">' + ''.join(f'<span class="h">{h}</span>' + ''.join(f'<span>{w}</span>' if w else '<i></i>' for w in ws) for h, ws in sg) + '</div></div>'
page(f'''{sect("읽고말하기")}
{task("가", "다음 중에서 맞는 것을 모두 고르십시오.", mch)}
{task("나", "묻고 대답하십시오.", ql(["기숙사에 살면 어떤 점이 좋아요?", "조위 씨는 왜 기숙사에 살지 못했어요?", "하숙집에서 살면 좋은 점이 뭐예요?", "조위 씨는 하숙집에서 무엇이 불편했어요?", "원룸은 어떤 곳이에요?", "원룸의 장단점을 말해 보세요."]))}
{task("다", "소리 내어 읽어 보십시오.", '<div class="box" style="font-size:16px">1. 처음 한국에 오기 전에 어디에서 살아야 할지 걱정이 많았습니다.<br>2. 이런 점이 좋긴 했지만 불편한 점도 있었습니다.</div>')}
{task("라", "다음 단어를 이용해서 내용을 요약해 보십시오.", sgh)}
''', '읽고말하기', cls='spread')

page(f'''{sect("읽고말하기 · 읽기 후")}
{task("가", "해 봅시다.", '<div class="prompt">여러분 친구가 한국에 유학을 오려고 해요. 친구에게 기숙사, 하숙집, 원룸에 대해서 설명해 주세요.</div><div class="row" style="gap:10px;flex-wrap:wrap"><span class="bubble">기숙사는 싼 편이에요.</span><span class="bubble">하숙집은 좋긴 하지만 ……</span></div>')}
{task("나", "써 봅시다.", '<div class="prompt">‘해 봅시다’에서 이야기한 내용을 써 보세요.</div>')}
<div class="box" style="flex:1;display:flex;flex-direction:column"><div class="lines" style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly">{"<div></div>" * 13}</div></div>
''', '읽고말하기')

# --- 단어
M = {"v": "■", "a": "▲", "n": "●", "d": "◆", "e": "□"}


def col(title, items):
    return f'<div class="col"><h4>{title}</h4><ul>' + ''.join(f'<li><span class="mk">{M[k]}</span>{w}</li>' for k, w in items) + '</ul></div>'


c0 = col("집", [("n", "아파트"), ("n", "기숙사"), ("n", "원룸"), ("n", "주택"), ("n", "하숙집"), ("n", "거실"), ("n", "부엌"), ("n", "샤워실"), ("n", "가구"), ("n", "싱크대"), ("n", "옷장"), ("n", "침대"), ("e", "가스가 들어오다"), ("e", "난방이 되다"), ("e", "물이 나오다"), ("e", "물이 내려가다"), ("e", "불이 들어오다"), ("e", "비가 새다"), ("e", "창문이 닫히다")])
c1 = col("말하기", [("n", "보증금"), ("n", "부동산"), ("n", "부동산 중개인"), ("n", "쇼핑센터"), ("n", "월세"), ("n", "전세"), ("n", "주택가"), ("n", "집주인"), ("a", "뜨겁다"), ("e", "주변 환경"), ("e", "공기가 맑다"), ("e", "전망이 좋다"), ("e", "어떻게 해야 할지 잘 모르겠어요.")])
c2 = col("듣고 말하기", [("n", "장단점"), ("n", "힘든 점"), ("v", "구하다"), ("v", "제안하다"), ("a", "불친절하다"), ("a", "지저분하다"), ("d", "먼저"), ("e", "반씩 내다"), ("e", "그래그래."), ("e", "깜짝이야."), ("e", "뭘 그렇게 열심히 보고 있어?"), ("e", "우리 이렇게 하면 어떨까?")])
c3 = col("읽고 말하기", [("n", "가족적"), ("n", "공동생활"), ("n", "매점"), ("n", "관리비"), ("n", "기숙사비"), ("n", "식사비"), ("n", "하숙비"), ("n", "가스 요금"), ("n", "수도 요금"), ("n", "전기 요금"), ("n", "정도"), ("n", "추첨"), ("v", "운영하다"), ("v", "(-이/가) 포함되다"), ("d", "각각"), ("d", "따로"), ("d", "미리"), ("e", "2인 1실"), ("e", "추첨에서 떨어지다"), ("e", "도움이 되면 좋겠습니다.")])
page(f'''{sect("단어 · 표현")}
<div class="legend"><span><span class="mk">■</span>동사</span><span><span class="mk">▲</span>형용사</span><span><span class="mk">●</span>명사</span><span><span class="mk">◆</span>부사</span><span><span class="mk">□</span>기타 / 표현</span></div>
<div class="vocab">{c0}{c1}{c2}{c3}</div>''', '단어 · 표현')

open(ROOT + '/practice.html', 'w', encoding='utf-8').write(doc(pages, '3과 — практика'))
print('grammar', len(gp), 'pages; practice', len(pages), 'pages')
