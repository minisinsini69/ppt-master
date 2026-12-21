import os
ROOT = '/home/user/ppt-master/projects/ryeogo_lesson'
IMG = ROOT + '/images'
CSS = open(ROOT + '/tools/design.css', encoding='utf-8').read()
TITLE = '6과 · -(으)려고 하다'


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


# ================= FILE 1: grammar =================
g = f'''<section class="page g">
  <i class="orb" style="width:130px;height:130px;top:150px;right:-40px"></i><i class="gem g" style="width:22px;height:22px;top:170px;right:70px"></i><i class="gem b" style="width:12px;height:12px;top:215px;right:125px"></i><i class="gem b" style="width:9px;height:9px;top:640px;left:14px"></i><i class="gem g" style="width:12px;height:12px;top:1000px;right:24px"></i><i class="orb" style="width:90px;height:90px;bottom:-30px;left:-30px"></i>
  <div class="topbar"><b>{TITLE}</b><span>НАМЕРЕНИЕ · ПЛАН</span></div>
  <div class="sec">
    <h1>-(으)려고 해요<small>«собираюсь / планирую / хочу что-то сделать»</small></h1>
    <div class="glass intro"><ul>
      <li><b>-(으)려고 해요</b> выражает намерение говорящего или его план на будущее.</li>
      <li>Присоединяется к основе глагола. Основа на согласную → <b>-으려고 해요</b>, основа на гласную → <b>-려고 해요</b>.</li>
    </ul></div>
    <div class="conv"><span>찾다 <span class="arrow">:</span> 찾 + <span class="p">으려고 해요</span><span class="arrow">→</span><b>찾으려고 해요</b></span><span>가다 <span class="arrow">:</span> 가 + <span class="p">려고 해요</span><span class="arrow">→</span><b>가려고 해요</b></span></div>
    <div class="ex"><div class="card">내일 극장에 <b>가려고 해요</b>.<span class="tr">Завтра собираюсь пойти в театр.</span></div><div class="card">은행에서 돈을 <b>찾으려고 해요</b>.<span class="tr">Собираюсь снять деньги в банке.</span></div></div>
  </div>
  <div class="sec">
    <h2>Особые случаи</h2>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;align-items:start">
    <div class="block">
      <h3><span class="n">①</span>Неправильные глаголы на ㄷ</h3>
      <p style="font-size:16px;line-height:1.6;min-height:77px">Если основа заканчивается на <b>ㄷ</b>, то <b>ㄷ</b> меняется на <b>ㄹ</b>, а потом добавляется <b>-으려고 해요</b>.</p>
      <div class="conv"><span>듣다 <span class="arrow">:</span> 듣 → 들 + <span class="p">으려고</span><span class="arrow">→</span><b>들으려고</b></span></div>
      <div class="ex" style="grid-template-columns:1fr"><div class="card">음악을 <b>들으려고 해요</b>.<span class="tr">Собираюсь послушать музыку.</span></div></div>
    </div>
    <div class="block">
      <h3><span class="n">②</span>Глаголы на ㄹ</h3>
      <p style="font-size:16px;line-height:1.6;min-height:77px">Если основа заканчивается на <b>ㄹ</b>, <b>-려고 해요</b> добавляется сразу к основе.</p>
      <div class="conv"><span>살다 <span class="arrow">:</span> 살 + <span class="p">려고 해요</span><span class="arrow">→</span><b>살려고 해요</b></span></div>
      <div class="ex" style="grid-template-columns:1fr"><div class="card">서울에서 <b>살려고 해요</b>.<span class="tr">Собираюсь жить в Сеуле.</span></div></div>
    </div>
    </div>
  </div>
  <div class="sec">
    <h2>Summary</h2>
    <div class="tbl"><table>
      <tr><th>Основа</th><th>Глагол</th><th>-(으)려고 해요</th><th class="sep">Глагол</th><th>-(으)려고 해요</th></tr>
      <tr><td class="rowh">на гласную</td><td>가다</td><td><b>가려고 해요</b></td><td class="sep">배우다</td><td><b>배우려고 해요</b></td></tr>
      <tr><td class="rowh">на согласную</td><td>찾다</td><td><b>찾으려고 해요</b></td><td class="sep">먹다</td><td><b>먹으려고 해요</b></td></tr>
      <tr><td class="rowh">на ㄷ</td><td>듣다</td><td><b>들으려고 해요</b></td><td class="sep">걷다</td><td><b>걸으려고 해요</b></td></tr>
      <tr><td class="rowh">на ㄹ</td><td>살다</td><td><b>살려고 해요</b></td><td class="sep">만들다</td><td><b>만들려고 해요</b></td></tr>
    </table></div>
  </div>
  <div class="pnum">1</div>
</section>'''
open(ROOT + '/grammar.html', 'w', encoding='utf-8').write(doc([g], '6과 — грамматика -(으)려고 하다'))

