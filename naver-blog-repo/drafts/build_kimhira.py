"""김희라 한국식왕돈까스 (1번 폴더, 12/7 월 저녁 7시 40분쯤, 남편과). 스파돈까스곱빼기 16,000 + 쫄면 9,000 = 25,000원. 템플릿 T3.
사진 자르지 않음, 장소 지도 없음. 영수증 사진(0805)은 영수증 리뷰용이라 제외."""
import base64, html, io, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "drafts"
COLORS = {"r": "#f12f22", "p": "#f02c8c", "g": "#00a350", "bl": "#0076c8", "o": "#ff9c23"}
ALIGN = "left"
LINE = 22
PHOTOS = ROOT / "photos" / "kimhira" / "blur"
RESEARCH_DIR = str(ROOT / "data" / "research" / "kimhira")
CROP, NOCROP, ROTATE = {}, set(), {}
NDS_QUERY = ""
CATEGORY = "먹보여행"
NO_PLACE = True
TEMPLATE_ID = "T3"
TARGET_CHARS = 3100
STORE = "김희라 왕돈까스"
MENU_KW = "스파돈까스"
VISIT_DATE = "12/7(월) 저녁"
THUMB_FILE = "drafts/thumbs/final/김희라왕돈까스_썸네일.jpg"
MEMO = {"동행": "남편과 저녁", "주문": "스파돈까스 곱빼기 16,000 + 쫄면 9,000 = 25,000원 (키오스크)",
        "돈까스·소스": "소스 새콤달콤, 스파게티랑 잘 어울림, 곱빼기라 양 엄청 많음",
        "쫄면": "새콤매콤, 돈까스랑 궁합 좋음, 채소 듬뿍",
        "기타": "크림수프 옛날 맛, 고추·쌈장·깍두기 좋았음, 셀프 수정과 맛있음, 넓고 주차 편함",
        "붐빔": "여유, 바로 앉음", "아쉬운 점": "없음", "재방문": "무조건", "한마디": "30년 옛날 돈까스 맛"}
MAIN_KW = "화곡동 맛집"
SUB_KWS = ["화곡역 돈까스", "강서구 왕돈까스", "우장산역 맛집"]

TITLE = "[화곡동 맛집 김희라 왕돈까스] 스파돈까스 곱빼기 16,000원, 30년 노포 주차 팁"

