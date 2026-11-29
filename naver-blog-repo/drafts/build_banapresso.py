"""바나프레소 언주역점 (3번 폴더, 11/17 화 오후 3시, 혼자 매장). 내돈내산(영수증 리뷰 4점 등록함, 카드는 사용자가 직접). 템플릿 T5.
사진 자르지 않음, 장소 지도 없음."""
import base64, html, io, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "drafts"
COLORS = {"r": "#f12f22", "p": "#f02c8c", "g": "#00a350", "bl": "#0076c8", "o": "#ff9c23"}
ALIGN = "left"
LINE = 22
PHOTOS = ROOT / "photos" / "banapresso" / "blur"
RESEARCH_DIR = str(ROOT / "data" / "research" / "banapresso")
CROP, NOCROP, ROTATE = {}, set(), {}
NDS_QUERY = ""
CATEGORY = "먹보여행"
NO_PLACE = True
TEMPLATE_ID = "T5"
TARGET_CHARS = 2800
STORE = "바나프레소"
MEMO = {"계기": "근처 일 보다가", "동행": "혼자, 매장에서", "음료": "아이스 디카페인 아메리카노 3,500원 - 가격이 저렴함",
        "전할 정보": "신메뉴·추천 메뉴", "분위기": "자리가 넓고 편함, 손님이 많음", "주문": "키오스크라 편함, 음료가 빨리 나옴",
        "아쉬움": "붐빔", "재방문": "근처 오면 또 들름", "별점": "괜찮음, 4점"}
MAIN_KW = "언주역 카페"
SUB_KWS = ["바나프레소 언주역점", "언주역 디카페인", "역삼동 카페"]

TITLE = "[언주역 카페 바나프레소] 디카페인 아메리카노 3,500원! 신메뉴·가격 정리"