# ================= FILE 2: practice =================
OFFSET = 1
pages = []


def page(body, label, tracks=(), cls=""):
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


def sect(chip, title='', ru=''):
    r = f'<span class="ru">{ru}</span>' if ru else ''
    return f'<div class="sect"><span class="chip">{chip}</span>' + (f'<h2>{title}</h2>' if title else '') + r + '</div>'


def dlg(lines):
    return '<div class="dlg">' + ''.join(f'<span class="n">{a}</span><span>{b}</span>' for a, b in lines) + '</div>'


def task(letter, title, inner):
    return f'<div class="task"><h3><span class="l">{letter}</span>{title}</h3>{inner}</div>'


def chips(items):
    return '<div class="cards">' + ''.join(f'<span>{x}</span>' for x in items) + '</div>'


def prompt(k, text):
    return f'<div class="prompt"><span class="k">{k}</span>{text}</div>'


def ox(items):
    return '<div class="ox">' + ''.join(f'<div><span>{i}. {t}</span><i>(&nbsp;&nbsp;&nbsp;&nbsp;)</i></div>' for i, t in enumerate(items, 1)) + '</div>'


def ql(items):
    return '<ol class="q">' + ''.join(f'<li>{x}</li>' for x in items) + '</ol>'


def lines(n, h=32):
    return '<div class="lines">' + f'<div style="height:{h}px"></div>' * n + '</div>'


# --- 1. 문법3 + 대화2
page(f'''{sect("말하기 · 문법3", "-(으)려고 해요")}
{prompt("FOCUS", "Посмотрите, как говорят о планах.")}
{dlg([("A", "올해 어떤 계획이 있어요?"), ("B", "매일 운동을 <b>하려고 해요</b>.")])}
{prompt("PRACTICE", "Задавайте вопросы и отвечайте.")}
<div class="row" style="gap:10px;align-items:center"><span class="bubble">A: 이번 방학 때 뭐 할 거예요?</span><span class="bubble">B: 여행을 가려고 해요.</span></div>
{chips(["① 여행을 가다", "② 책을 많이 읽다", "③ 열심히 공부하다", "④ 아르바이트를 하다"])}
{prompt("ACTIVITY", "Поговорите с одноклассниками.")}
{chips(["내일 뭐 해요?", "주말에 뭐 할 거예요?", "내년에도 한국어 공부를 하려고 해요?"])}
<div style="height:12px"></div>
{sect("말하기 · 대화2", "운동을 하려고 해요")}
{prompt("LET'S TALK", "Расскажите знакомому, что вы решили начать заниматься спортом.")}
{dlg([("앤디", "내일부터 아침 운동을 하려고 해요."), ("미나", "왜요?"), ("앤디", "요즘 건강이 안 좋아서요."), ("미나", "그래요? 그럼 내일부터 운동을 꼭 하세요.")])}
<div class="box"><span class="lbl">ПОВТОРИТЕ ДИАЛОГ, ЗАМЕНЯЯ РЕПЛИКИ 앤디 СЛОВАМИ НИЖЕ</span>
<div class="row" style="margin-top:6px"><div style="flex:1">{chips(["아침 운동을 하다", "다이어트를 하다", "중국어를 배우다", "공부를 열심히 하다", "아르바이트를 하다"])}</div><div style="flex:1">{chips(["요즘 건강이 안 좋다", "살이 많이 찌다", "중국에 가고 싶다", "다음 주에 시험이 있다", "돈이 필요하다"])}</div></div></div>
{prompt("LET'S TRY", "Расскажите одноклассникам о своих планах и о том, почему вы так решили.")}
''', '말하기', tracks=[(48, 560)])

