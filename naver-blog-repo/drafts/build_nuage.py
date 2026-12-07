"""누아주베이커리 방배본점 (2번 폴더, 11/30 월 08:52, 근처 일 보러). 아메리카노 2잔 + 빠다코코넛 러스크(따로 계산). 템플릿 T4.
사진 자르지 않음, 장소 지도 없음."""
import base64, html, io, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "drafts"
COLORS = {"r": "#f12f22", "p": "#f02c8c", "g": "#00a350", "bl": "#0076c8", "o": "#ff9c23"}
ALIGN = "left"
LINE = 22
PHOTOS = ROOT / "photos" / "nuage" / "blur"
RESEARCH_DIR = str(ROOT / "data" / "research" / "nuage")
CROP, NOCROP, ROTATE = {}, set(), {}
NDS_QUERY = ""
CATEGORY = "먹보여행"
NO_PLACE = True
TEMPLATE_ID = "T4"
TARGET_CHARS = 2600
STORE = "누아주베이커리"
MENU_KW = "빠다코코넛 러스크"
THUMB_FILE = "drafts/thumbs/final/누아주베이커리_썸네일.jpg"
NOCROP = set()
MEMO = {"계기": "주변에 일이 있어서", "주문": "아이스 아메리카노 2잔(디카페인 1, 르누아주 원두 1) 8,100원 + 빠다코코넛 러스크 따로 계산(가격 모름)",
        "커피": "산미 원두가 상큼, 가격(3,800원) 대비 만족", "러스크": "바삭하고 고소함", "매장": "넓고 자리 편함, 아침이라 한산했음",
        "아쉬움": "없음", "재방문": "근처 오면 또"}
MAIN_KW = "방배동 카페"
SUB_KWS = ["누아주베이커리 방배본점", "방배동 빵집", "방배동 소금빵"]

TITLE = "[방배동 카페 누아주베이커리] 빠다코코넛 러스크·아메리카노 3,800원 아침 커피"