B = [
    ("img", ["THUMB"]),
    ("p", "옛날 경양식 돈까스 맛, 다들 한 번씩 그리울 때 있으시죠? 🙋‍♀️"),
    ("p", "월요일 저녁에 남편이랑 화곡동 맛집 [[r:김희라 왕돈까스]]에 다녀왔어요."),
    ("p", "1996년에 문을 열어서 올해로 딱 [[B:30주년]]이 된 돈까스집이랍니다! 🎉"),
    ("p", "스파돈까스 곱빼기랑 쫄면을 시켰는데, 둘이 먹기에도 양이 정말 넉넉했죠. 😋"),
    ("q", "김희라 왕돈까스 / 스파돈까스 곱빼기 16,000원 · 쫄면 9,000원"),

    ("hq", "📍 화곡동 맛집 김희라 왕돈까스 / 매장 정보 · 영업시간 · 주차"),
    ("img", ["0806", "0804"]),
    ("p", "이날은 비가 내리는 저녁이었어요. ☔"),
    ("p", "건물 옆에 노란 바탕으로 [[B:'주차장 김희라 돈까스']]라고 적힌 간판이 크게 보인답니다."),
    ("p", "그 아래에는 옆 설농탕집 간판도 같이 달려 있더라고요."),
    ("p", "간판 안쪽 주차장에 차들이 나란히 서 있어서 차 가져가기 편했어요. 🚗"),
    ("p", "바닥에도 흰 글씨로 '주차'라고 큼직하게 적혀 있답니다."),
    ("info", ["📌 매장 정보", "🏠 상호: 김희라 한국식왕돈까스", "🗺 주소: 서울 강서구 강서로 201, 1층 (화곡동)",
              "🚇 위치: 화곡역과 우장산역 사이 큰길가", "⏰ 영업: 매일 11:00~21:00 (라스트오더 20:45)",
              "☕ 브레이크: 평일 15:30~16:30 / 주말 없음", "🚗 주차: 가게 앞·건물 옆 주차장",
              "📅 방문: 12/7(월) 저녁 7시 40분쯤"]),
    ("p", "화곡역과 우장산역 사이 강서로 큰길가에 있어서 찾기 쉬워요. 🗺"),
    ("p", "우장산역 맛집을 찾으셨다면 여기도 가까운 편이랍니다."),
    ("p", "평일에는 오후 3시 반부터 한 시간 쉬니까 늦은 점심이라면 시간 꼭 확인하세요! ⏰"),
    ("p", "저희가 간 월요일 저녁엔 자리가 [[B:여유]] 있어서 바로 앉았답니다. 🙌"),

    ("hq", "🏅 30주년 화곡역 돈까스 집 / Since 1996"),
    ("img", ["0768"]),
    ("p", "벽에는 '30주년 감사 인사' 현수막이 커다랗게 걸려 있어요. 🎊"),
    ("p", "1996년 첫 문을 연 뒤로 한결같이 찾아 준 손님들께 감사하다는 글이 적혀 있었죠."),
    ("p", "앞으로도 처음 그 마음 그대로 변함없는 맛으로 찾아오겠다는 인사도 있더라고요."),
    ("p", "현수막 한쪽에는 'SINCE 1996' 문구와 가게 사진도 들어가 있죠. 📸"),
    ("p", "화곡역 돈까스 집 중에서도 오래된 곳이랍니다."),
    ("img", ["0766", "0767"]),
    ("p", "매장은 생각보다 [[B:정말 넓어요]]! 🪑"),
    ("p", "나무 무늬 테이블이 쭉 놓여 있어요."),
    ("p", "벽 쪽으로는 길게 소파 자리도 있답니다."),
    ("p", "테이블마다 작은 키오스크랑 핫소스, 수저통이 하나씩 놓여 있어요."),
    ("p", "주방 위쪽 전광판에도 메뉴와 가격이 한눈에 보이게 떠 있더라고요. 📺"),
    ("p", "가족끼리 와도 넉넉하게 앉을 수 있는 크기라 강서구 왕돈까스 집 중에서도 편한 곳이에요."),

    ("hq", "📋 김희라 왕돈까스 메뉴 & 가격 / 테이블 키오스크 주문"),
    ("p", "주문은 테이블마다 있는 [[B:키오스크]]로 한답니다! 📱"),
    ("p", "왼쪽에서 돈까스, 카레라이스, 면류, 추가, 음료·주류, 무료추가 순서로 고르면 돼요."),
    ("p", "메뉴마다 '상품설명' 버튼이 있어서 사진을 크게 보고 고를 수 있답니다."),
    ("p", "화면 아래에는 직원호출 버튼도 있어서 필요한 게 있으면 바로 부를 수 있어요. 🙋"),
    ("img", ["0769", "0770", "0771"]),
    ("menu", "🍖 [[y:돈까스]]", ["왕돈까스: 12,000원", "생선까스: 13,000원 / 새우까스: 12,000원", "함박스텍: 12,000원 / 정식: 14,000원",
                             "치즈돈까스: 15,000원", "돈까스곱빼기: 16,000원", "스파게티: 12,000원",
                             "스파돈까스: 13,000원 / 스파생선까스: 13,000원", "스파치즈까스: 16,000원",
                             ("[[p:스파돈까스곱빼기: 16,000원]]", {"b": 1})]),
    ("menu", "🍛 [[y:카레라이스]]", ["돈까스카레라이스: 13,000원", "치즈카레라이스: 16,000원"]),
    ("img", ["0772", "0773"]),
    ("menu", "🍜 [[y:면류]]", ["새우튀김우동: 10,000원 / 우동: 8,000원", "냉모밀: 9,000원 / 냉모밀곱빼기: 12,000원",
                            ("[[p:쫄면: 9,000원]]", {"b": 1}), "쫄면곱빼기: 12,000원", "얼큰우동: 9,000원 / 새우얼큰우동: 11,000원"]),
    ("img", ["0774", "0775", "0776"]),
    ("menu", "➕ [[y:추가·무료추가]]", ["새우튀김: 3,000원", "미니카레: 3,500원", "밥: 0원 (무료추가)"]),
    ("img", ["0777"]),
    ("p", "무료추가 칸에 [[B:밥 0원]]이 있어서 모자라면 더 받을 수 있어요. 🍚"),
    ("p", "곱빼기 메뉴가 따로 있는 것도 반갑더라고요."),
    ("p", "저희는 스파돈까스곱빼기랑 쫄면을 골라서 [[B:25,000원]]이 나왔어요. 🧾"),
    ("p", "둘이 나누면 1인 12,500원 꼴이랍니다."),
    ("p", "키오스크 화면 위쪽에는 테이블 번호도 떠 있더라고요."),

    ("hq", "🥣 수프 & 기본 반찬 / 옛날 경양식 그대로"),
    ("img", ["0778"]),
    ("p", "먼저 크림수프가 나와요! 🥄"),
    ("p", "위에 후추가 솔솔 뿌려져 있는데, 한 입 먹자마자 [[B:옛날 맛]] 그대로였죠."),
    ("p", "✨경양식 돈까스는 역시 수프부터✨"),
    ("img", ["0780", "0781", "0782"]),
    ("p", "반찬은 깍두기, 풋고추, 쌈장이 나온답니다. 🌶"),
    ("p", "고추랑 쌈장, 깍두기까지 반찬이 다 좋았어요."),
    ("p", "특히 깍두기는 진짜 맛있었답니다."),
    ("img", ["0783", "0803"]),
    ("p", "파를 송송 띄운 맑은 국물도 작은 그릇에 같이 나와요. 🍵"),
    ("p", "테이블에는 핫소스랑 양념 통이 놓여 있어서 취향대로 뿌려 먹으면 된답니다."),

    ("hq", "😋 김희라 왕돈까스 스파돈까스 곱빼기 / 쫄면 솔직 후기"),
    ("p", "오늘 주문한 메뉴는 [[p:스파돈까스 곱빼기, 쫄면]]이에요!", {"b": 1}),
    ("img", ["0784"]),
    ("p", "두 접시가 나오니 테이블이 꽉 찼어요. 🍽"),

    ("h", "1. 스파돈까스 곱빼기 (16,000원)"),
    ("img", ["0787", "0788"]),
    ("p", "김희라 왕돈까스 스파돈까스 곱빼기는 접시부터 엄청 크더라고요! 😲"),
    ("p", "돈까스 두 장에 밥, 양배추 샐러드, 마카로니 샐러드, 단무지까지 한 접시에 담겨 나와요."),
    ("p", "돈까스 아래에는 스파게티가 깔려 있고 소스가 듬뿍 덮여 있답니다."),
    ("p", "양배추 샐러드 위에는 분홍빛 드레싱이 올라가 있고 마카로니 샐러드도 수북해요. 🥗"),
    ("img", ["0790.gif"]),
    ("p", "🍅 소스: [[r:새콤달콤해요]]!", {"b": 1}),
    ("p", "달달하면서 새콤한, 딱 옛날 돈까스 소스 맛이었어요."),
    ("img", ["0785", "0786"]),
    ("p", "🍝 스파게티: [[r:소스랑 찰떡]]!", {"b": 1}),
    ("p", "소스가 면에 잘 묻어서 스파게티랑 정말 잘 어울리더라고요."),
    ("p", "사진처럼 돈까스 한 조각에 스파게티를 같이 집어 먹었답니다. 😆"),
    ("img", ["0796"]),
    ("p", "🍽 양: [[r:곱빼기라 엄청 많아요]]!", {"b": 1}),
    ("p", "곱빼기라 그런지 둘이 같이 먹어도 배가 불렀죠."),
    ("p", "배고픈 날 김희라 왕돈까스 스파돈까스 곱빼기 하나면 든든하겠더라고요. 💪"),

    ("h", "2. 쫄면 (9,000원)"),
    ("img", ["0792", "0793"]),
    ("p", "쫄면은 [[B:채소가 듬뿍]] 올라가서 나와요! 🥗"),
    ("p", "채 썬 양배추 위로 새싹이 소복하게 올라가 있어요."),
    ("p", "삶은 달걀 반쪽에 옥수수 알갱이까지 들어가 있답니다. 🌽"),
    ("img", ["0794.gif"]),
    ("img", ["0795"]),
    ("p", "🌶 맛: [[r:새콤매콤해요]]!", {"b": 1}),
    ("p", "양념을 쓱쓱 비비니 빨간 면에 채소가 골고루 섞였어요."),
    ("p", "새콤매콤한 양념이 돈까스를 먹다가 한 입씩 먹기 딱 좋았죠."),
    ("p", "✨돈까스 한 입, 쫄면 한 입✨"),
    ("p", "돈까스랑 쫄면 궁합이 진짜 좋아서 둘이 같이 시키는 걸 추천드려요! 👍"),

    ("hq", "🍵 후식은 셀프 수정과 / 직접 떠 마시기"),
    ("img", ["0797"]),
    ("p", "식사 끝나고는 [[B:수정과]]를 셀프로 떠다 마실 수 있어요. 😊"),
    ("p", "통 앞에 '수정과 셀프입니다'라고 큼직하게 붙어 있답니다."),
    ("img", ["0799.gif"]),
    ("img", ["0802"]),
    ("p", "뚜껑을 열고 국자로 떠서 종이컵에 따르면 끝이에요."),
    ("p", "수정과가 정말 맛있어서 마무리까지 좋았답니다. 🥤"),

    ("hq", "💡 김희라 왕돈까스 꿀팁 / 가기 전에 알아 두기"),
    ("p", "1️⃣ 평일 15:30~16:30은 브레이크 타임이에요. 주말엔 쉬는 시간 없이 연답니다.\n"
          "2️⃣ 주문은 테이블 키오스크로 하고, 밥은 무료로 추가돼요.\n"
          "3️⃣ 곱빼기는 양이 정말 많아서 배고픈 날 고르세요.\n"
          "4️⃣ 건물 옆 노란 주차장 간판 쪽으로 들어가면 주차할 수 있어요.\n"
          "5️⃣ 후식 수정과는 셀프라 원하는 만큼 마실 수 있답니다."),

    ("hr",),
    ("hq", "✨ 김희라 왕돈까스 솔직 총평 / 좋았던 점"),
    ("p", "📌 좋았던 점", {"b": 1}),
    ("p", "[[bl:✔️ 새콤달콤 소스에 스파게티까지 잘 어울리는 스파돈까스]]\n[[bl:✔️ 엄청 많은 곱빼기 양, 밥 무료추가]]\n"
          "[[bl:✔️ 새콤매콤 채소 듬뿍 쫄면, 돈까스랑 궁합 최고]]\n[[bl:✔️ 옛날 크림수프, 깍두기·고추·쌈장, 셀프 수정과]]\n"
          "[[bl:✔️ 넓은 매장, 편한 주차]]"),
    ("p", "📌 아쉬운 점", {"b": 1}),
    ("p", "[[o:💦 딱히 없었어요. 평일 브레이크 타임만 미리 확인하고 가세요.]]"),
    ("p", "📌 재방문 의사 및 총평: 🙆‍♀️🙆‍♀️🙆‍♀️🙆‍♀️🙆‍♀️", {"b": 1}),
    ("p", "30년 옛날 돈까스 맛, 딱 그 말이 어울리는 집이었어요."),
    ("p", "화곡동 맛집 찾으신다면 스파돈까스에 쫄면 꼭 같이 드셔 보세요!"),
    ("p", "저는 무조건 또 갈 거랍니다. 🙌"),
    ("p", "이상 화곡동 김희라 왕돈까스 다녀온 은똥잉의 솔직후기였습니다! 🤍"),
]

TAGS = "#화곡동맛집 #김희라왕돈까스 #김희라한국식왕돈까스 #화곡역돈까스 #강서구왕돈까스 #우장산역맛집 #화곡역맛집 #강서구맛집 #스파돈까스 #왕돈까스 #경양식돈까스 #옛날돈까스 #돈까스맛집 #쫄면 #화곡동돈까스 #노포맛집 #주차가능맛집"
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
