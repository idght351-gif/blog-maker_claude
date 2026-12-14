"""벙커컴퍼니 압구정점 (2번 폴더, 12/12 토 오전 11시 40분쯤, 혼자). 브루잉 라이트 ICE 산미강조 7,000원. 템플릿 T5.
사진 자르지 않음, 장소 지도 없음. 영수증 사진(0913)은 영수증 리뷰용이라 제외."""
import base64, html, io, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "drafts"
COLORS = {"r": "#f12f22", "p": "#f02c8c", "g": "#00a350", "bl": "#0076c8", "o": "#ff9c23"}
ALIGN = "left"
LINE = 22
PHOTOS = ROOT / "photos" / "bunker" / "blur"
RESEARCH_DIR = str(ROOT / "data" / "research" / "bunker")
CROP, NOCROP, ROTATE = {}, set(), {}
NDS_QUERY = ""
CATEGORY = "먹보여행"
NO_PLACE = True
TEMPLATE_ID = "T5"
TARGET_CHARS = 2550
STORE = "벙커컴퍼니"
MENU_KW = "브루잉"
VISIT_DATE = "12/12(토) 오전"
THUMB_FILE = "drafts/thumbs/final/벙커컴퍼니_썸네일.jpg"
MEMO = {"동행": "혼자", "주문": "브루잉 라이트 ICE 산미강조 7,000원 (콜롬비아 핀카 라 카스테야나 럼 배럴 에이지드 내추럴)",
        "맛": "럼향·달콤한 향, 거품이 부드러움", "좋았던 점": "원두 설명 카드 좋음", "붐빔": "여유, 바로 앉음",
        "아쉬운 점": "가격이 조금 더", "재방문": "근처 오면 또", "한마디": "거품까지 부드러운 아이스 브루잉", "영수증 리뷰 별점": "5점"}
MAIN_KW = "압구정 카페"
SUB_KWS = ["압구정역 카페", "신사동 카페", "압구정 스페셜티 커피"]

TITLE = "[압구정 카페 벙커컴퍼니] 브루잉 커피 7,000원, 럼 배럴 원두 혼카페"

