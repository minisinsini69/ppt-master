import html
import os
DESIGN = os.environ.get('DESIGN') == '1'
OUT = '/home/user/ppt-master/projects/banmal_lesson/' + ('practice_design.html' if DESIGN else 'practice_layout.html')
IMG_DIR = '/home/user/ppt-master/projects/banmal_lesson/images'

CSS = '''
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: #d9d9d9; font-family: "Noto Sans CJK KR", "Noto Sans", sans-serif; color: #222; }
.page { width: 794px; height: 1123px; background: #fff; margin: 24px auto; padding: 40px 64px 44px 52px;
  position: relative; overflow: hidden; display: flex; flex-direction: column; gap: 14px; }
.topbar { display: flex; justify-content: space-between; align-items: center; border-bottom: 2px solid #222;
  padding-bottom: 8px; font-size: 12px; color: #666; letter-spacing: .04em; }
.topbar b { color: #222; font-size: 13px; }
.pnum { position: absolute; bottom: 16px; right: 64px; font-size: 12px; color: #888; }
.sect { display: flex; align-items: center; gap: 12px; }
.sect .chip { background: #222; color: #fff; font-weight: 800; font-size: 15px; padding: 5px 14px; border-radius: 999px; white-space: nowrap; }
.sect h2 { font-size: 26px; font-weight: 900; }
.track { position: absolute; right: 0; width: 46px; background: #222; color: #fff; border-radius: 10px 0 0 10px;
  text-align: center; padding: 8px 0 8px 4px; font-weight: 900; font-size: 20px; line-height: 1; }
.track small { display: block; font-size: 9px; font-weight: 700; letter-spacing: .08em; color: #bbb; margin-bottom: 4px; }
.prompt { font-size: 15px; font-weight: 700; background: #f2f2f2; border-radius: 8px; padding: 9px 14px; }
.ph { border: 2px dashed #999; border-radius: 10px; background: repeating-linear-gradient(45deg,#f7f7f7 0 10px,#efefef 10px 20px);
  display: flex; flex-direction: column; align-items: center; justify-content: center; color: #666; font-size: 12px; text-align: center; gap: 3px; padding: 6px; }
.ph b { font-size: 15px; color: #333; }
.ph.opt { border-color: #c7c7c7; color: #999; background: #fafafa; }
.ph.opt b { color: #999; }
.dlg { display: grid; grid-template-columns: 56px 1fr; row-gap: 6px; font-size: 16px; line-height: 1.5; }
.dlg .n { font-weight: 800; color: #666; }
.box { background: #f2f2f2; border-radius: 10px; padding: 10px 16px; font-size: 15px; line-height: 1.7; }
.box .lbl { font-size: 11px; color: #888; letter-spacing: .05em; display: block; }
.row { display: flex; gap: 14px; align-items: flex-start; }
.task { display: flex; flex-direction: column; gap: 8px; }
.task h3 { font-size: 18px; font-weight: 800; display: flex; gap: 8px; align-items: center; }
.task h3 .l { display: inline-block; min-width: 26px; height: 26px; border-radius: 50%; background: #222; color: #fff;
  font-size: 14px; text-align: center; line-height: 26px; }
.task h3 .tag { font-size: 11px; font-weight: 700; background: #888; color: #fff; padding: 2px 8px; border-radius: 4px; }
ol.q { padding-left: 22px; font-size: 15px; line-height: 1.7; }
ul.b { padding-left: 18px; font-size: 15px; line-height: 1.7; }
.read { display: grid; grid-template-columns: 30px 1fr; gap: 10px; align-items: start; }
.read .num { font-weight: 900; font-size: 18px; background: #e4e4e4; text-align: center; border-radius: 6px; padding: 2px 0; }
.read .txt { font-size: 14.5px; line-height: 1.65; border: 1px solid #ddd; border-radius: 8px; padding: 8px 12px; }
.name { text-align: right; font-size: 14px; margin-top: 2px; }
.name span { display: inline-block; width: 130px; border-bottom: 1px solid #555; }
.fn { font-size: 11.5px; color: #777; margin-top: auto; }
.pairs { display: grid; grid-template-columns: 1fr 1fr; gap: 10px 14px; }
.pic { display: flex; flex-direction: column; gap: 5px; }
.pic .cap { font-size: 14.5px; text-align: center; }
.who { font-weight: 900; font-size: 15px; grid-column: 1 / -1; margin-top: 6px; border-bottom: 1px solid #ddd; padding-bottom: 2px; }
.match { display: grid; grid-template-columns: 1fr 70px 1fr; font-size: 15px; line-height: 1.85; }
.match .dot { text-align: center; color: #999; }
.blank { display: inline-block; min-width: 90px; border-bottom: 1px solid #555; }
.lines div { border-bottom: 1px dashed #bbb; height: 30px; }
.vocab { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 14px; }
.vocab .col { background: #f4f4f4; border-radius: 10px; padding: 10px 14px; }
.vocab h4 { font-size: 18px; font-weight: 900; margin-bottom: 6px; }
.vocab li { list-style: none; font-size: 15px; line-height: 1.75; }
.mk { display: inline-block; width: 18px; color: #555; }
.legend { display: flex; gap: 18px; font-size: 14px; flex-wrap: wrap; }
.bubble { background: #f2f2f2; border-radius: 14px; padding: 8px 14px; font-size: 15px; font-weight: 700; display: inline-block; }
.cards { display: flex; flex-wrap: wrap; gap: 8px; }
.cards span { border: 1px solid #bbb; border-radius: 6px; padding: 4px 12px; font-size: 15px; font-weight: 700; }
'''

