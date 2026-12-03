"""시카사 (1번 폴더, 11/29 토 13:49, 남편과, 콩애가 점심 뒤). 커피만. 템플릿 T5.
사진 자르지 않음, 장소 지도 없음."""
import base64, html, io, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "drafts"
COLORS = {"r": "#f12f22", "p": "#f02c8c", "g": "#00a350", "bl": "#0076c8", "o": "#ff9c23"}
ALIGN = "left"
LINE = 22
PHOTOS = ROOT / "photos" / "sikasa" / "blur"
RESEARCH_DIR = str(ROOT / "data" / "research" / "sikasa")
CROP, NOCROP, ROTATE = {}, set(), {}
NDS_QUERY = ""
CATEGORY = "먹보여행"
NO_PLACE = True
TEMPLATE_ID = "T5"
TARGET_CHARS = 2500
STORE = "시카사"
MENU_KW = "아메리카노"
THUMB_FILE = "drafts/thumbs/final/시카사_썸네일.jpg"
NOCROP = set()
MEMO = {"동행": "남편과, 콩애가 점심 먹고", "주문": "커피만 (아이스 아메리카노 6,800·디카페인 7,300)", "커피": "산미가 있음",
        "매장": "통나무 집·정원이 예쁨, 주차장이 넓어 편함, 손님이 많아 붐빔", "가격": "분위기 생각하면 괜찮음, 커피값이 비싼 편",
        "눈에 띈 것": "크리스마스 장식(루돌프)", "재방문": "한 번이면 충분", "자리": "2층 다락 자리, 1시간 정도", "정원": "크리스마스 분위기 남, 추워서 밖엔 오래 못 있음", "추천": "사진 찍기 좋아하는 분, 드라이브 나들이 코스"}
MAIN_KW = "일산 카페"
SUB_KWS = ["식사동 카페", "일산 정원 카페", "일산 베이커리 카페"]

TITLE = "[일산 카페 시카사] 아메리카노 6,800원 통나무집 정원 카페, 주차 넓어요"