# --- 2. 대화3 + 과제 intro
page(f'''{sect("말하기 · 대화3", "시간이 없어서 못 만들었어요")}
{prompt("LET'S TALK", "Объясните коллеге, почему вы ещё не сделали документы.")}
{dlg([("동료", "수잔 씨, 서류를 만들었어요?"), ("수잔", "아니요, 아직 못 만들었어요."), ("동료", "왜요?"), ("수잔", "시간이 없어서 못 만들었어요."), ("동료", "그럼 언제 만들 거예요?"), ("수잔", "오늘 세 시까지 만들려고 해요.")])}
<div class="box"><span class="lbl">ПОВТОРИТЕ ДИАЛОГ, ЗАМЕНЯЯ РЕПЛИКИ 수잔 И КОЛЛЕГИ СЛОВАМИ НИЖЕ</span>
<div class="row" style="margin-top:6px"><div style="flex:1">{chips(["서류를 만들다", "이메일을 보내다", "일을 끝내다", "번역을 끝내다"])}</div><div style="flex:1">{chips(["시간이 없다", "바쁘다", "다른 일이 있다", "너무 많다"])}</div></div></div>
{prompt("LET'S TRY", "Разыграйте похожий диалог.")}
<div style="height:14px"></div>
{sect("과제", "연극을 해 보세요", "Разыграйте сценку")}
<div class="box"><span class="lbl">ПОДГОТОВКА</span>Посмотрите на картинки.</div>
<div class="box"><span class="lbl">ЗАДАНИЕ</span>
<b>1.</b> ① В группе придумайте историю 앤디.<br>&nbsp;&nbsp;&nbsp;&nbsp;② Подготовьте выступление.<br>&nbsp;&nbsp;&nbsp;&nbsp;③ Расскажите историю 앤디 одноклассникам.<br>
<b>2.</b> ① Выберите самую интересную историю и подготовьте по ней сценку.<br>&nbsp;&nbsp;&nbsp;&nbsp;② Разыграйте сценку.</div>
<div class="prompt">Что делает 앤디 на каждой картинке? Запишите под картинками.</div>
<div class="bubble" style="align-self:flex-start">Пример: «앤디 씨가 방학 때 제주도에 여행을 갔어요.»</div>
''', '말하기 · 과제', tracks=[(49, 96)])


def frame(n, h=236):
    if n == 9:
        card = f'<div class="q9" style="height:{h}px"><span>?</span><span class="no" style="position:absolute;top:12px;left:12px;width:30px;height:30px;border-radius:50%;background:#0f1f22;color:#fff;font-size:15px;line-height:30px;text-align:center;-webkit-background-clip:border-box">9</span></div>'
    else:
        card = img(f'T-{n:02d}', h, no=n)
    return f'<div class="frame">{card}<div class="note"></div></div>'


page(f'''{sect("과제", "앤디 씨의 이야기")}
<div class="frames">{"".join(frame(i) for i in range(1, 7))}</div>''', '과제')
page(f'''{sect("과제", "앤디 씨의 이야기")}
<div class="frames">{"".join(frame(i) for i in (7, 8, 9, 10))}</div>
<div class="box" style="flex:1;display:flex;flex-direction:column"><span class="lbl">ПОСЛЕ ЗАДАНИЯ · ЗАПИШИТЕ НОВЫЕ ВЫРАЖЕНИЯ</span>
<div class="lines" style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly">{"<div></div>" * 7}</div></div>''', '과제')

# --- 읽고말하기
reading = '''한스 씨는 오늘 일찍 집에 돌아왔습니다. 오늘 저녁 일곱 시에 텔레비전에서 축구 경기를 합니다. 한국하고 독일 경기입니다. 한스 씨는 축구를 좋아해서 꼭 보고 싶었습니다. 그런데 한스 씨 텔레비전이 고장이 났습니다. 한스 씨는 A/S센터에 전화했습니다.<br>
&nbsp;&nbsp;“아저씨, 텔레비전이 고장났어요. 오늘 저녁 여섯 시까지 텔레비전을 고치러 올 수 있어요?”<br>
&nbsp;&nbsp;“네, 여섯 시까지 가겠습니다.”<br>
&nbsp;&nbsp;한스 씨는 기분이 정말 좋았습니다. 그런데 다섯 시 반에 A/S센터 아저씨한테서 전화가 왔습니다.<br>
&nbsp;&nbsp;“여보세요. A/S센터입니다. 한스 씨, 정말 죄송합니다. 다른 일이 많아서 여섯 시까지 갈 수 없어요.”<br>
&nbsp;&nbsp;“네? 어떻게 해요? 제가 오늘 저녁에 축구 경기를 꼭 보고 싶어요. 독일하고 한국 축구 경기예요.”<br>
&nbsp;&nbsp;“저도 오늘 저녁에 그 축구 경기를 보려고 해요.”<br>
<div style="text-align:center;letter-spacing:.3em">……</div>
&nbsp;&nbsp;한스 씨는 축구 경기를 볼 수 있었습니다. 한스 씨는 독일 팀이 이겨서 기분이 아주 좋았습니다.'''
page(f'''{sect("읽고말하기", "Reading")}
<div class="prompt">텔레비전이 고장이 났습니다. 그래서 한스 씨는 어떻게 했습니까?</div>
{img("R-01", 440)}
<div class="box" style="font-size:16px;line-height:1.85;padding:14px 20px;text-indent:0">&nbsp;&nbsp;{reading}</div>
''', '읽고말하기', tracks=[(50, 700)])