def esc(s): return s
pages = []
def page(body, track=None, track_top=None, label='', tracks=()):
    tracks = list(tracks) + ([(track, track_top)] if track else [])
    t = ''.join(f'<div class="track" style="top:{tp}px"><small>AUDIO</small>{n}</div>' for n,tp in tracks)
    deco = ''
    if DESIGN:
        k = len(pages)
        spots = [('g',18,90+k*37%300,'right',20),('y',10,140+k*53%280,'right',52),('g',12,700+k*41%250,'left',16),('y',9,420+k*29%200,'left',20)]
        deco = ''.join(f'<i class="gem {c}" style="width:{w}px;height:{w}px;top:{t}px;{side}:{v}px"></i>' for c,w,t,side,v in spots)
        deco += f'<i class="orb" style="width:{90+k*7%40}px;height:{90+k*7%40}px;{"bottom:-30px;left:-30px" if k%2 else "bottom:-30px;right:-30px"}"></i>'
    pages.append(f'''<section class="page">{deco}
  <div class="topbar"><b>3과 · 반말</b><span>{label}</span></div>
  {t}
  {body}
  <div class="pnum">{len(pages)+1+int(os.environ.get("PAGE_OFFSET","0"))}</div>
</section>''')

def ph(code, text, h, opt=False, w='100%'):
    f = f'{IMG_DIR}/{code}.png'
    if DESIGN and os.path.exists(f):
        return f'<div class="imgcard" style="height:{h}px;width:{w}"><img src="file://{f}"></div>'
    c = 'ph opt' if opt else 'ph'
    return f'<div class="{c}" style="height:{h}px;width:{w}"><b>{code}</b>{text}</div>'

def dlg(lines):
    return '<div class="dlg">' + ''.join(f'<span class="n">{a}</span><span>{b}</span>' for a,b in lines) + '</div>'

def sect(chip, title=''):
    return f'<div class="sect"><span class="chip">{chip}</span>' + (f'<h2>{title}</h2>' if title else '') + '</div>'

def task(letter, title, inner, tag=''):
    t = f' <span class="tag">{tag}</span>' if tag else ''
    return f'<div class="task"><h3><span class="l">{letter}</span>{title}{t}</h3>{inner}</div>'

# ---------- 1. 말하기 대화2 + 대화3 ----------
def chips(lbl, items):
    return f'<div class="box" style="padding:8px 14px"><span class="lbl">{lbl}</span><div class="cards" style="margin-top:4px">' + ''.join(f'<span>{x}</span>' for x in items) + '</div></div>'