B = [
    ("img", ["THUMB"]),
    ("p", "주말 점심을 먹고 남편이랑 커피 한 잔 하러 일산 카페 [[r:시카사]]에 들렀어요. ☕"),
    ("p", "식사동에 있는 통나무집 베이커리 카페랍니다. 🪵"),
    ("p", "콩애가에서 점심을 먹고 바로 이어서 간 나들이 코스였답니다. 🚗"),
    ("p", "다른 분들 후기를 보니 일본 교토 감성 카페로 많이 소개되더라고요! 🏯"),
    ("bubble", "미리보기"),
    ("img", ["0506", "0514", "0491", "0503"]),

    ("h", "📍 일산 카페 시카사 위치·주차"),
    ("img", ["0516", "0517"]),
    ("p", "식사동 카페 중에서도 [[B:주차장이 넓어서]] 차로 가기 진짜 편했어요! 🚗"),
    ("p", "주말인데도 주차 걱정은 전혀 없었답니다."),
    ("p", "건물 앞 자갈 주차장에 차가 쭉 서 있었는데도 자리가 남아 있었답니다. 🅿️"),
    ("p", "주말이라 그런지 손님이 정말 많았죠."),
    ("p", "🏠 상호: 시카사", {"b": 1}),
    ("p", "🗺 주소: 경기 고양시 일산동구 산황로 42 (식사동, 영수증 기준)", {"b": 1}),
    ("p", "🚗 주차: 매장 앞 넓은 주차장", {"b": 1}),
    ("p", "11/29(토) 오후 2시쯤 방문 기준이에요."),

    ("h", "🌲 통나무집 & 정원"),
    ("img", ["0506", "0507"]),
    ("p", "입구부터 [[r:통나무집]]이 눈에 들어와요! 🏡"),
    ("p", "문 앞에는 산타 옷을 입은 곰 인형이 서 있어요. 🧸"),
    ("p", "마당에는 빨간 리본을 단 사슴 모양 [[B:루돌프 장식]]이 여러 마리 놓여 있었답니다! 🦌"),
    ("p", "통나무를 쌓아 올린 2층 건물에 검은 지붕이라 장식이랑 진짜 잘 어울렸어요."),
    ("p", "12월을 앞두고 벌써 크리스마스 분위기가 완전 물씬 나더라고요! 🎄"),
    ("p", "루돌프 옆에서 사진 찍기 좋아서 연말 분위기 내고 싶은 날 가기 딱이에요."),
    ("img", ["0514", "0515"]),
    ("p", "건물 뒤로는 나무가 많은 정원이 넓게 펼쳐져 있어요. 🌳"),
    ("p", "자갈길 사이로 소나무가 서 있어요. 겨울이라 잎이 떨어진 나무들도 운치 있더라고요."),
    ("p", "정원을 한 바퀴 걸으면서 사진 찍는 분들이 꽤 있었죠. 📸"),
    ("p", "정원 곳곳에 야외 테이블도 놓여 있었답니다."),
    ("p", "다만 이날은 날이 추워서 밖에는 오래 못 있었죠. 🥶"),
    ("p", "정원을 천천히 걸으려면 날 풀린 봄·가을이 더 좋을 것 같아요."),
    ("p", "일산 정원 카페 찾으시는 분들이 좋아하실 만한 풍경이죠."),

    ("h", "🪑 매장 안 분위기"),
    ("img", ["0491", "0492"]),
    ("img", ["0493", "0494"]),
    ("p", "1층은 통창 너머로 정원이 보이는 자리가 많죠! 🪟"),
    ("p", "원목 바닥이랑 나무 기둥 덕분에 안이 포근한 느낌이랍니다. 🪵"),
    ("p", "창가 쪽에는 정원을 바라보고 나란히 앉는 바 좌석도 있었어요."),
    ("p", "통창이라 앉아 있으면 바깥 나무들이 그림처럼 보인답니다! 🖼"),
    ("img", ["0495", "0496"]),
    ("img", ["0497"]),
    ("p", "계단을 따라 올라가면 2층이 나온답니다."),
    ("img", ["0498", "0499"]),
    ("img", ["0500", "0501"]),
    ("p", "2층은 나무 서까래가 드러난 다락방 같은 공간이랍니다."),
    ("p", "러그와 스탠드 조명에 앤티크 가구가 놓인 자리도 있어서 층마다 분위기가 달랐어요. 🛋"),
    ("p", "1층이 밝고 탁 트인 느낌이라면 2층은 아늑한 오두막 느낌이랄까요?"),
    ("p", "저희는 [[B:2층 다락 자리]]에 앉아서 1시간 정도 머물렀답니다. ⏰"),
    ("p", "천장이 비스듬하게 내려오는 다락이라 숨은 방에 들어온 느낌이었죠! 🛖"),
    ("p", "창밖으로 정원 나무들이 내려다보여서 커피 마시며 쉬기 좋았답니다."),
    ("p", "2층에는 여럿이 둘러앉을 수 있는 큰 테이블 자리도 있어서 모임으로 가기에도 괜찮아 보였어요. 👨‍👩‍👧"),
    ("p", "다만 주말이라 [[B:손님이 정말 많아서]] 꽤 붐볐어요. 😅"),
    ("p", "자리를 잡으려면 1층, 2층을 한 바퀴 돌아봐야 했답니다."),
    ("p", "주말 오후에 가신다면 자리 찾는 데 시간이 조금 걸릴 수 있어요. ⏳"),

    ("h", "🥐 베이커리 & 디저트"),
    ("img", ["0485", "0486", "0487"]),
    ("img", ["0488", "0489", "0490"]),
    ("p", "카운터 앞에는 빵이 나무 쟁반마다 수북하게 놓여 있어요. 🥖"),
    ("p", "까만 빵, 크루아상 모양 빵, 동그란 크림빵까지 모양도 가지가지였답니다."),
    ("p", "일산 베이커리 카페답게 빵 종류가 정말 많았답니다! 🍞"),
    ("img", ["0481", "0482"]),
    ("img", ["0483", "0484"]),
    ("img", ["0511", "0512", "0513"]),
    ("p", "블루베리케이크, 티라미수, 당근케이크는 투명 용기에 담긴 떠먹는 케이크라 숟가락이 꽂혀 있더라고요. 🥄"),
    ("p", "과일타르트에는 딸기, 키위, 오렌지, 청포도, 블루베리가 알록달록 올라가 있었어요. 🍓"),
    ("p", "초코치즈는 동그란 접시에 한 조각씩 놓여 있었답니다."),
    ("menu", "🍰 [[y:진열대 디저트]] (가격표 기준)", ["블루베리케이크·오레오초코·티라미수·당근케이크: 각 7,500원", "초코치즈: 7,000원", "과일타르트: 5,300원"]),
    ("img", ["0508", "0509", "0510"]),
    ("p", "포장용 과자 상자도 따로 진열돼 있어서 선물용으로 사 가는 분들도 있겠더라고요. 🎁"),
    ("p", "빵 구경만 해도 시간이 훌쩍 가는 곳이랍니다."),
    ("p", "이번엔 커피만 마셔서 빵이랑 디저트는 구경만 했어요. 👀"),
    ("p", "후기를 보니 검은 지붕을 담았다는 시그니처 카사라떼랑 흑임자라떼가 유명하대요."),
    ("p", "라떼 좋아하시면 그쪽을 골라 보셔도 좋을 것 같아요."),

    ("h", "☕ 아이스 아메리카노 & 디카페인"),
    ("p", "오늘 주문한 메뉴는 [[p:아이스 아메리카노 6,800원, 디카페인 아메리카노 7,300원]]이에요!", {"b": 1}),
    ("img", ["0502", "0503"]),
    ("img", ["0505.gif"]),
    ("img", ["0504"]),
    ("p", "두 잔 합쳐서 14,100원이 나왔죠. 💳"),
    ("p", "디카페인으로 바꾸면 500원이 더 붙더라고요."),
    ("p", "커피는 코르크 받침 위에 'SIKASA' 로고가 찍힌 냅킨이랑 같이 나와요. ☕"),
    ("p", "디카페인은 따뜻하게 시켰는데 짙은 남색 머그잔에 담겨 나왔답니다. 머그잔 아래에도 코르크 받침이 깔려 있었어요."),
    ("p", "☕ 맛: 시카사 아메리카노는 [[r:산미가 있는]] 커피랍니다.", {"b": 1}),
    ("p", "산미 말고는 특별히 기억에 남는 맛은 없었답니다."),
    ("p", "산미 있는 커피 좋아하시면 시카사 아메리카노가 잘 맞을 것 같아요! 👍"),
    ("p", "아이스 아메리카노는 투명한 유리잔에 얼음을 가득 채워 나왔답니다. 🧊"),
    ("p", "💸 가격: 커피값은 비싼 편이에요. 그래도 이 통나무집이랑 정원 분위기를 생각하면 괜찮다 싶었어요.", {"b": 1}),

    ("hr",),
    ("h", "📌 좋았던 점"),
    ("p", "[[bl:✔️ 통나무집이랑 정원이 예쁜 일산 카페]]\n[[bl:✔️ 넓은 주차장이라 차로 가기 편함]]\n[[bl:✔️ 루돌프 장식까지 있는 크리스마스 분위기]]\n[[bl:✔️ 산미 있는 아메리카노, 디카페인도 있음]]"),
    ("p", "📌 아쉬운 점", {"b": 1}),
    ("p", "[[o:💦 아메리카노 6,800원으로 커피값이 비싼 편이고, 주말엔 손님이 많아 붐벼요.]]"),
    ("p", "📌 재방문 의사 및 총평: 🙆‍♀️🙆‍♀️", {"b": 1}),
    ("p", "사진 찍기 좋아하시는 분, 드라이브 나들이 코스를 찾는 분께 잘 맞는 곳이에요."),
    ("p", "저희는 한 번이면 충분했답니다."),
    ("p", "일산 드라이브 나들이 길에 정원 카페 찾으신다면 주말 붐비는 시간만 피해서 가 보세요 🫶"),
    ("p", "🎯 추천 대상", {"b": 1}),
    ("p", "🧡 사진 찍기 좋아하시는 분\n🧡 드라이브 나들이 코스 찾으시는 분"),
]