B = [
    ("img", ["THUMB"]),
    ("p", "브루잉 한 잔에 7,000원?! 😳"),
    ("p", "대체 뭐가 다르길래~ 싶어서 혼자 압구정 카페 [[r:벙커컴퍼니]]에 다녀왔답니다!"),
    ("p", "토요일 오전, 오늘의 목표는 [[B:아이스 브루잉 커피]] 한 잔이에요. 🧊"),
    ("q", "벙커컴퍼니 압구정점 / 브루잉 커피 7,000원"),
    ("bubble", "미리보기"),
    ("img", ["0907", "0904", "0897"]),

    ("h", "📍 압구정 카페 위치"),
    ("p", "근데 여기, 커피로 상까지 받은 곳이라는 거 아셨어요? 🏆"),
    ("img", ["0892", "0893"]),
    ("p", "붉은 벽돌 건물에 노란 [[B:'B']] 로고가 보이면 도착이에요! 🧱"),
    ("p", "그 답은 입구 옆 검은 안내판에 있답니다."),
    ("p", "2023년 코리아 바리스타 어워즈 베스트 커피 바! 이렇게 딱 적혀 있거든요."),
    ("p", "커피 좋아하시는 분들은 이것만으로도 들러 볼 이유가 생기죠! ✨"),
    ("info", ["📌 매장 정보", "🏠 상호: 벙커컴퍼니 압구정점", "🗺 주소: 서울 강남구 언주로167길 23, 1·2층 (신사동)",
              "🚇 위치: 압구정역 근처", "⏰ 영업: 매일 08:30~21:00", "🚗 주차: 전용 주차장 없음, 근처 공영주차장 이용",
              "📅 방문: 12/12(토) 오전 11시 40분쯤"]),
    ("p", "압구정역에서 걸어갈 만한 거리라 압구정역 카페로 들르기 딱이에요. 🚶‍♀️"),
    ("p", "차로 가신다면? 전용 주차장은 없어서 근처 공영주차장을 이용하셔야 해요."),

    ("h", "📋 브루잉, 뭘 골라야 하지?"),
    ("p", "문을 열면 길게 이어진 커피 바랑 메뉴판이 먼저 반겨 준답니다."),
    ("p", "메뉴판 앞에 서면 드는 생각! 브루잉은 뭘 어떻게 고르지? 🤔"),
    ("img", ["0894"]),
    ("menu", "☕ [[y:커피]]", ["게이샤 웍스: 9,500원", "에스프레소: 5,000원", "에스프레소 와이니 콘파냐: 6,000원",
                         ("[[p:브루잉커피: 7,000원]]", {"b": 1}), "쥬시롱블랙: 5,000원 / 디카페인 롱블랙: 5,000원",
                         "스탠다드 라떼: 6,000원 / 바닐라빈 라떼: 6,500원", "피넛버터 라떼: 6,500원 / 오리지널 아인슈페너: 6,500원"]),
    ("menu", "🍹 [[y:논커피]]", ["카카오 라떼·말차 라떼: 6,500원", "피나콜라다 라떼: 6,500원", "아이스티·슬러시: 7,000원", "피치 블로썸 티·탠저린 진저 티: 7,000원"]),
    ("p", "걱정 마세요, [[B:딱 두 번]]만 고르면 끝이에요! ✍️"),
    ("p", "첫 번째는 로스팅! 라이트와 다크 중에 골라요."),
    ("p", "두 번째는 물! 산미강조와 단맛강조 중에 고르면 된답니다."),
    ("p", "그래서 저는 [[p:라이트 + 산미강조]]에 아이스로 주문했어요!"),
    ("p", "브루잉 말고 다른 커피가 궁금하다면? 🫘"),
    ("p", "에스프레소는 와이니 베리, 버터리, 디카페인 세 가지 원두 중에 고를 수 있어요."),
    ("p", "탄산수도 같이 준다고 메뉴판에 적혀 있더라고요."),
    ("p", "게이샤 에스프레소에 레몬, 포도, 코코넛 밀크가 들어간 [[B:게이샤 웍스]]도 눈에 띄었죠!"),
    ("p", "라떼는 우유를 일반과 오트 중에 고를 수 있답니다. 🥛"),
    ("p", "원두를 디카페인으로 바꾸는 것도 돼요!"),
    ("p", "바닐라빈 라떼는 1,000원 추가하면 하겐다즈 바닐라 아이스크림을 올려 준다고 적혀 있어요. 🍦"),
    ("p", "커피가 부담스러우면 발로나 카카오가 들어간 카카오 라떼나 말차 라떼도 있답니다. 🍵"),
    ("p", "참! 에스프레소 메뉴랑 스몰 라떼, 아인슈페너는 테이크아웃이 안 된다고 하니 꼭 체크하세요. 📝"),

    ("h", "🥐 커피만 있냐고요? 디저트도 있어요!"),
    ("p", "주문하고 돌아섰는데, 어? 바로 앞에 디저트 진열대가 있잖아요! 🍰"),
    ("img", ["0914"]),
    ("p", "커피 바 앞으로 디저트가 쭉 줄지어 있답니다."),
    ("img", ["0895", "0896"]),
    ("p", "꽃 모양, 하트 모양, 리본 모양까지 모양이 정말 다양해요!"),
    ("p", "주황색 꽃 모양 빵 가운데엔 반짝이는 필링이 올라가 있더라고요. ✨"),
    ("img", ["0897"]),
    ("p", "12월이라 그런지 [[B:크리스마스]] 디저트도 등장했어요! 🎄"),
    ("p", "딸기를 잔뜩 올린 트리 모양 빵에 리스랑 눈사람 장식까지 꽂혀 있었죠. ⛄"),
    ("img", ["0898", "0899"]),
    ("p", "초콜릿 입힌 크루아상에 동그란 디저트까지, 골라 먹는 재미가 있겠죠? 🍫"),
    ("p", "그럼 그 옆 벽 선반엔 뭐가 있었냐면요~"),
    ("img", ["0900", "0901", "0902"]),
    ("p", "두둥! [[B:원두 봉투]]랑 드립백 상자들이에요! 🛍"),
    ("p", "그러니까 방금 고른 원두를 집에서도 마실 수 있다는 거죠!"),
    ("p", "압구정 스페셜티 커피를 집에서도 즐기고 싶다면 신사동 카페 들른 김에 하나 챙겨 가셔도 좋아요. ☕"),

    ("h", "🪑 주말에 가도 자리 있을까?"),
    ("p", "토요일이라 사람 많으면 어떡하지 싶으시죠? 🤔"),
    ("p", "제가 간 토요일 오전엔 자리가 [[B:여유]] 있어서 바로 앉았답니다! 🙌"),
    ("img", ["0904"]),
    ("p", "가게 안은 나무 천장에 벽이 둥글게 이어지는 모습이에요."),
    ("p", "바리스타분들은 커피 바에서 쉴 새 없이 커피를 내리고 계셨죠. ☕"),
    ("img", ["0903", "0905", "0906"]),
    ("p", "자리는 낮은 [[B:초록 가죽 소파]]랑 네모난 스툴이에요. 💚"),
    ("p", "창가 쪽은 햇빛이 잘 들어와서 정말 밝았답니다! ☀️"),
    ("p", "근데 1층이 꽉 차도 걱정 없어요!"),
    ("p", "[[B:2층]]에도 좌석이 따로 있거든요."),
    ("p", "1층 문을 열고 나가면 야외 테라스 자리도 있답니다. 🌿"),

    ("h", "🧊 벙커컴퍼니 브루잉, 7,000원의 비밀"),
    ("p", "자, 드디어! 브루잉 7,000원, 뭐가 다를까요? 🤔"),
    ("p", "오늘 주문한 메뉴는 [[p:브루잉 라이트 아이스 (산미강조)]]예요!", {"b": 1}),
    ("img", ["0907", "0908"]),
    ("p", "벙커컴퍼니 브루잉은 주황빛 유리컵에 담겨 나와요. 🧡"),
    ("p", "컵 위로 하얀 거품이 소복하게 올라간 모습이 딱 보이죠!"),
    ("img", ["0909"]),
    ("p", "그 답은 커피랑 같이 나온 [[B:원두 설명 카드]]에 다 있었어요! 📝"),
    ("p", "두둥! 이날 원두는 '콜롬비아 핀카 라 카스테야나 럼 배럴 에이지드 내추럴'이었답니다. 🥃"),
    ("p", "콜롬비아 킨디오 지역, 해발 1,600~1,700m에서 자란 카스티요 품종이에요."),
    ("p", "체리를 골라 약 24시간 1차 발효를 한 다음 럼을 숙성하던 오크 배럴로 옮겼다고 해요."),
    ("p", "그 배럴에서 무려 50시간 발효! 그다음 다시 10~20일 숙성!"),
    ("p", "럼 배럴을 발효에 한 번, 숙성에 한 번, 두 번이나 쓰는 거죠. 😮"),
    ("p", "카드 덕분에 어떤 커피인지 알고 마시니까 진짜 좋았답니다!"),
    ("img", ["0911", "0912"]),
    ("p", "🥃 향: [[r:럼향이 달콤해요]]!", {"b": 1}),
    ("p", "그래서 한 모금 딱 마셨는데… 향긋한 럼향이랑 달콤한 향이 솔솔~ 올라왔어요!"),
    ("p", "카드에 적힌 컵노트는 파인애플, 옐로 플라워, 코코넛 워터였답니다. 🍍"),
    ("p", "☁️ 거품: [[r:정말 부드러워요]]!", {"b": 1}),
    ("p", "위에 올라간 거품은 또 왜 이렇게 보들보들한 거죠?!"),
    ("p", "아이스인데도 입에 닿는 느낌이 정말 폭신했어요. ☁️"),
    ("p", "✨거품까지 부드러운 아이스 브루잉✨"),
    ("p", "7,000원이 싸진 않지만 카드 읽고 나니까 \"아~ 이래서구나!\" 했답니다 ㅎㅎ"),

    ("hr",),
    ("h", "📌 좋았던 점"),
    ("p", "[[bl:✔️ 럼향·달콤한 향이 나는 아이스 브루잉]]\n[[bl:✔️ 부드러운 거품]]\n[[bl:✔️ 원두 이야기를 알려 주는 설명 카드]]\n[[bl:✔️ 로스팅·물까지 고르는 브루잉 주문]]"),
    ("p", "📌 아쉬운 점", {"b": 1}),
    ("p", "[[o:💦 브루잉 한 잔 7,000원으로 가격이 조금 있는 편이에요.]]"),
    ("p", "📌 재방문 의사 및 총평: 🙆‍♀️🙆‍♀️🙆‍♀️🙆‍♀️", {"b": 1}),
    ("p", "거품까지 부드러운 아이스 브루잉, 혼자서도 진짜 편하게 즐기고 왔어요."),
    ("p", "압구정 카페 찾으신다면? 저는 근처 올 때 또 들를 거랍니다! ☕"),
    ("p", "이상 벙커컴퍼니 브루잉 7,000원의 비밀을 풀고 온 은똥잉의 솔직후기였습니다! 🤍"),
]

