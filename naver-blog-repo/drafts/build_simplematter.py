"""심플매터커피로스터스 (4번 폴더, 11/14 토 오후 1시, 남편과). 내돈내산(영수증 리뷰 5점 등록함). 템플릿 T1.
사진 자르지 않음, 장소 지도 없음."""
import base64, html, io, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "drafts"
COLORS = {"r": "#f12f22", "p": "#f02c8c", "g": "#00a350", "bl": "#0076c8", "o": "#ff9c23"}
ALIGN = "left"
LINE = 22
PHOTOS = ROOT / "photos" / "simplematter" / "blur"
RESEARCH_DIR = str(ROOT / "data" / "research" / "simplematter")
CROP, NOCROP, ROTATE = {}, set(), {}
NDS_QUERY = ""
CATEGORY = "먹보여행"
NO_PLACE = True
TEMPLATE_ID = "T1"
TARGET_CHARS = 2700
STORE = "심플매터"
MENU_KW = "싱글오리진"
NOCROP = set()
MEMO = {"동행": "남편과, 커피 마시러", "싱글오리진": "과일향·산미가 진함", "아메리카노(디카페인·다크)": "디카페인인데 맛 차이 없음, 크레마가 진함",
        "매장": "넓고 자리 편함, 조용해서 오래 있기 좋음", "아쉬움": "없음", "추천": "산미 있는 커피 좋아하는 분", "재방문": "무조건, 다른 싱글오리진도", "별점": 5}
MAIN_KW = "까치산역 카페"
SUB_KWS = ["심플매터커피로스터스", "화곡동 카페", "강서구 카공 카페"]

TITLE = "[까치산역 카페 심플매터] 싱글오리진 7,500원 산미 진한 로스터리, 주차 90분"