TAGS = "#일산카페 #시카사 #식사동카페 #일산정원카페 #일산베이커리카페 #고양카페 #통나무집카페 #일산대형카페 #주차되는카페 #일산크리스마스카페 #식사동베이커리 #고양시카페 #일산나들이 #일산가볼만한곳 #디카페인"
INLINE = re.compile(r"\[\[(r|p|y|g|bl|o|B|u|i):(.+?)\]\]", re.S)
EMO = re.compile(r'(?:[\U0001F300-\U0001FAFF☀-➿⭐⭕⌚-⏿](?:️)?(?:‍[\U0001F300-\U0001FAFF☀-➿](?:️)?)*)')


def plain(t):
    return INLINE.sub(lambda m: m.group(2), t)


def load(n):
    if n == "THUMB":   # 2026-12-01 사용자 지시: 글 맨 위 대표 사진 자리에 썸네일(THUMB_FILE)
        return Image.open(ROOT / THUMB_FILE).convert("RGB")
    im = Image.open(PHOTOS / (f"IMG_{n}" if "." in n else f"IMG_{n}.jpg")).convert("RGB")
    if n in ROTATE:   # 내용이 옆으로 누운 사진(메뉴판 등)은 자르지 않고 사진 자체를 돌림 (사용자 지시 2026-11-13)
        return im.rotate(ROTATE[n], expand=True)
    return im   # 2026-11-28 사용자 지시: 사진은 자르지 않음 (옆으로 누운 사진만 ROTATE로 세움)