TAGS = "#압구정카페 #벙커컴퍼니 #벙커컴퍼니압구정점 #압구정역카페 #신사동카페 #압구정스페셜티커피 #브루잉커피 #핸드드립 #스페셜티커피 #압구정디저트카페 #강남카페 #혼카페 #압구정로데오카페 #원두맛집 #럼배럴커피"
# build 파일 공통 뒷부분 (2026-12-08). build_<가게>.py = 설정·B·TAGS (앞부분) + 이 파일 내용.
# 블록: img / p / menu / q / bubble / h / hq / hl / hb / hr / place / info(매장 정보 상자, 인용구5)
_NAME = Path(__file__).stem.removeprefix("build_")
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
        elif k == "info":
            parts.append('<div class="info">' + "<br>".join((f"<b>{rich(r)}</b>" if i == 0 else rich(r)) for i, r in enumerate(blk[1])) + '</div>')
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
    return f"""<title>{html.escape(STORE)} 초안</title>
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
.info{{border:3px solid #d5d5d5;padding:22px 26px;text-align:center;margin:26px auto;max-width:460px;line-height:2;position:relative}}
.info:after{{content:"";position:absolute;right:-3px;bottom:-3px;border-style:solid;border-width:0 0 34px 34px;border-color:transparent transparent #fff #c4c4c4}}
.place{{border:1px solid var(--line);border-radius:8px;padding:12px;margin:20px 0;color:var(--muted)}}
</style>
<div class="wrap">
<div class="legend">블로그에 올렸을 때 모습을 흉내 낸 미리보기입니다. 글자 색·크기·굵기는 실제 블로그에 적용할 서식 그대로입니다.<br>사진 {n_img}장 · 본문 약 {n_chr:,}자 · 이모지 {n_emoji}개 · 확인 필요 {n_chk}곳</div>
<div class="cat">먹보여행</div>
<h1>{html.escape(TITLE)}</h1>
<div class="meta">은똥잉 · {globals().get("VISIT_DATE", "")} 방문</div>
{chr(10).join(parts)}
<div class="tags">{tags}</div>
</div>"""


def build_md():
    out = [f"# {TITLE}", ""]
    for blk in B:
        k = blk[0]
        if k == "img":
            out.append(" ".join(f"![IMG_{n}](../photos/{PHOTOS.parent.name}/blur/IMG_{n}.jpg)" for n in blk[1]))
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
        elif k == "info":
            out.append("> " + "  \n> ".join(blk[1]))
        elif k == "hr":
            out.append("---")
        elif k == "place":
            out.append(f"[장소 지도: {blk[1]}]")
        out.append("")
    out.append(TAGS)
    return "\n".join(out)


if __name__ == "__main__":
    (OUT / f"{_NAME}.html").write_text(build_html())
    (OUT / f"{_NAME}.md").write_text(build_md())
    lines = [l for b in B if b[0] == "p" for l in plain(b[1]).split("\n")]
    print("ok", (OUT / f"{_NAME}.html").stat().st_size // 1024, "KB",
          "| emoji", sum(len(EMO.findall(l)) for l in lines),
          "| lines w/ emoji %.0f%%" % (100 * sum(1 for l in lines if EMO.search(l)) / len(lines)),
          "| chars", sum(len(plain(b[1])) for b in B if b[0] == "p"))