fill = ('한스 씨는 축구 ㄱ <span class="blank"></span>를 보고 싶어서 일찍 집에 돌아왔습니다. 그런데 텔레비전이 '
        'ㄱ <span class="blank"></span>서 A/S센터에 전화했습니다. A/S센터 아저씨가 말했습니다. “여섯 시까지 가겠습니다.”<br>'
        '그런데 다섯 시 반에 A/S센터 아저씨한테서 전화가 ㅇ <span class="blank"></span>. '
        '“정말 죄송합니다. 다른 일이 많아서 여섯 시까지 갈 수 없어요.”<br>'
        '하지만 한스 씨는 축구 경기를 볼 수 있었습니다. 한스 씨는 독일 팀이 ㅇ <span class="blank"></span>서 기분이 아주 좋았습니다.')
page(f'''{sect("읽고말하기")}
{task("가", "Отметьте: верно — O, неверно — X.", ox(["한스 씨는 오늘 저녁에 축구 경기를 했습니다.", "한스 씨는 한국하고 독일 경기를 보고 싶었습니다.", "한스 씨는 텔레비전을 고치러 A/S센터에 갔습니다.", "A/S센터 아저씨는 텔레비전을 빨리 고쳤습니다.", "한스 씨는 텔레비전이 고장이 나서 축구 경기를 볼 수 없었습니다."]))}
{task("나", "Задавайте вопросы и отвечайте.", ql(["한스 씨는 오늘 왜 일찍 집에 갔습니까?", "한스 씨는 오늘 텔레비전에서 어떤 프로그램을 보고 싶었습니까?", "한스 씨는 왜 A/S센터에 전화했습니까?", "왜 A/S센터 아저씨는 한스 씨한테 전화했습니까?", "A/S센터 아저씨는 오늘 저녁에 무엇을 하려고 합니까?"]))}
{task("다", "Внимательно послушайте и повторите.", '<div class="box">' + ql(["오늘 저녁 일곱 시에 텔레비전에서 축구 경기를 합니다.", "그런데 다섯 시 반에 A/S센터 아저씨한테서 전화가 왔습니다."]) + '</div>')}
{task("라", "Вставьте подходящие слова.", f'<div class="box" style="line-height:2.1;font-size:16px">{fill}</div>')}
''', '읽고말하기', tracks=[(51, 680)], cls='spread')

page(f'''{sect("읽고말하기", "After Reading")}
{task("가", "Как 한스 смог посмотреть матч? Придумайте его историю.", '<div class="prompt">한스 씨가 축구 경기를 봤어요? 어디에서 봤어요?</div><div class="box">' + lines(9, 36) + '</div>')}
{task("나", "Напишите диалог 한스 и мастера (아저씨).", '<div class="box" style="font-size:16.5px;line-height:2"><span style="color:#1e8c86;font-weight:900">아저씨 :</span> 여보세요. A/S센터입니다. 한스 씨, 정말 죄송합니다.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;다른 일이 많아서 여섯 시까지 갈 수 없어요.' + ''.join(f'<div style="display:flex;gap:10px;align-items:flex-end;height:46px"><span style="color:#1e8c86;font-weight:900;width:62px">{w} :</span><div style="flex:1;border-bottom:1.5px dashed rgba(30,140,134,.5);height:34px"></div></div>' for w in ["한스", "아저씨", "한스", "아저씨", "한스"]) + '</div>')}
''', '읽고말하기')

# --- 듣고말하기
page(f'''{sect("듣고말하기", "Listening")}
<div class="prompt">앤디 씨가 왜 늦었어요?</div>
{img("L-01", 540)}
{task("가", "Отметьте: верно — O, неверно — X.", ox(["앤디 씨가 일이 많아서 약속에 늦었어요.", "앤디 씨는 버스 정류장이 가까워서 보통 버스를 타요.", "앤디 씨는 핸드폰이 없어서 전화를 못 했어요.", "앤디 씨는 미나 씨 생일 파티에 갔어요.", "앤디 씨는 미나 씨한테 생일 카드를 줬어요."]))}
''', '듣고말하기', tracks=[('52<br>53', 96)])