B = [
    ("img", ["THUMB"]),
    ("p", "주변에 일이 있어서 아침 일찍 방배동 카페 [[r:누아주베이커리]]에 들렀어요. ☕"),
    ("p", "누아주베이커리 방배본점은 1층엔 빵, 2층엔 자리가 넉넉한 베이커리 카페랍니다. 🥐"),
    ("p", "아이스 아메리카노 두 잔이랑 빠다코코넛 러스크를 샀어요!"),
    ("img", ["0546"]),

    ("hl", "📍 방배동 카페 누아주베이커리 위치·주차"),
    ("img", ["0520", "0554"]),
    ("p", "하얀 건물 1층에 'NUAGE coffee & dessert' 간판이 걸려 있답니다. 🏢"),
    ("p", "건물 위쪽엔 'THE STUDIOS'라는 글씨도 보여서 찾기 쉬웠답니다."),
    ("p", "🏠 상호: 누아주베이커리 방배본점", {"b": 1}),
    ("p", "🗺 주소: 서울 서초구 서초대로23길 112, 1~2층 (영수증 기준)", {"b": 1}),
    ("p", "🚗 주차: 공간이 협소하다는 후기가 많아요 (방문 전 확인 추천)", {"b": 1}),
    ("p", "11/30(월) 아침 8시 50분쯤 방문 기준이랍니다."),
    ("p", "[[B:아침이라 한산했어요]]. 빵 고르기도, 자리 잡기도 여유로웠답니다. 😌"),

    ("hl", "🥖 방배동 빵집 진열대 구경"),
    ("img", ["0521", "0522", "0523"]),
    ("img", ["0524", "0525", "0526"]),
    ("p", "들어가자마자 유리 진열장에 빵이 가득하죠! 🍞"),
    ("p", "소금빵 종류만 해도 여러 가지였답니다. 🧂"),
    ("p", "방배동 소금빵 찾는 분들이라면 고르는 재미가 있겠더라고요."),
    ("img", ["0527", "0528", "0529"]),
    ("img", ["0530", "0531", "0532"]),
    ("img", ["0533", "0534", "0535"]),
    ("menu", "🧂 [[y:소금빵 (가격표 기준)]]", ["커피번 소금빵: 3,800원", "바질 토마토 소금빵: 4,200원", "소세지 소금빵: 4,200원", "쪽파 소금빵·유자 소금빵: 각 4,500원"]),
    ("menu", "🍞 [[y:식빵·스콘·구움과자]]", ["꿀고구마 식빵: 5,800원", "코코넛 스콘 3,700원 / 초코칩 스콘 3,600원 / 플레인 스콘 3,300원", "휘낭시에: 2,800원"]),
    ("p", "커피번 맛은 하얀 슈가파우더가 소복하게 뿌려져 있고 소세지 맛 위엔 할라피뇨가 올라가 있더라고요. 🌶"),
    ("p", "아침 9시도 안 된 시간인데 진열대가 벌써 빵으로 꽉 차 있어서 놀랐어요! 😲"),
    ("p", "포장 판매하는 러스크랑 구움과자 봉지도 한쪽에 진열돼 있어요. 🎁"),
    ("p", "꿀고구마 식빵은 큼직한 고구마 조각이 겉으로 삐져나올 만큼 들어 있었어요. 🍠"),
    ("p", "바질 토마토는 초록빛 반죽 위에 방울토마토가 박혀 있었어요. 쪽파 쪽은 위에 쪽파가 수북하게 올라가 있더라고요."),
    ("p", "유자 맛은 가운데를 갈라 하얀 크림을 채운 모양이었답니다."),
    ("p", "스콘은 코코넛·초코칩·플레인 세 가지가 나란히 놓여 있고 옆에 잼도 같이 팔고 있었죠. 🍓"),
    ("p", "휘낭시에랑 코코넛 가루를 묻힌 작은 구움과자들도 줄지어 있었죠."),
    ("p", "아래 냉장 칸에는 랩으로 포장한 샌드위치랑 크림빵도 들어 있었답니다. 🥪"),
    ("p", "선반 위에는 종이봉투에 담긴 포장 빵이랑 러스크 봉지가 차곡차곡 쌓여 있어서 선물용으로 사 가기도 좋아 보였어요. 🎁"),

    ("hl", "☕ 누아주베이커리 메뉴 & 원두 선택"),
    ("img", ["0537"]),
    ("p", "커피를 주문할 때 원두를 세 가지 중에 고를 수 있답니다. ☕"),
    ("menu", "🫘 [[y:원두 선택]]", ["클래식: 다크로스팅, 브라운슈가·다크초콜릿", ("[[p:르누아주: 미디엄로스팅, 플로럴·자두·체리]]", {"b": 1}), "디카페인: 다크로스팅, 헤이즐넛·다크초콜릿 (+500원)"]),
    ("menu", "🥤 [[y:커피 & 시그니처]]", [("[[p:아메리카노: 3,800원]]", {"b": 1}), "카페라떼: 4,500원", "누아주블루·흑임자·브라운·코코넛 아인슈페너: 각 5,200원", "시즌 스페셜 우베 라떼: 4,900원"]),
    ("p", "에이드, 스무디, 콜드브루, 잎차까지 논커피 메뉴도 꽤 많더라고요! 🍹"),
    ("p", "에이드는 대부분 5,500원, 잎차는 5,800원이고 콜드브루는 5,300원부터예요."),
    ("p", "말차라떼, 로얄밀크티, 클래식 딸기우유 같은 메뉴도 있어서 커피 안 드시는 분도 고르기 쉬워요."),
    ("img", ["0538", "0553"]),
    ("p", "입구 안내문에는 30년 동안 식품 제조를 해 온 기업이 연 베이커리 카페라고 적혀 있더라고요. 📜"),
    ("p", "국내 각 지역의 밭을 직접 관리해서 과일과 채소를 받는다고 해요. 🍓"),
    ("p", "원두도 현지 농장을 다녀와서 고른 뒤 직접 볶는다고 적혀 있더라고요."),
    ("p", "신선한 스페셜티 원두를 합리적인 가격에 내놓는다는 말처럼, 아메리카노가 3,800원이라 반가웠어요!"),
    ("p", "원산지랑 알레르기 정보도 판으로 따로 세워 두었더라고요. 📋"),

    ("hl", "😋 오늘 주문한 메뉴 솔직 후기"),
    ("p", "오늘 주문한 메뉴는 [[p:아이스 아메리카노 2잔(르누아주·디카페인), 누아주베이커리 빠다코코넛 러스크]]예요!", {"b": 1}),
    ("img", ["0549"]),
    ("p", "커피 두 잔은 3,800원씩에 디카페인 500원이 붙어 [[B:8,100원]]이었죠. 💳"),
    ("p", "러스크는 따로 계산해서 이 영수증에는 안 찍혔답니다."),
    ("p", "빵은 러스크 하나만 골랐답니다."),
    ("h", "1. 아이스 아메리카노 (3,800원)"),
    ("img", ["0543", "0544"]),
    ("img", ["0545"]),
    ("p", "🍒 르누아주 원두: 산미 원두라 [[r:상큼해요]].", {"b": 1}),
    ("p", "3,800원이라 [[B:가격 대비 만족]]스러웠답니다! 👍"),
    ("p", "하나는 디카페인 원두로 바꿔서 마셨어요. 🌙"),
    ("p", "르누아주 원두는 메뉴판에 플로럴·자두·체리 향이라고 소개돼 있는데 마셔 보니 상큼했답니다."),

    ("h", "2. 빠다코코넛 러스크"),
    ("img", ["0546", "0548"]),
    ("p", "투명 봉지에 '빠다코코넛 러스크' 스티커가 붙은 포장 제품이랍니다. 🥥"),
    ("p", "🥥 식감: [[r:바삭하고 고소해요]].", {"b": 1}),
    ("p", "봉지 앞에는 코코넛 향과 부드러운 버터가 어우러진 바삭한 식감이라는 설명이 적혀 있어요."),
    ("p", "누아주베이커리 빠다코코넛 러스크는 봉지 포장이라 남으면 그대로 챙겨 가기 좋겠더라고요. 🛍"),
    ("p", "가격은 따로 계산해서 기억이 안 나요. 가실 분들은 진열대 가격표를 확인해 보세요!"),

    ("hl", "🪑 넓은 2층 자리"),
    ("img", ["0536", "0539"]),
    ("img", ["0540", "0541", "0542"]),
    ("img", ["0550.gif"]),
    ("p", "2층은 [[B:넓고 자리가 편해요]]! 🪑"),
    ("p", "아침이라 손님이 거의 없어서 원하는 자리에 바로 앉을 수 있었답니다."),
    ("p", "창가 바 자리에 앉으면 통유리 너머로 바깥 거리가 보여요. 🪟"),
    ("p", "천장에는 실링팬이 돌아가고 바닥은 테라코타 타일이라 유럽 빵집 같은 느낌도 났어요."),
    ("p", "큰 창가 바 자리, 원목 테이블, 소파 자리까지 골고루 있더라고요. 🛋"),
    ("img", ["0551", "0552"]),
    ("p", "벽 한쪽엔 2026 크리스마스 케이크 예약 안내판이 세워져 있었어요! 🎄"),
    ("p", "케이크 사진 옆 안내판을 보니 세 가지 케이크를 예약받고 있었죠."),
    ("menu", "🎂 [[y:2026 크리스마스 케이크]]", ["베리 메리 크리스마스: 52,000원", "바닐라 더블 쇼콜라: 48,000원", "코코 밀크 스노우 (미니): 29,000원", "예약 12/20까지, 픽업 12/21~12/25"]),
    ("p", "베리 메리 크리스마스는 제누와즈에 동물성 생크림과 생딸기를 듬뿍 올린 케이크라고 적혀 있어요. 🍓"),
    ("p", "예약은 매장 직원에게 말하거나 전화로 하면 된대요. 안내판에 방배본점과 마곡점 번호가 같이 적혀 있어서 마곡에도 매장이 있다는 걸 알았답니다."),
    ("p", "연말 케이크 고민 중이시라면 12월 20일 전에 예약해 두세요! 📅"),

    ("hr",),
    ("hl", "📋 누아주베이커리 솔직 총평"),
    ("p", "- 좋았던 점", {"b": 1}),
    ("p", "[[bl:✔️ 상큼한 르누아주 산미 원두, 아메리카노 3,800원]]\n[[bl:✔️ 바삭하고 고소한 빠다코코넛 러스크]]\n[[bl:✔️ 넓고 편한 2층 자리, 아침엔 한산]]\n[[bl:✔️ 소금빵만 여러 종류인 빵 진열대]]"),
    ("p", "- 아쉬웠던 점", {"b": 1}),
    ("p", "[[o:💦 딱히 없었어요. 주차는 협소하다는 후기가 많으니 참고하세요.]]"),
    ("p", "📌 재방문 의사 및 총평: 🙆‍♀️🙆‍♀️🙆‍♀️", {"b": 1}),
    ("p", "아침에 커피 한 잔과 러스크로 가볍게 시작하기 좋은 방배동 카페예요."),
    ("p", "근처 오면 또 갈 거예요!"),
    ("p", "방배동 빵집 찾으신다면 누아주베이커리 꼭 들러 보세요 🫶"),
]

TAGS = "#방배동카페 #누아주베이커리 #누아주베이커리방배본점 #방배동빵집 #방배동소금빵 #빠다코코넛러스크 #누아주 #서초구카페 #방배동베이커리카페 #아침커피 #소금빵맛집 #르누아주 #디카페인 #내방역카페 #서초대로카페"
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