page(f"""
{sect("3과 말하기 · 대화2", "약속하기")}
<div class="prompt">친구하고 같이 밖에 나가고 싶어서 친구한테 전화합니다. 어떻게 말합니까?</div>
{dlg([("미나","여보세요."),("민수","미나야? 나 민수야. 오늘 바빠?"),("미나","아니, 왜?"),("민수","유리가 오늘 대학로에 가자고 했어. 같이 갈 수 있어?"),("미나","어. 어디에서 만날까?"),("민수","지하철역에서 만나자.")])}
<div class="row"><div style="flex:1">{chips("ЗАМЕНИТЕ", ["대학로에 가다","영화를 보다","사진 전시회에 가다","공연을 보다","저녁을 먹다"])}</div>
<div class="box" style="width:170px;padding:8px 14px"><span class="lbl">ПРОИЗНОШЕНИЕ</span>대학로 <b>[대항노]</b></div></div>
<div style="height:10px"></div>
{sect("3과 말하기 · 대화3", "권유하기")}
<div class="prompt">친구와 어떤 것을 했습니다. 그런데 다른 친구하고도<sup>1)</sup> 같이 가고 싶으면 어떻게 말합니까?</div>
{dlg([("민수","현우야, 지금 뭐 해?"),("현우","그냥 텔레비전 보고 있어."),("민수","유리가 대학로에 가자고 했어. 같이 가자."),("현우","대학로에 가서 뭐 할 거야?"),("민수","글쎄, 연극 보는 게 어때?"),("현우","지금 가면 자리가 없을 것 같아."),("민수","괜찮을 거야. 가자.")])}
{chips("ЗАМЕНИТЕ", ["연극을 보다","영화를 보다","같이 저녁을 먹다","거리를 구경하다","공원에서 놀다"])}
{chips("ЗАМЕНИТЕ", ["자리가 없다","표가 없다","복잡하다","길이 막히다","사람이 많다"])}
<div class="fn">1) -하고도</div>
""", tracks=[(17, 96), (18, 560)], label='말하기')

# ---------- 3-4. 읽고말하기 pictures ----------
people = [
 ("소리","시험 준비할 때 공부를 한 것은","시험에 안 나와."),
 ("지훈","우산을 가지고 나오면 비가 안 오고","우산을 안 가지고 나오면 비가 와."),
 ("현우","오랜만에 세차하면","조금 후에 비가 와."),
 ("유리","오랜만에 쇼핑을 하면","다음 날 그 가게가 세일을 해."),
 ("민수","빨리 계산할 수 있을 것 같아서 짧은 줄에 서면","그 줄이 제일 느려."),
 ("미나","버스를 기다리면 버스가 안 오고","버스가 안 와서 그냥 가면 그때 버스가 지나가."),
]
n = 1
for half in (people[:3], people[3:]):
    cells = ''
    for who, a, b in half:
        cells += f'<div class="who">{who}</div>'
        for cap in (a, b):
            cells += f'<div class="pic">{ph(f"IMG-{n:02d}", f"{who} · картинка {2 - (n % 2)}/2", 235)}<div class="cap">{cap}</div></div>'
            n += 1
    page(f'''{sect("3과 읽고말하기")}<div class="pairs">{cells}</div>''', label='읽고말하기')