B = [
    ("img", ["9940"]),
    ("p", "근처에서 일 보다가 잠깐 숨 돌리고 싶던 화요일 오후였어요. ☕ 언주역 카페 중에 눈에 띈 분홍 간판, [[r:바나프레소 언주역점]]에 혼자 들어갔답니다.", {"keep": 1}),
    ("p", "안녕하세요, 은똥잉이에요! 🙋‍♀️ 오늘은 가볍게 들른 가성비 카페 이야기랍니다. 제가 고른 건 아이스 디카페인 아메리카노 한 잔이었죠. 🧊 키오스크 메뉴 사진도 잔뜩 찍어 왔으니 신메뉴랑 가격까지 같이 정리해 볼게요.", {"keep": 1}),
    ("bubble", "미리보기"),
    ("img", ["9937", "9938", "9915"]),

    ("h", "📍 언주역 카페 바나프레소 위치"),
    ("img", ["9912", "9913"]),
    ("p", "5번 출구 계단을 올라와서 고개만 돌리면 분홍색 간판이 반겨 준답니다. 🩷 맞은편에는 차 여성의학연구소 건물이 있어서 찾기 쉽답니다. 다른 분들 후기를 보니 출구는 6번보다 5번이 훨씬 가깝다고 하니, 처음이라면 5번으로 나오세요! 🚇", {"keep": 1}),
    ("img", ["9914"]),
    ("p", "입구 앞 안내판에 적힌 대로 [[B:주차는 안 되고]] 테이크아웃할 때만 잠깐 정차할 수 있어요. 🚗 차로 오시면 이 점은 꼭 참고하세요! 😅", {"keep": 1}),
    ("p", "🏠 상호: 바나프레소 언주역점", {"b": 1}),
    ("p", "🗺 주소: 서울 강남구 논현로 570, 1층 (역삼동, 영수증 기준)", {"b": 1}),
    ("p", "🚇 위치: 언주역 5번 출구 바로 앞", {"b": 1}),
    ("p", "⏰ 영업: 평일 아침 6시 반부터 문을 연다는 후기가 많아요 (방문 전 확인 추천)", {"b": 1}),
    ("p", "🚗 주차: 불가 (테이크아웃 시 잠시 정차만 가능)", {"b": 1}),

    ("h", "🪑 매장 분위기"),
    ("img", ["9916", "9919", "9921f"]),
    ("p", "안으로 들어가니 생각보다 [[B:자리가 넓고 편했어요]]. 원목 의자랑 동그란 테이블이 넉넉하게 놓여 있고 창가 쪽에도 자리가 쭉 있더라고요. 🌿 노란 의자가 군데군데 있어서 매장이 환해 보였답니다. 💛 후기들을 보니 콘센트는 안쪽 벽 쪽 자리에만 있다고 하니, 노트북 쓰실 거라면 안쪽부터 살펴보세요! 💻", {"keep": 1}),
    ("p", "다만 오후 3시였는데도 손님이 진짜 많았답니다! 😲 언주역 카페 중에서도 직장인들이 많이 찾는 곳인지 주문하는 줄도, 앉아 있는 사람도 꽤 붐볐죠. 조용한 시간을 원하시면 이 점은 감안하고 가세요.", {"keep": 1}),
    ("img", ["9939.gif"]),
    ("p", "벽에 그려진 가을 나뭇잎 그림이 은근히 분위기를 살려 줘요. 🍂 혼자 앉아 쉬어 가기에 딱 좋았죠!", {"keep": 1}),

    ("h", "📱 키오스크 주문"),
    ("img", ["9922", "9917"]),
    ("p", "주문은 [[B:키오스크]]로 하는데 이게 완전 편하더라고요! 👍 위쪽에 '고소한, 신맛, 달달한, 달지않은' 같은 맛 버튼이 있어서 눌러 보면 취향에 맞는 메뉴만 골라 보여 줘요. 🔍 글자 크게 보기 버튼도 있어서 부모님이 쓰시기에도 괜찮겠더라고요. 매장에서 드실 땐 화면에 '좌석 여부 먼저 확인, 1인 1음료' 안내가 뜨니 자리부터 보고 주문하시면 된답니다. 화면 맨 위에서 매장 이용이랑 테이크아웃도 바로 고를 수 있어요.", {"keep": 1}),
    ("img", ["9918"]),
    ("p", "제가 고른 [[p:아이스 디카페인 아메리카노는 3,500원]]이죠. 💗 키오스크 설명을 보니 스위스 워터 프로세스 방식으로 카페인을 뺀 콜롬비아 싱글오리진 원두라고 적혀 있었답니다. ☕ 균형 잡힌 산미와 고소한 맛이 특징이라고 하더라고요.", {"keep": 1}),
    ("p", "원두는 기본 블렌딩, 디카페인, 시그니처(산미) 중에 고를 수 있고 사이즈도 기본이랑 빅바나 용량업이 있더라고요. 텀블러에 담아 달라는 옵션도 따로 있었답니다. 🥤 하트가 7,222개나 눌려 있는 걸 보니 인기 메뉴인가 봐요! 😆", {"keep": 1}),

    ("h", "🆕 신메뉴·추천 메뉴 & 가격"),
    ("img", ["9923", "9924"]),
    ("p", "키오스크에서 제일 먼저 보이는 신메뉴 칸에는 이런 메뉴들이 있었어요. 👀 메뉴 사진 옆에 큼직하게 '신메뉴' 딱지가 붙어 있어서 한눈에 들어오더라고요.", {"keep": 1}),
    ("menu", "🌽 [[y:신메뉴]]", [("[[p:옥수수리카노: 2,900원]]", {"b": 1}), "레모니카노: 3,400원", "레몬스파클링커피: 4,400원", "디카페인 레몬스파클링커피: 5,300원", "옥수수수염차·강남라떼도 신메뉴로 나와 있어요"]),
    ("menu", "☕ [[y:아메리카노 (할인가 기준)]]", ["핫 아메리카노: 1,800원 / 아이스 아메리카노: 2,000원", "시그니처아메리카노: 2,400원", "디카페인 아메리카노: 3,000원", "오렌지아메리카노: 3,400원 / 아샷추: 3,700원", "바나리카노(용량 Up): 3,300원"]),
    ("p", "아이스 아메리카노가 2,000원이라니 [[B:가격이 저렴한 게]] 확실히 바나프레소의 장점이죠. 💸 신메뉴 중에선 옥수수리카노가 2,900원이라 한 번 마셔 볼 만해 보였어요. 🌽", {"keep": 1}),
    ("img", ["9925", "9926", "9927"]),
    ("menu", "🍃 [[y:저당&제로슈가]]", ["저당 바닐라빈라떼: 4,400원", "제로슈가 아샷추: 3,700원", "저당 크리미라떼: 4,400원", "저당 바닐라빈 콜드브루: 4,800원"]),
    ("p", "커피라떼, 세트, 저당&제로슈가 메뉴도 따로 있어요. 입구 배너에는 바닐라빈 시리즈랑 3,300원짜리 진라떼 광고도 붙어 있었답니다. 🍦 단 걸 줄이고 싶은 분들은 저당&제로슈가 칸을 보시면 되는데, 저당 라떼가 4,400원대라 일반 라떼랑 크게 차이 나지 않더라고요. 🙂", {"keep": 1}),
    ("img", ["9928", "9929", "9930"]),
    ("p", "빅바나, 디카페인커피, 논커피라떼 칸까지 메뉴가 엄청 많아서 고르는 재미가 있더라고요. 🤭 디카페인 메뉴가 한 칸에 따로 모여 있어서 언주역 디카페인 커피 찾는 분들한테도 편할 것 같아요.", {"keep": 1}),
    ("img", ["9931", "9932", "9933"]),
    ("img", ["9934", "9935"]),
    ("p", "주스, 스무디, 티&에이드에 디저트랑 텀블러 같은 상품까지 키오스크에서 다 볼 수 있어요. 🍰", {"keep": 1}),
    ("menu", "🥐 [[y:디저트]]", ["페스츄리 에그타르트: 2,700원 (신메뉴)", "버터 프렌치토스트: 2,200원 (신메뉴)", "바나바나떡: 800원 (신메뉴) / 한입꿀떡: 1,900원", "햄치즈잉글리시머핀: 3,200원", "버터리소금빵: 2,800원 / 알밤술빵: 2,900원 (신메뉴)"]),
    ("p", "디저트도 대부분 2~3천 원대라 커피랑 같이 사도 부담이 진짜 적겠더라고요! 🥯 세트 칸에는 SALE 표시도 붙어 있어서 커피에 디저트 하나 곁들이실 분들은 세트부터 보시는 게 이득이겠죠? 바나바나떡은 800원이라 하나 집어 가기 좋아 보였어요.", {"keep": 1}),

    ("h", "🧊 아이스 디카페인 아메리카노"),
    ("p", "오늘 주문한 메뉴는 [[p:아이스 디카페인 아메리카노]] 한 잔이랍니다!", {"b": 1}),
    ("img", ["9937", "9940"]),
    ("p", "주문하고 나서 [[B:음료가 빨리 나왔어요]]! ⏱ 손님이 정말 많았는데도 오래 기다리지 않아서 너무 좋았답니다. 컵에 붙은 주문 번호 스티커에 메뉴 이름이 적혀 있어서 내 음료 찾기도 쉬웠죠. 🏷", {"keep": 1}),
    ("img", ["9938"]),
    ("p", "얼음 가득한 컵에 분홍 빨대가 꽂혀 나와요. 🩷 혼자 앉아서 천천히 마셨는데, 무엇보다 이 가격이면 부담 없이 자주 들를 수 있겠다 싶었죠! 😊 디카페인인데 3,500원이면 [[r:가성비 최고]]라고 생각해요.", {"keep": 1}),

    ("hr",),
    ("p", "📌 좋았던 점", {"b": 1}),
    ("p", "[[bl:✔️ 아이스 디카페인 아메리카노 3,500원으로 가격이 저렴해요]]\n[[bl:✔️ 자리가 넓고 편해서 혼자 쉬어 가기 좋아요]]\n[[bl:✔️ 키오스크 주문이 편하고 음료가 빨리 나와요]]\n[[bl:✔️ 신메뉴·디카페인 메뉴가 다양해요]]"),
    ("p", "[[o:💦 아쉬운 점: 손님이 많아서 붐벼요. 주차도 안 돼요.]]"),
    ("p", "📌 재방문 의사 및 총평: 🙋‍♀️", {"b": 1}),
    ("p", "별점은 4점! 근처에 오면 또 들를 거예요. 🫶 역삼동 카페 중에 가볍게 커피 한 잔 하실 곳 찾으시면 언주역 카페 바나프레소 언주역점 들러 보세요. 디카페인 메뉴도 다양하니 오후에 커피 한 잔 하실 때 골라 보세요! ☕", {"keep": 1}),
]

TAGS = "#언주역카페 #바나프레소 #바나프레소언주역점 #언주역디카페인 #역삼동카페 #언주역커피 #바나프레소신메뉴 #옥수수리카노 #디카페인아메리카노 #가성비카페 #강남카페 #논현로카페 #키오스크카페 #바나프레소메뉴 #혼카페"
INLINE = re.compile(r"\[\[(r|p|y|g|bl|o|B|u|i):(.+?)\]\]", re.S)
EMO = re.compile(r'(?:[\U0001F300-\U0001FAFF☀-➿⭐⭕⌚-⏿](?:️)?(?:‍[\U0001F300-\U0001FAFF☀-➿](?:️)?)*)')


def plain(t):
    return INLINE.sub(lambda m: m.group(2), t)


def load(n):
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