def img_b64(n, w):
    im = load(n)
    im.thumbnail((w, w))
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=78)
    return base64.b64encode(buf.getvalue()).decode()


def rich(t):
    out, pos = [], 0
    for m in INLINE.finditer(t):
        out.append(html.escape(t[pos:m.start()]))
        k, s = m.group(1), html.escape(m.group(2))
        if k == "B": out.append(f"<b>{s}</b>")
        elif k == "u": out.append(f"<u>{s}</u>")
        elif k == "i": out.append(f"<i>{s}</i>")
        elif k == "y": out.append(f'<span class="hly">{s}</span>')
        else: out.append(f'<span style="color:{COLORS[k]}">{s}</span>')
        pos = m.end()
    out.append(html.escape(t[pos:]))
    return "".join(out).replace("\n", "<br>")


def wrap(t, n):
    """가운데 정렬용 줄바꿈: 띄어쓰기 단위로 n자 안팎에서 끊는다. [[..]] 서식 구간은 쪼개지 않는다."""
    if "\n" in t or len(plain(t)) <= n:
        return t
    toks = re.findall(r"\[\[[^\]]+\]\]\S*|\S+", t)
    out, cur = [], ""
    for tok in toks:
        cand = (cur + " " + tok).strip()
        if cur and len(plain(cand)) > n:
            out.append(cur); cur = tok
        else:
            cur = cand
    if cur: out.append(cur)
    return "\n".join(out)


