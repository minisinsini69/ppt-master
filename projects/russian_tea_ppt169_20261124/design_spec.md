<!-- ppt-master-schema: design-spec/v1 -->
# Russian Tea Culture - Design Spec

## I. Project Information

| Item | Value |
| --- | --- |
| Project Name | russian_tea_ppt169_20261124 (러시아의 차 문화 / Чайная культура России) |
| Canvas Format | PPT 16:9 (1280×720) |
| Page Count | 10 |
| Primary Language | ko |
| Target Audience | Professor and classmates in a Korean university class; Korean-speaking, little prior knowledge of Russia |
| Communication Intent | Introduce Russian tea culture — history, what tea is drunk, the samovar, tea as communication — with slides supporting a live spoken talk rather than replacing it |
| Desired Audience Outcome | Listeners remember: tea came via China and Mongolia (1638); Russians drink black tea with jam, lemon, honey; the samovar keeps water hot, so tea time is long; «Давай попьём чаю» means "let's meet and talk" |
| Core Message / Ask / Action | In Russia a cup of tea is a reason to meet and become closer |
| Delivery Context | Revision 3: presented from Canva through a shared link (user-confirmed; fonts Gowun Batang and VeryBerry available there); Presenter-led live talk in a university classroom, shown from PowerPoint on a Windows PC; a video about the samovar is shown at slide 5 (inserted later by the presenter or dropped) |
| Artifact Afterlife | Presenter edits the PPTX herself afterwards; may submit it to the professor |
| Reading Mode | presentation |
| Content Strategy | Revision 2 (user): less text per slide; Korean titles numbered 01–05 as in 목차; separate final 감사합니다 slide. Slides carry short Korean phrases and keywords condensed from the presenter's script, with Russian words as accents (Самовар, Тула, «Давай попьём чаю»); facts only from the script; the full Korean script goes verbatim into speaker notes |
| Design Style | Revision 3 (user): full-bleed watercolor scene backgrounds with the illustration large on the right and a clean cream text zone on the left; cherry-red fields for 목차 and 마무리 built from a native gradient, native gold frame lines and a crisp 4K corner ornament (revision 5: the generated border was too soft); a crisp 4K shawl stripe tile overlays the soft baked edge stripes; user fonts and colors; large type (nothing under 28 px); presented from Canva via link |
| AI Image Acquisition Path | api |
| Generation Mode | continuous |
| Spec Refinement | disabled |
| Speaker Notes | enabled — final Stage-2 proactive policy (presenter's Korean script, verbatim) |
| Custom Animations | disabled — final Stage-2 proactive policy (page transition fade only) |
| Narration Audio | disabled — workflow default |
| Created Date | 2026-11-24 |

## II. Canvas Specification

| Property | Value |
| --- | --- |
| Format | PPT 16:9 |
| Dimensions | 1280 × 720 |
| viewBox | `0 0 1280 720` |
| Margins | 64 px sides (inside ornament bands), 56 px top and bottom |
| Content Area | x 64–1216, y 56–664 |

## III. Visual Theme

### Theme Style

- **Mode**: custom
- **Mode References**: narrative
- **Mode Behavior**: A gentle story arc from origin (how tea arrived) through everyday practice and the samovar ritual to the human meaning (hospitality, «Давай попьём чаю»), closing on the takeaway that tea brings people together; titles are short Korean beats, one idea per slide, explanation carried by the presenter and notes.
- **Visual style**: custom
- **Visual Style Behavior**: Russian folk-art festive classic — warm cream paper field framed by cherry-red ornament bands or corner flourishes in gold (Khokhloma berries, leaves, scroll vines drawn as native vector shapes); symmetric or calmly balanced compositions with generous whitespace; serif Korean titles in cherry red with small gold letter-spaced Russian kickers; flat vector still-life illustrations (brass samovar, porcelain cup and saucer, baranki, jam jar, lemon) in gouache-like flat fills with gold highlights; thin gold rules with a centred bead as dividers; no photographic realism, no glossy effects, at most a soft paper-tone shadow under objects.
- **Theme**: 러시아의 차 문화 as a festive folk tea table
- **Tone**: warm, welcoming, festive, scholarly-clear

### Color Scheme

| Role | HEX | Purpose |
| --- | --- | --- |
| Background | #FBF6EC | Cream paper field of every page |
| Secondary background | #F3E7D3 | Panels, table header band, illustration ground shadows |
| Primary | #8E1B24 | Titles, ornament bands, key numbers |
| Accent | #C79A3B | Gold ornament, rules, kickers, highlights |
| Secondary accent | #1F1A17 | Black-lacquer ornament details, strong contrast marks |
| Body text | #6E5E54 | Body copy (user choice, softer brown) |
| Secondary text | #6E5E54 | Captions, annotations, Russian glosses |
| Quote | #71151C | Russian quote (user choice) |
| Divider | #E2D3B8 | Hairlines, table rules, panel borders |

### AI Image Strategy

- **Image Rendering**: custom
- **Image Rendering Behavior**: Light vintage watercolor-gouache illustration on warm cream paper; soft painted edges fading into the background, deep red Pavlovo Posad roses with sage-green leaves and gold accents, polished brass and rose-painted porcelain, airy storybook warmth; no text in images.
- **Visual**: isolated vignettes and light paper backgrounds with red-beige shawl border stripes
- **Mood**: a cosy Russian tea table in a vintage illustrated gift book

## IV. Typography System

### Font Plan

| Role | Character (Reference) | Primary | English if non-English | Fallback tail |
| --- | --- | --- | --- | --- |
| Title | Korean serif, user-chosen in Canva | Gowun Batang | Gowun Batang | serif |
| Body | Korean serif, user-chosen in Canva | Gowun Batang | Gowun Batang | serif |
| Numeral | Lining-figure serif for section numbers and years | Times New Roman | Times New Roman | serif |
| Quote | Decorative Cyrillic script for the Russian quote, user-chosen | VeryBerry | VeryBerry | serif |
| Kicker | Classic serif for small Russian labels | Georgia | Georgia | serif |

- **Title stack**: Gowun Batang, serif
- **Body stack**: Gowun Batang, serif
- **Numeral stack**: Times New Roman, serif
- **Quote stack**: VeryBerry, serif
- **Kicker stack**: Georgia, serif
- **Role rationale**: user-edited deck (Canva) fixed these faces and colors; delivery target is Canva, where all faces are available.

### Font Size Hierarchy

| Purpose | Anchor Size (px) |
| --- | ---: |
| Body | 34 |
| Title | 56 |
| Subtitle | 40 |
| Annotation | 28 |
| Display | 104 |
| Numeral | 104 |
| Quote | 52 |
| Kicker | 24 |

## V. Layout Principles

### Deck-wide Direction

- **Hierarchy direction**: Small gold Russian kicker → large cherry-red Korean title → one illustration or one structured visual → few short keyword lines
- **Composition tendency**: Calm, balanced halves (text side + illustration side) or centred focal compositions; one focal visual per page; ornament frames the page, never crowds content
- **Cross-page continuity**: Recurring Khokhloma ornament motif (bands on cover/closing, corner flourishes on content pages), gold bead divider under titles, page number at bottom centre; the samovar recurs as the deck's identity object
- **Spacing posture**: Open; breathing and anchor pages dominate, one denser page (P04 table)
- **Spacing anchors**: page margin 64 px; block gap 32 px; column gutter 48 px; corner radius 16 px; body leading 1.45

## VI. Icon Usage Specification

- **Primary bundled library**: none

| Icon Path | Suitable Scenarios |
| --- | --- |

## VIII. Image Resource List

| Filename | Dimensions | Ratio | Purpose | Type | Image pattern | Crop Policy | Acquire Via | Status | Reference | text_policy | page_role |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| s00_cover.png | 2752x1536 | 16:9 | Cover scene background | Source | Unplaced canonical source | adaptive | ai | Generated | Samovar still life on a shawl, text zone left | none | hero_page |
| s00_cover_hq.jpg | 2752x1536 | 16:9 | Cover scene background | Background | Full-bleed image as canvas with native text in its empty zone | adaptive | ai | Generated | Derived from s00_cover.png; treatment=fit 2752x1536 high-quality JPEG for delivery | none | hero_page |
| s01_history.png | 2752x1536 | 16:9 | Section 01 scene background | Source | Unplaced canonical source | adaptive | ai | Generated | Tea caravan across the steppe, text zone left | none | hero_page |
| s01_history_hq.jpg | 2752x1536 | 16:9 | Section 01 scene background | Background | Full-bleed image as canvas with native text in its empty zone | adaptive | ai | Generated | Derived from s01_history.png; treatment=fit 2752x1536 high-quality JPEG for delivery | none | hero_page |
| s02_tea.png | 2752x1536 | 16:9 | Section 02 scene background | Source | Unplaced canonical source | adaptive | ai | Generated | Tea glass, jam, honey on lace, text zone left | none | hero_page |
| s02_tea_hq.jpg | 2752x1536 | 16:9 | Section 02 scene background | Background | Full-bleed image as canvas with native text in its empty zone | adaptive | ai | Generated | Derived from s02_tea.png; treatment=fit 2752x1536 high-quality JPEG for delivery | none | hero_page |
| s03_samovar.png | 2752x1536 | 16:9 | Section 03 scene background | Source | Unplaced canonical source | adaptive | ai | Generated | Tall Tula samovar right, text and video zone left | none | hero_page |
| s03_samovar_hq.jpg | 2752x1536 | 16:9 | Section 03 scene background | Background | Full-bleed image as canvas with native text in its empty zone | adaptive | ai | Generated | Derived from s03_samovar.png; treatment=fit 2752x1536 high-quality JPEG for delivery | none | hero_page |
| s04_hospitality.png | 2752x1536 | 16:9 | Section 04 scene background | Source | Unplaced canonical source | adaptive | ai | Generated | Family tea party, text zone left | none | hero_page |
| s04_hospitality_hq.jpg | 2752x1536 | 16:9 | Section 04 scene background | Background | Full-bleed image as canvas with native text in its empty zone | adaptive | ai | Generated | Derived from s04_hospitality.png; treatment=fit 2752x1536 high-quality JPEG for delivery | none | hero_page |
| stripe_tile.png | 2048x8256 | 1:4 | Crisp Pavlovo Posad border stripe repeated (mirrored) along the left edge of light slides | Decoration | Edge stripe overlay covering the soft baked stripe | adaptive | ai | Generated | Vertical shawl border strip, print-quality | none | local |
| corner_sheet.png | 4096x4096 | 1:1 | Chroma-key sheet for the frame corner | Illustration Sheet | Unplaced sheet | adaptive | ai | Generated | Corner rose cluster with gold scrollwork on #00FF00 | none | local |
| corner_rose.png | 3554x4077 | 0.87:1 | Frame corner ornament for 목차 and 마무리, mirrored into four corners | Illustration | Corner ornament over a native cherry gradient field with native gold frame lines | no-crop | slice | Generated | Sliced from corner_sheet.png | none | local |
| s_qna.png | 2752x1536 | 16:9 | Q&A scene background | Source | Unplaced canonical source | adaptive | ai | Generated | Rose teapot pouring tea into a cup, text zone left | none | hero_page |
| s_qna_hq.jpg | 2752x1536 | 16:9 | Q&A scene background | Background | Full-bleed image as canvas with native text in its empty zone | adaptive | ai | Generated | Derived from s_qna.png; treatment=fit 2752x1536 high-quality JPEG for delivery | none | hero_page |
| s05_cups.png | 2752x1536 | 16:9 | Section 05 scene background | Source | Unplaced canonical source | adaptive | ai | Generated | Row of tea vessels along the bottom, text zone top | none | hero_page |
| s05_cups_hq.jpg | 2752x1536 | 16:9 | Section 05 scene background | Background | Full-bleed image as canvas with native text in its empty zone | adaptive | ai | Generated | Derived from s05_cups.png; treatment=fit 2752x1536 high-quality JPEG for delivery | none | hero_page |
| p09_thanks.png | 2752x1536 | 16:9 | Thank-you background | Source | Unplaced canonical source | adaptive | ai | Generated | Cream paper, shawl corners, steaming cup | none | hero_page |
| p09_thanks_hq.jpg | 2752x1536 | 16:9 | Thank-you background | Background | Full-bleed image as canvas with native text in its empty zone | adaptive | ai | Generated | Derived from p09_thanks.png; treatment=fit 2752x1536 high-quality JPEG for delivery | none | hero_page |

## IX. Content Outline

### Part 1: Opening

#### Slide 01 - Cover

- **Audience move**: Unaware of the topic → curious about Russian tea culture
- **Relationships**: none
- **Cover impact**: Hook — the illustrated samovar tea table
- **Title**: 러시아의 차 문화
- **Core message**: Russian tea culture, presented by 추빌리나 알렉산드라
- **Content**: Title 러시아의 차 문화 · subtitle Чайная культура России · name 추빌리나 알렉산드라
- **Images**: s00_cover.png full-bleed

#### Slide 02 - Contents

- **Audience move**: No map of the talk → knows the five numbered sections
- **Relationships**: order — 01 → 02 → 03 → 04 → 05
- **Title**: 목차
- **Core message**: Five sections from history to tea between people
- **Content**: 01 러시아 차 문화의 역사 · 02 어떤 차를 마실까? · 03 사모바르와 전통 · 04 차를 통한 소통과 환대 · 05 구소련 국가들의 차 문화
- **Images**: native cherry gradient field; corner_rose.png in four mirrored corners

### Part 2: Sections

#### Slide 03 - 01 History

- **Audience move**: Assumes tea is native → sees it arrived via China and Mongolia and spread to everyone
- **Relationships**: order — 중국 · 몽골 → 1638 gift of Altyn Khan → 18–19th centuries for everyone
- **Title**: 01 러시아 차 문화의 역사
- **Core message**: Tea came through China and Mongolia and became everyone's drink
- **Content**: 중국 · 몽골 · 1638 알틴 칸의 선물 · 18–19세기 모두의 음료로
- **Images**: s01_history.png full-bleed

#### Slide 04 - 02 What tea

- **Audience move**: Does not know Russian habits → names black tea, its time and companions
- **Relationships**: contrast — morning coffee vs tea after meals; membership — lemon, honey, jam
- **Title**: 02 어떤 차를 마실까?
- **Core message**: Black tea after meals, with lemon, honey or jam
- **Content**: Three label–value rows on a soft card (revision 4, user: the boxed table did not fit) — 아침: 커피 / 식사 후: 홍차 / 함께: 레몬 · 꿀 · 잼 · Note — 감기 → 라즈베리 잼이나 레몬 넣기 (user wording)
- **Images**: s02_tea.png full-bleed

#### Slide 05 - 03 Samovar

- **Audience move**: Never saw a samovar → knows what it does and why tea time is long
- **Relationships**: link — keeps water hot → long tea time; order — 우랄 → 툴라; membership — strong brew + hot water
- **Title**: 03 사모바르와 전통
- **Core message**: The samovar keeps water hot, so tea time becomes long conversation
- **Content**: 물을 오래 뜨겁게 · 우랄 → 툴라 · 진한 차 + 뜨거운 물 · video frame 영상
- **Images**: s03_samovar.png full-bleed

#### Slide 06 - 04 Hospitality

- **Audience move**: Sees tea as a drink → sees it as an invitation to meet
- **Relationships**: link — 손님 → 차와 바란키 → 환영; «Давай попьём чаю» → 만나서 이야기하자
- **Title**: 04 차를 통한 소통과 환대
- **Core message**: Offering tea means welcome and conversation
- **Content**: 손님 → 차와 바란키 → 환영 · quote «Давай попьём чаю» = 차 한잔하자
- **Images**: s04_hospitality.png full-bleed

#### Slide 07 - 05 Former USSR

- **Audience move**: Thinks it is uniquely Russian → sees a shared culture with local differences
- **Relationships**: membership — many former USSR countries; overlap — gathering and talking over tea
- **Title**: 05 구소련 국가들의 차 문화
- **Core message**: Many former USSR countries share tea culture, traditions differ
- **Content**: 나라마다 다른 전통 · 공통점: 함께 모여 이야기
- **Images**: s05_cups.png full-bleed

### Part 3: Closing

#### Slide 08 - Conclusion

- **Audience move**: Has heard the parts → holds one takeaway
- **Relationships**: membership — 역사, 일상, 소통 lead to the takeaway
- **Closing impact**: Takeaway — 차 한잔 = 가까워지는 기회
- **Title**: 마무리
- **Core message**: In Russia, a cup of tea is a chance to become closer
- **Content**: 역사 · 일상 · 소통 · takeaway 차 한잔 = 만나서 가까워지는 기회
- **Images**: native cherry gradient field; corner_rose.png in four mirrored corners

#### Slide 09 - Q&A

- **Audience move**: Talk content ends → audience invited to ask questions
- **Relationships**: none
- **Title**: Q&A
- **Core message**: Questions are welcome
- **Content**: Q&A · 질문 있으신가요? · Вопросы?
- **Images**: s_qna.png full-bleed

#### Slide 10 - Thank you

- **Audience move**: Talk ends → warm close
- **Relationships**: none
- **Title**: 감사합니다
- **Core message**: Thank you for listening
- **Content**: 감사합니다 · Спасибо за внимание · 추빌리나 알렉산드라
- **Images**: p09_thanks.png full-bleed

## X. Speaker Notes Requirements

- **Generation**: enabled
- **Filename**: match each SVG filename under `notes/`
- **Content**: Source sources/russian_tea_presentation.md — the presenter's Korean script, one segment per slide; preserve verbatim (Korean text only; the Russian translation is not copied)
- **Total duration**: about 6–7 minutes
- **Notes style**: conversational, presenter's own words
- **Presentation purpose**: Introduce Russian tea culture to a Korean university class with slides supporting the live talk