page(f'''{sect("듣고말하기")}
{task("나", "Задавайте вопросы и отвечайте.", ql(["앤디 씨는 약속 장소에 일찍 도착했어요?", "앤디 씨는 왜 자주 버스를 타요?", "앤디 씨는 왜 전화를 못 했어요?", "앤디 씨는 왜 미나 씨 생일 파티에 못 갔어요?", "앤디 씨는 오늘 왜 선물을 안 가지고 왔어요?"]))}
{task("다", "Внимательно послушайте и заполните пропуски.", '<div class="box">' + dlg([("미나 :", ' 앤디 씨, <span class="blank"></span> 오후에는 차가 많아요.<br>왜 지하철을 안 탔어요?'), ("앤디 :", '<span class="blank" style="min-width:150px"></span>이 집에서 가까워서<br>저는 보통 버스를 타요.')]) + '</div>')}
{task("라", "Внимательно послушайте и повторите.", '<div class="box">' + ql(["그럼 왜 전화를 안 했어요?", "괜찮아요, 앤디 씨."]) + '</div>')}
{task("마", "Прочитайте краткое содержание, найдите и исправьте 3 ошибки.", '<div class="box" style="font-size:16.5px;line-height:1.95">&nbsp;&nbsp;오늘 앤디 씨는 미나 씨하고 약속이 있었어요. 그런데 배가 아파서 늦게 도착했어요. 앤디 씨는 공중전화가 없어서 미나 씨한테 전화할 수 없었어요. 그리고 생일 선물을 못 사서 선물도 줄 수 없었어요. 앤디 씨는 다음에 미나 씨한테 생일 선물을 주려고 해요.</div>' + ''.join(f'<div style="display:flex;gap:10px;align-items:flex-end;font-size:16px;font-weight:800;color:#1e8c86">{i}.<div style="flex:1;border-bottom:1.5px dashed rgba(30,140,134,.5);height:40px"></div><span>→</span><div style="flex:1;border-bottom:1.5px dashed rgba(30,140,134,.5);height:40px"></div></div>' for i in (1, 2, 3)))}
''', '듣고말하기', tracks=[(54, 380), (55, 640)], cls='spread')

# --- 단어
M = {"v": "■", "a": "▲", "n": "●", "d": "◆", "e": "□"}


def col(title, ru, items):
    return f'<div class="col"><h4>{title}<small>{ru}</small></h4><ul>' + ''.join(f'<li><span class="mk">{M[k]}</span>{w}</li>' for k, w in items) + '</ul></div>'


c1 = col("이유", "причины", [("d", "감기에 걸려서"), ("d", "건강이 안 좋아서"), ("d", "너무 피곤해서"), ("d", "다른 약속이 있어서"), ("d", "머리가 아파서"), ("d", "바빠서"), ("d", "배가 아파서"), ("d", "숙제가 많아서"), ("d", "시간이 없어서"), ("d", "시험이 있어서"), ("d", "일이 생겨서")])
c2 = col("대화", "диалоги", [("n", "돈"), ("n", "번역"), ("n", "서류"), ("n", "표"), ("v", "끝내다"), ("v", "쉬다"), ("a", "필요하다"), ("d", "꼭"), ("d", "다이어트를 하다"), ("d", "살이 찌다")])
c3 = col("읽고말하기", "чтение", [("n", "경기"), ("n", "아저씨"), ("n", "축구"), ("n", "팀"), ("n", "A/S센터"), ("v", "고치다"), ("v", "돌아오다"), ("v", "이기다"), ("d", "일찍"), ("d", "고장이 나다"), ("d", "기분이 좋다"), ("e", "죄송합니다."), ("e", "여섯 시까지 가겠습니다.")])
c4 = col("듣고말하기", "аудирование", [("n", "공중전화"), ("n", "길"), ("n", "동전"), ("n", "생일 카드"), ("a", "늦다"), ("d", "가지고 오다"), ("d", "길이 막히다"), ("d", "보통"), ("d", "차가 많다"), ("e", "그래서, 뭐요?"), ("e", "그런데요?")])
page(f'''{sect("단어 · 표현")}
<div class="legend"><span><span class="mk">■</span>동사</span><span><span class="mk">▲</span>형용사</span><span><span class="mk">●</span>명사</span><span><span class="mk">◆</span>표현 · 부사</span><span><span class="mk">□</span>기타</span></div>
<div class="vocab">{c1}{c2}{c3}{c4}</div>''', '단어 · 표현')

open(ROOT + '/practice.html', 'w', encoding='utf-8').write(doc(pages, '6과 — практика'))
print('grammar 1 page; practice', len(pages), 'pages')