def build_html():
    parts = []
    for blk in B:
        k = blk[0]
        if k == "img":
            ns = blk[1]
            w = 900 if len(ns) == 1 else 600
            imgs = "".join(f'<img src="data:image/jpeg;base64,{img_b64(n, w)}" alt="IMG_{n}">' for n in ns)
            parts.append(f'<div class="ph n{len(ns)}">{imgs}</div>')
        elif k == "p":
            o = blk[2] if len(blk) > 2 else {}
            cls = ["p"] + (["b"] if o.get("b") else []) + ([f"fs{o['fs']}"] if o.get("fs") else []) + (["chk"] if o.get("c") else [])
            note = f'<span class="note">확인: {html.escape(o["c"])}</span>' if o.get("c") else ""
            txt = blk[1]
            if ALIGN == "center":
                cls.append("center")
                if not o.get("fs") and not re.match(r"^\W", plain(txt)[:1]):
                    txt = wrap(txt, LINE)
            parts.append(f'<p class="{" ".join(cls)}">{rich(txt)}{note}</p>')
        elif k == "menu":
            rows = [f'<b>{rich(blk[1])}</b>'] + [
                (f'<b>{rich(it[0])}</b>' if it[1].get("b") else rich(it[0])) if isinstance(it, tuple) else rich(it)
                for it in blk[2]]
            parts.append(f'<p class="p">{"<br>".join(rows)}</p>')
        elif k == "q":
            parts.append(f'<div class="q"><span class="mk">❝</span>{"<br>".join(rich(x.strip()) for x in blk[1].split("/"))}<span class="mk">❞</span></div>')
        elif k == "bubble":
            parts.append(f'<div class="bubble">{rich(blk[1])}</div>')
        elif k in ("h", "hl"):
            parts.append(f'<div class="h">{rich(blk[1])}</div>')
        elif k == "hq":
            parts.append(f'<div class="q"><span class="mk">❝</span>{"<br>".join(rich(x.strip()) for x in blk[1].split("/"))}<span class="mk">❞</span></div>')
        elif k == "hb":
            parts.append(f'<p class="p b" style="margin-top:36px">{rich(blk[1])}</p>')
        elif k == "hr":
            parts.append('<hr>')
        elif k == "place":
            parts.append(f'<div class="place">📍 {html.escape(blk[1])} (네이버 장소 지도)</div>')
    tags = "".join(f'<span class="tag">{t}</span>' for t in TAGS.split())
    lines = [l for b in B if b[0] == "p" for l in plain(b[1]).split("\n")]
    n_emoji = sum(len(EMO.findall(l)) for l in lines)
    n_img = sum(len(b[1]) for b in B if b[0] == "img")
    n_chr = sum(len(plain(b[1])) for b in B if b[0] == "p")
    n_chk = sum(1 for b in B if b[0] == "p" and len(b) > 2 and b[2].get("c"))
    return f"""<title>일일미미 초안</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Gowun+Dodum&display=swap" rel="stylesheet">
<style>
/* 네이버 블로그 본문을 흉내 낸 한 장짜리 미리보기. 블로그와 같은 흰 배경 한 가지로 고정 */
:root{{--bg:#ffffff;--fg:#222222;--muted:#7a7f85;--line:#e6e8ea;--accent:#03c75a;--hl:#fff3b0;--hlnote:#8a5f00;--hly:#f4d400;--hlyfg:#222222;color-scheme:light}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--fg);font-family:'Gowun Dodum','Apple SD Gothic Neo','Malgun Gothic',sans-serif;font-size:16px;line-height:1.85}}
.wrap{{max-width:720px;margin:0 auto;padding-block:20px 60px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}}
.legend{{font-size:13px;color:var(--muted);border:1px solid var(--line);border-radius:10px;padding:10px 12px;margin-bottom:22px}}
.cat{{color:var(--accent);font-size:14px;margin-bottom:6px}}
h1{{font-size:22px;line-height:1.45;margin:0 0 10px;text-wrap:balance}}
.meta{{color:var(--muted);font-size:13px;border-bottom:1px solid var(--line);padding-bottom:16px;margin-bottom:24px}}
.p{{margin:0 0 14px;text-align:justify;word-break:keep-all}}
.b{{font-weight:700}}
.center{{text-align:center}}
.fs24{{font-size:21px;line-height:1.6}}
.fs19{{font-size:18px}}
.hly{{background:var(--hly);color:var(--hlyfg);padding:0 3px}}
.chk{{background:var(--hl);border-radius:4px;padding:2px 4px}}
.note{{display:block;font-size:12px;font-weight:400;color:var(--hlnote)}}
.ph{{display:grid;gap:4px;margin:22px 0 12px}}
.ph.n2,.ph.n4{{grid-template-columns:1fr 1fr}}.ph.n3{{grid-template-columns:1fr 1fr 1fr}}
.ph img{{width:100%;max-width:100%;height:auto;display:block;border-radius:2px}}
.ph.n2 img,.ph.n3 img,.ph.n4 img{{aspect-ratio:1;object-fit:cover}}
.q{{text-align:center;font-size:19px;font-weight:700;line-height:1.7;margin:30px 0;padding:6px 0}}
.q .mk{{display:block;font-size:34px;color:var(--muted);line-height:1}}
.bubble{{display:table;margin:26px auto 10px;padding:10px 22px;border:2px solid var(--fg);border-radius:22px;font-weight:700}}
.h{{font-size:18px;font-weight:700;margin:40px 0 18px;padding-bottom:8px;border-bottom:2px solid var(--fg);text-align:center}}
hr{{border:0;border-top:1px solid var(--line);margin:36px 0}}
.tags{{margin-top:28px;display:flex;flex-wrap:wrap;gap:6px}}
.tag{{color:var(--accent);font-size:14px}}
.place{{border:1px solid var(--line);border-radius:8px;padding:12px;margin:20px 0;color:var(--muted)}}
</style>
<div class="wrap">
<div class="legend">블로그에 올렸을 때 모습을 흉내 낸 미리보기입니다. 글자 색·크기·굵기는 실제 블로그에 적용할 서식 그대로입니다.<br>사진 {n_img}장 · 본문 약 {n_chr:,}자 · 이모지 {n_emoji}개 · 확인 필요 {n_chk}곳</div>
<div class="cat">먹보여행</div>
<h1>{html.escape(TITLE)}</h1>
<div class="meta">은똥잉 · 2026. 11. 15. 방문</div>
{chr(10).join(parts)}
<div class="tags">{tags}</div>
</div>"""