B = [
    ("img", ["9809"]),
    ("p", "안녕하세요 여러분, 은똥잉이에요! 🙋‍♀️"),
    ("p", "오늘은 까치산역 카페 중에서 남편이랑 커피 마시러 일부러 찾아간 곳을 소개할게요. ☕"),
    ("p", "화곡동에 있는 로스터리 카페, [[r:심플매터커피로스터스]]랍니다."),
    ("p", "원두를 매장에서 직접 볶는 곳이라 메뉴판부터 원두 이야기가 가득했답니다!"),
    ("q", "심플매터 싱글오리진 / 과일향과 산미가 진한 한 잔 🍊"),
    ("bubble", "미리보기"),
    ("img", ["9802", "9805", "9803", "9784"]),

    ("hq", "📍 까치산역 카페 심플매터 / 위치·주차·영업 정보"),
    ("img", ["9781"]),
    ("p", "큰길가 1층에 하얀 간판이 걸려 있어서 찾기 어렵지 않답니다. 🏢"),
    ("p", "통유리 창이라 밖에서도 안이 훤히 보이더라고요. 창가 쪽에 화분이 많아서 첫인상부터 싱그러웠어요."),
    ("img", ["9782", "9783"]),
    ("p", "유리문에는 반려동물 동반 취식 안내가 붙어 있었답니다! 🐶"),
    ("p", "광견병 예방접종 확인이 필수래요. 💉 포장 주문만 할 때는 접종 확인이 필요 없다고 적혀 있었어요."),
    ("p", "소형 강아지·고양이만, 한 사람당 한 마리씩, 매장 전체 세 마리까지 들어갈 수 있다고 하네요. 🐱"),
    ("p", "케이지나 슬링백도 챙겨 가셔야 한답니다."),
    ("p", "🏠 상호: 심플매터커피로스터스", {"b": 1}),
    ("p", "🗺 주소: 서울 강서구 강서로7길 31, 1층 (영수증 기준)", {"b": 1}),
    ("p", "🚇 위치: 까치산역 3번 출구에서 걸어서 5~6분 (후기 기준)", {"b": 1}),
    ("p", "📅 휴무: 매주 화요일 (후기 기준, 방문 전 확인 추천)", {"b": 1}),
    ("p", "🚗 주차: 매장 이용 시 60분, 최대 90분 (영수증 안내)", {"b": 1}),
    ("p", "🪑 좌석: 음료 1잔에 3시간 이용 (영수증 안내)", {"b": 1}),
    ("p", "11/14(토) 오후 1시 방문 기준이에요. ⏰"),
    ("p", "화곡동 카페인데 [[B:매장 앞에 주차 공간]]이 있어서 차로 오셔도 괜찮아요! 🚗"),

    ("hq", "🪴 넓고 조용한 매장 / 오래 앉아 있기 좋아요"),
    ("img", ["9785", "9786"]),
    ("p", "안으로 들어가면 [[B:자리가 넓고 편해요]]. 😊"),
    ("p", "푹신한 소파 자리, 큰 원목 테이블, 2인 테이블까지 골고루 있더라고요."),
    ("p", "초록 화분이 곳곳에 놓여 있어서 분위기가 차분했답니다."),
    ("img", ["9795f", "9796"]),
    ("p", "무엇보다 [[B:조용해서 오래 있기 좋았어요]]! 🤫"),
    ("p", "토요일 점심인데도 시끌벅적하지 않아서 오래 머물기 정말 좋았죠."),
    ("p", "음료 한 잔에 3시간까지 앉아 있을 수 있다니 강서구 카공 카페 찾는 분들께도 완전 괜찮겠더라고요. 💻"),
    ("p", "다만 콘센트는 많지 않다는 후기가 있으니 노트북 쓰실 거면 자리부터 살펴보세요. 콘센트 있는 자리를 먼저 잡고 주문하면 마음이 편하겠죠?"),
    ("img", ["9797", "9800"]),
    ("p", "카운터 옆에는 원두를 직접 볶는 로스팅 룸이 따로 있어요. 🔥"),
    ("p", "이름에 로스터스가 붙은 이유가 있었네요!"),
    ("img", ["9799"]),
    ("p", "물이랑 냅킨, 시럽은 셀프 코너에서 챙기면 된답니다. 트레이 위에 물병이랑 컵이 같이 놓여 있어서 따로 물어볼 필요가 없었어요."),

    ("hq", "📋 심플매터 메뉴 & 가격 / 원두 고르는 법"),
    ("img", ["9787", "9790"]),
    ("p", "주문은 카운터 옆 키오스크로 한답니다. 📱"),
    ("p", "제가 갔던 날은 화면에 '오늘 8시 마감'이라고 떠 있었죠. 저녁 늦게 가실 땐 마감 시간도 한 번 보고 가세요!"),
    ("img", ["9789"]),
    ("menu", "☕ [[y:에스프레소]]", [("[[p:아메리카노: 5,000원]]", {"b": 1}), "카페라떼·카푸치노: 5,500원", "카라멜·바닐라·헤이즐넛 라떼: 6,000원", "아인슈페너·흑임자슈페너: 6,500원"]),
    ("menu", "🫖 [[y:필터 커피]]", ["시그니처 블렌딩: 6,000원", ("[[p:싱글오리진: 6,500원]]", {"b": 1}), "콜드브루: 6,500원 / 콜드브루 라떼: 7,000원", "베트남 커피 카페 쓰어다: 6,500원(핫) / 7,000원(아이스)"]),
    ("menu", "🌟 [[y:시그니처 커피]]", ["바리라떼: 6,500원", "아포가토: 7,500원", "샤케라또: 6,500원", "카페모카크림 샷라떼: 7,000원", "아이리쉬 커피: 9,000원"]),
    ("menu", "🍵 [[y:논커피]]", ["넛풀넛풀(오곡라떼): 6,500원", "보성뽀송 말차라떼: 6,000원", "밀크티: 7,000원 / 얼그레이 홍차: 6,000원", "레몬에이드·자몽서빗 에이드: 6,500원"]),
    ("p", "아이스는 500원이 추가된답니다. 🧊 메뉴가 생각보다 많아서 커피 안 드시는 분이랑 같이 가도 고를 게 많겠더라고요!"),
    ("p", "텀블러를 가져가면 아메리카노·라떼류는 샷 하나를 무료로 더 넣어 준대요! 🥤"),
    ("p", "음료랑 원두는 5% 적립이 되고, 3,500포인트부터 쓸 수 있답니다. 💳 이날도 결제하고 650포인트가 쌓였더라고요."),
    ("img", ["9788", "9791"]),
    ("p", "원두는 블렌딩 세 가지에 싱글오리진까지 고를 수 있답니다. 🫘 메뉴판 옆에 원두 설명 카드가 따로 놓여 있어요."),
    ("menu", "🫘 [[y:블렌딩 원두]]", ["1번 Simple Matter: 풍부한 아로마, 열대과일 산미 (약배전)", "2번 Simple Answer: 묵직한 바디, 다크초콜릿·카카오 (강배전, 디카페인 +500원)", "3번 Simple Life: 견과류·고소함·단맛의 균형 (중배전)"]),
    ("p", "카드에 적힌 설명을 보고 취향대로 고르면 돼서 처음 가도 어렵지 않았어요!"),
    ("p", "산미를 좋아하면 1번, 진한 쪽이 좋으면 2번, 고소한 맛이 좋으면 3번을 고르면 된답니다. ☕"),
    ("p", "저희가 마신 디카페인 아메리카노는 2번 블렌딩을 디카페인으로 바꾼 거라 500원이 더 붙었어요."),
    ("p", "원두를 집에서 내려 드시는 분들은 원두도 따로 살 수 있어요. 블렌딩은 200g 15,000원, 싱글오리진은 200g 17,000원부터예요. 🛍"),
    ("p", "400g을 사면 아메리카노 한 잔을 서비스로 준대요! ☕"),
    ("img", ["9792", "9793", "9794"]),
    ("p", "쇼케이스에는 쿠키랑 케이크 같은 디저트도 있었답니다."),

    ("hq", "😋 오늘 주문한 메뉴 / 솔직 후기"),
    ("p", "오늘 주문한 메뉴는 [[p:싱글오리진(아이스), 디카페인 아메리카노]]예요!", {"b": 1}),
    ("p", "두 잔 합쳐서 [[B:13,000원]]이 나왔어요. 💳 1인당 6,500원 꼴이죠."),
    ("h", "1. 싱글오리진 (아이스·로스팅 옵션 포함 7,500원)"),
    ("img", ["9802", "9807"]),
    ("p", "원두는 에티오피아 무산소 원두로 골랐죠. 🇪🇹"),
    ("p", "트레이에 커피가 담긴 유리 서버랑 동그란 얼음 잔이 따로 나와요."),
    ("img", ["9806.gif"]),
    ("p", "얼음 잔에 커피를 직접 부어 마시는 방식이랍니다! 🧊 서버에 남은 커피는 조금씩 나눠 부어 가며 마셨어요."),
    ("img", ["9805", "9809"]),
    ("p", "🍊 향: 한 모금 마시자마자 [[r:과일 향]]이 확 올라와요.", {"b": 1}),
    ("p", "🍋 산미: 새콤한 산미가 정말 진하게 살아 있어요.", {"b": 1}),
    ("p", "산미 있는 커피 좋아하시면 심플매터 싱글오리진은 완전 추천이에요! ✨ 반대로 신 커피를 안 좋아하시면 고소한 블렌딩 쪽이 맞을 거예요."),
    ("img", ["9801.gif"]),

    ("h", "2. 디카페인 아메리카노 (다크 원두, 5,500원)"),
    ("img", ["9803", "9804"]),
    ("p", "다른 한 잔은 디카페인 아메리카노였어요. ☕"),
    ("p", "🟤 크레마: 위에 올라간 [[B:크레마가 진해요]].", {"b": 1}),
    ("p", "🤎 맛: 디카페인인데 일반 아메리카노랑 맛 차이를 진짜 못 느꼈어요!", {"b": 1}),
    ("img", ["9808.gif"]),
    ("p", "카페인 걱정 있는 분들도 맛 포기 안 하고 마실 수 있겠더라고요. 👍"),
    ("p", "심플매터 싱글오리진이 상큼한 쪽이라면 이건 진한 쪽이라 둘이 나눠 마시기 좋았답니다! 😋"),

    ("hr",),
    ("hq", "✨ 심플매터 솔직 총평 / 좋았던 점·아쉬운 점"),
    ("p", "📌 좋았던 점", {"b": 1}),
    ("p", "[[bl:✔️ 과일 향과 산미가 진한 싱글오리진 (7,500원)]]\n[[bl:✔️ 디카페인인데도 맛 차이 없고 크레마 진한 아메리카노]]\n[[bl:✔️ 넓고 조용해서 오래 앉아 있기 좋은 매장, 1잔 3시간]]\n[[bl:✔️ 매장 이용 시 최대 90분 주차]]"),
    ("p", "📌 아쉬운 점", {"b": 1}),
    ("p", "[[o:💦 딱히 없었어요. 화요일 휴무라는 후기가 있으니 요일만 확인하고 가세요.]]"),
    ("p", "📌 재방문 의사 및 총평: 🙆‍♀️🙆‍♀️🙆‍♀️🙆‍♀️🙆‍♀️", {"b": 1}),
    ("p", "별점은 5점! 무조건 또 갈 거예요. 🥰"),
    ("p", "다음엔 다른 싱글오리진 원두도 마셔 보려고요. ✨"),
    ("p", "🎯 추천 대상", {"b": 1}),
    ("p", "🧡 산미 있는 커피 좋아하시는 분\n🧡 조용히 오래 앉아 있을 까치산역 카페 찾으시는 분"),
]

TAGS = "#까치산역카페 #심플매터 #심플매터커피로스터스 #화곡동카페 #강서구카공카페 #심플매터싱글오리진 #까치산카페 #화곡카페 #로스터리카페 #싱글오리진 #디카페인 #주차되는카페 #강서구카페 #강서로카페 #카공카페"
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