# ---------- 5. 읽고말하기 texts ----------
texts = [
 "정말 이상해. 시험을 준비할 때 공부한 것은 시험에 하나도<sup>2)</sup> 안 나와. 그리고 공부하지 않은 것은 항상 시험에 나와. 그래서 시험을 볼 때마다 열심히 공부하지만 성적이 나빠. 정말 운이 없지?",
 "나도 비슷해. 내가 오랜만에 쇼핑을 하면 항상 다음 날 그 가게가 세일을 해. 지난주에도 백화점에서 10만원짜리 가방을 샀어. 그런데 그 다음날부터 백화점이 세일을 해서 지금은 그 가방을 7만원에 팔아. 정말 속상해.",
 "내 얘기도 들어 봐. 슈퍼마켓에서 빨리 계산할 수 있을 것 같아서 짧은 줄에 서면 그 줄이 제일 느려. 어제도 빨리 계산하려고 짧은 줄에 섰지만 내가 그 줄에 선 다음부터 오래 기다려야 했어.",
 "나도 이상한 일이 있어. 우산을 가지고 나오면 비가 안 오고, 우산을 안 가지고 나오면 비가 와. 어제 아침에도 비가 올 것 같아서 우산을 가지고 나왔어. 그런데 저녁 때까지 비가 안 와서 우산이 필요 없었어. 집에 돌아갈 때까지 우산을 가지고 다녀야 해서 불편했어.",
 "나는 버스를 탈 때 운이 없어. 내가 버스를 타려고 기다리면 그 버스가 오지 않아. 그런데 버스가 안 와서 걸어가기 시작하면<sup>3)</sup> 그때 그 버스가 지나가. 이상해.",
 "나도 그래. 오랜만에 세차하면 조금 후에 비가 와. 지난 주말에도 그랬어. 차가 더러워서 오랜만에 세차를 했어. 그때에는 비가 안 올 것 같았어. 그런데 오후 늦게 갑자기 비가 왔어. 그때 정말 속상했어.",
]
rd = ''.join(f'<div class="read"><div class="num">{i}</div><div><div class="txt">{t}</div><div class="name">이름 : <span></span></div></div></div>' for i,t in enumerate(texts,1))
page(f'''{sect("3과 읽고말하기")}
<div class="prompt">소라와 소라 친구들이 어떤 얘기를 했어요? 글을 읽고 알맞은 그림을 찾으세요.</div>
<div class="task" style="gap:10px">{rd}</div>
<div class="fn">2) 하나도 안 &nbsp;&nbsp; 3) -기 시작하다</div>''', track=19, track_top=96, label='읽고말하기')

# ---------- 6. 읽고말하기 tasks ----------
left = ["세차하면","버스를 기다리면","시험 준비할 때 공부한 것은","짧은 줄에 서면","오랜만에 쇼핑을 하면","우산을 가지고 나오면"]
right = ["그 줄이 제일 느려.","버스가 오지 않아.","조금 후에 비가 와.","다음날 그 가게가 세일을 해.","그날 비가 오지 않아.","시험에 안 나와."]
m = '<div class="match">' + ''.join(f'<span>{i}. {l} &nbsp;•</span><span class="dot"></span><span>• {r}</span>' for i,(l,r) in enumerate(zip(left,right),1)) + '</div>'
page(f'''{sect("3과 읽고말하기")}
{task("가","알맞은 것을 찾아서 줄을 그으십시오. 누구 이야기예요?", m)}
{task("나","묻고 대답하십시오.", '<ol class="q"><li>지훈이는<sup>4)</sup> 어떤 얘기를 했어?</li><li>현우는 지난주에 왜 속상했다고 했어?</li><li>소라는 시험을 볼 때 왜 운이 없다고 했어?</li><li>유리가 속상한 이유가 뭐야?</li><li>민수는 뭐가 이상하다고 했어?</li></ol>')}
{task("다","소리 내서 읽으십시오.", '<ul class="b"><li>내가 오랜만에 쇼핑을 하면 항상 다음날 그 가게가 세일을 해.</li><li>우산을 가지고 나오면 비가 안 오고, 우산을 안 가지고 나오면 비가 와.</li><li>버스가 안 와서 걸어가기 시작하면 그때 그 버스가 지나가.</li></ul>', tag="끊어 읽기")}
{task("라","다음을 이용해서 내용을 요약하십시오.", dlg([("지훈","우산 / 가지다 / 나오다 / 항상 / 비 / 오다"),("현우","오랜만 / 세차하다 / 항상 / 비 / 오다"),("소라","시험 / 준비하다 / 공부하다 / 시험 / 나오다"),("유리","오랜만 / 쇼핑하다 / 항상 / 다음날 / 그 / 가게 / 세일하다"),("민수","빨리 / 계산하다 / 짧은 줄 / 서다 / 그 줄 / 제일 / 느리다"),("미나","버스 / 타다 / 기다리다 / 버스 / 오다")]).replace('font-size: 16px','') )}
<div class="row" style="gap:20px;align-items:flex-start">
<div style="flex:1">{task("마","해 봅시다.", '<p style="font-size:15px">여러분도 비슷한 경험이 있으세요? 얘기해 보세요.</p><div class="bubble">친구를 식당에 데리고 갔어.<br>그런데 식당이 휴일이었어.</div>')}</div>
<div style="flex:1">{task("바","써 봅시다.", '<p style="font-size:15px">\'마\'에서 얘기한 것을 써 보세요.</p><div class="lines">' + '<div></div>'*4 + '</div>')}</div>
</div>
<div class="fn">4) -이는</div>''', label='읽고말하기')