def build_md():
    out = [f"# {TITLE}", ""]
    for blk in B:
        k = blk[0]
        if k == "img":
            out.append(" ".join(f"![IMG_{n}](../photos/iliilmimi/blur/IMG_{n}.jpg)" for n in blk[1]))
        elif k == "p":
            o = blk[2] if len(blk) > 2 else {}
            t = INLINE.sub(lambda m: f"**{m.group(2)}**" if m.group(1) == "B" else f"<{m.group(1)}>{m.group(2)}</{m.group(1)}>", blk[1]).replace("\n", "  \n")
            if o.get("b"): t = f"**{t}**"
            if o.get("fs"): t = f"[{o['fs']}] " + t
            if o.get("c"): t += f" *(확인: {o['c']})*"
            out.append(t)
        elif k == "menu":
            md = lambda s: INLINE.sub(lambda m: f"**{m.group(2)}**" if m.group(1) == "B" else f"<{m.group(1)}>{m.group(2)}</{m.group(1)}>", s)
            rows = [f"**{md(blk[1])}**"] + [
                (f"**{md(it[0])}**" if it[1].get("b") else md(it[0])) if isinstance(it, tuple) else md(it) for it in blk[2]]
            out.append("  \n".join(rows))
        elif k == "q":
            out.append("> ❝ " + " / ".join(x.strip() for x in blk[1].split("/")) + " ❞")
        elif k == "bubble":
            out.append(f"> 💬 {blk[1]}")
        elif k in ("h", "hq", "hl", "hb"):
            out.append(f"### {blk[1]}")
        elif k == "hr":
            out.append("---")
        elif k == "place":
            out.append(f"[장소 지도: {blk[1]}]")
        out.append("")
    out.append(TAGS)
    return "\n".join(out)


if __name__ == "__main__":
    (OUT / "iliilmimi.html").write_text(build_html())
    (OUT / "iliilmimi.md").write_text(build_md())
    lines = [l for b in B if b[0] == "p" for l in plain(b[1]).split("\n")]
    print("ok", (OUT / "iliilmimi.html").stat().st_size // 1024, "KB",
          "| emoji", sum(len(EMO.findall(l)) for l in lines),
          "| lines w/ emoji %.0f%%" % (100 * sum(1 for l in lines if EMO.search(l)) / len(lines)),
          "| chars", sum(len(plain(b[1])) for b in B if b[0] == "p"))