# ---------- 듣고말하기 ----------
chk = '<div class="cards" style="justify-content:center;gap:22px">' + ''.join(f'<span style="border:none;font-weight:400;font-size:16px">☐ {x}</span>' for x in ["민수","소라","미나","유리","지훈"]) + '</div>'
names = ["유리","미나","민수","지훈"]
items = ["еда (салат)","торт","шарики / украшения","напитки (банки колы)"]
mrows = ''
for i,(nm,it) in enumerate(zip(names,items)):
    mrows += f'<div class="row" style="align-items:center;gap:10px">{ph(f"IMG-{13+i:02d}", nm, 140, w="150px")}<span style="font-size:16px;width:60px">{nm} •</span><span style="flex:1"></span><span style="font-size:16px">•</span>{ph(f"IMG-{17+i:02d}", it, 140, w="170px")}</div>'
page(f"""{sect("3과 듣고말하기", "소라한테는 비밀로 하자")}
<div class="prompt">기억에 남는 생일 파티가 있으세요? 기억에 남는 선물을 받아 봤어요?</div>
<div class="prompt">누구하고 누가 얘기하고 있을까요?</div>
{chk}
<div style="height:8px"></div>
{task("가","알맞은 것을 찾아서 줄을 그으십시오. 누가 무엇을 준비하기로 했습니까?", '<div style="display:flex;flex-direction:column;gap:14px;width:86%">' + mrows + '</div>')}
""", track=20, track_top=200, label='듣고말하기')

summary = '이번 주 토요일이 소라 (ㅅ <span class="blank"></span>)이야. 그래서 유리와 민수가 소라 생일 파티를 준비하기로 했어. 그런데 소라한테는 (ㅂ <span class="blank"></span>)로 할 거야. 유리 집이 크니까 거기에서 하기로 했어. 민수는 케이크를 (ㅈ <span class="blank"></span>)겠다고 했어. 지훈이한테는 음료수를 (ㅂ <span class="blank"></span>) 거야. 유리가 6시에 소라를 집에 (ㄷ <span class="blank"></span>) 거야. 그리고 소라한테 앨범을 선물하기로 했어. 같이 찍은 사진으로 앨범을 만들어 줄 거야.'
fill = dlg([("민수 :","파티는 몇 시에 시작할까?"),("유리 :","6시쯤이 어때?"),("민수 :","그래. 6시에 시작하자."),("유리 :","그리고 소라한테 ① <span class='blank'></span> 선물을 해 주자.<br>앨범을 만들어 주는 게 어때?"),("민수 :","앨범?"),("유리 :","우리들하고 같이 ② <span class='blank'></span> 사진으로 앨범을 만들자."),("민수 :","좋은 ③ <span class='blank'></span>.")])
page(f"""{sect("3과 듣고말하기")}
{task("나","묻고 대답하십시오.", '<ol class="q"><li>민수와 유리가 무슨 얘기를 하고 있어?</li><li>유리가 왜 자기 집에서 파티를 하자고 했어?</li><li>민수와 유리가 파티 준비를 어떻게 하기로 했어?</li><li>유리가 소라를 파티에 어떻게 데려오겠다고 했어?</li><li>두 사람이 소라한테 어떤 생일 선물을 하기로 했어?</li></ol>')}
{task("다","잘 듣고 빈칸을 채우십시오.", fill)}
{task("라","잘 듣고 따라하십시오.", '<ul class="b"><li>소라 하숙집에서 하면 좀 불편할 것 같아.</li><li>우리 집이 크니까 우리 집에서 하자.</li></ul>', tag="끊어 말하기")}
{task("마","다음 요약문을 완성하십시오.", f'<div class="box" style="line-height:2">{summary}</div>')}
""", tracks=[(21, 300), (22, 580)], label='듣고말하기')

card = '<div class="box" style="line-height:1.75"><span class="lbl">ОБРАЗЕЦ ОТКРЫТКИ · 축 생일</span>소라야,<br>생일 축하해!<br>우리가 오늘 네 생일 선물로 앨범을 만들었어. 만들 때 우리도 옛날 일이 생각나서 재미있었어. 오늘 파티는 우리한테도 기억에 남는 일이 될 거야.<br><div style="text-align:right">사랑하는 친구들이</div></div>'
page(f"""{sect("3과 듣고말하기")}
{task("바","해 봅시다.", '<p style="font-size:15px">계획을 세워 보세요. 반말로 말하세요.</p><div class="cards"><span>재미있는 선물 준비</span><span>재미있는 파티 프로그램</span><span>파티 준비</span><span>주말 약속</span></div>')}
{task("사","써 봅시다.", '<p style="font-size:15px">친구한테 생일 축하 카드를 써 보세요.</p>' + card)}
<div class="box" style="flex:1;display:flex;flex-direction:column"><span class="lbl">МОЯ ОТКРЫТКА</span><div style="font-size:16px;margin:8px 0 2px">________ 야 / 아,</div><div class="lines" style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly"><div></div><div></div><div></div><div></div><div></div><div></div><div></div><div></div><div></div></div><div style="text-align:right;font-size:16px;margin-top:8px">________ 이/가</div></div>
""", label='듣고말하기')

# ---------- 11. 단어 표현 ----------
M = {"v":"■","a":"▲","n":"●","d":"◆","e":"□"}
def col(title, items):
    return f'<div class="col"><h4>{title}</h4><ul>' + ''.join(f'<li><span class="mk">{M[k]}</span>{w}</li>' for k,w in items) + '</ul></div>'
c1 = col("대화", [("n","공연"),("n","사진 전시회"),("n","연극"),("n","표"),("e","거리를 구경하다"),("e","바람이 불다"),("e","밖이 덥다"),("e","밖이 춥다"),("e","자리가 없다"),("e","그냥 텔레비전 보고 있어."),("e","비가 오면 어때?"),("e","아니."),("e","어.")])
c2 = col("읽고 말하기", [("v","계산하다"),("v","세일하다"),("v","세차하다"),("v","지나가다"),("v","팔다"),("a","느리다"),("a","더럽다"),("a","비슷하다"),("a","속상하다"),("a","(-이/가) 필요없다"),("e","가지고 나오다"),("e","가지고 다니다"),("e","버스가 지나가다"),("e","성적이 나쁘다"),("e","시험에 나오다"),("e","시험을 보다"),("e","10만원짜리"),("e","오랜만에"),("e","운이 없다"),("e","줄에 서다")])
c3 = col("듣고 말하기", [("v","데려오다"),("n","비밀"),("n","앨범"),("n","음료수"),("n","케이크"),("e","기억에 남다"),("e","그게 좋을 것 같아."),("e","좋은 생각이야!")])
page(f'''{sect("단어 · 표현")}
<div class="legend"><span>■ 동사</span><span>▲ 형용사</span><span>● 명사</span><span>◆ 부사</span><span>□ 기타/표현</span></div>
<div class="vocab">{c1}{c2}{c3}</div>
''', label='단어 · 표현')

CSS = CSS + (open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'design.css')).read() if DESIGN else '')
open(OUT,'w',encoding='utf-8').write(f'<!DOCTYPE html>\n<html lang="ru"><head><meta charset="utf-8"><title>3과 — практика (макет)</title><style>{CSS}</style></head><body>\n' + '\n'.join(pages) + '\n</body></html>\n')
print(len(pages), 'pages')
