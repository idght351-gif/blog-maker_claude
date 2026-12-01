"""아웃백 공항점(마곡 지엠지타워 3층) (9번 폴더, 11/28 토 13:28, 남편과 주말 점심). 내돈내산(영수증 리뷰 5점 등록함). 템플릿 T4.
사진 자르지 않음, 장소 지도 없음."""
import base64, html, io, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "drafts"
COLORS = {"r": "#f12f22", "p": "#f02c8c", "g": "#00a350", "bl": "#0076c8", "o": "#ff9c23"}
ALIGN = "left"
LINE = 22
PHOTOS = ROOT / "photos" / "outback" / "blur"
RESEARCH_DIR = str(ROOT / "data" / "research" / "outback")
CROP, NOCROP, ROTATE = {}, set(), {}
NDS_QUERY = ""
CATEGORY = "먹보여행"
NO_PLACE = True
TEMPLATE_ID = "T4"
TARGET_CHARS = 2700
STORE = "아웃백"
MENU_KW = "베이비백립"
THUMB_FILE = "drafts/thumbs/final/아웃백_썸네일.jpg"
NOCROP = set()
MEMO = {"동행": "남편과, 주말 점심 외식", "립": "소스가 달달·짭조름, 구운 고구마가 맛있음", "투움바": "살짝 매콤해서 안 느끼함",
        "사이드": "오지치즈 후라이즈 치즈 듬뿍, 치킨핑거 샐러드 바삭", "매장": "바로 입장", "가격": "런치라 음료·샐러드 포함이라 좋음",
        "아쉬움": "없음", "재방문": "립 생각나면 또"}
MAIN_KW = "마곡 맛집"
SUB_KWS = ["아웃백 공항점", "아웃백 런치", "마곡 지엠지타워"]

TITLE = "[마곡 맛집 아웃백 공항점] 베이비백립 런치 50,900원, 주차 1시간 30분 무료"

B = [
    ("img", ["THUMB"]),
    ("p", "주말 점심, 남편이랑 오랜만에 외식하러 마곡 맛집 아웃백 공항점에 다녀왔어요. 🍖"),
    ("p", "마곡 지엠지타워 3층에 있는 [[r:아웃백]]이랍니다."),
    ("p", "이날은 립이 너무 당겨서 아웃백 베이비백립을 고민 없이 골랐죠! 😋"),
    ("img", ["0419"]),

    ("hl", "📍 마곡 맛집 아웃백 공항점 위치·주차"),
    ("img", ["0395"]),
    ("p", "영수증에는 매장 이름이 '아웃백 n공항점'으로 찍혀 있더라고요. 🧾"),
    ("p", "김포공항 롯데몰점이 아니라 마곡 지엠지타워 3층이라 헷갈리지 마세요! 📌"),
    ("img", ["0397"]),
    ("p", "🏠 상호: 아웃백 공항점 (영수증 표기 n공항점)", {"b": 1}),
    ("p", "🗺 주소: 서울 강서구 마곡중앙6로 16, 마곡지엠지타워 3층 (영수증 기준)", {"b": 1}),
    ("p", "🚗 주차: GMG타워 주차장 1시간 30분 무료 (매장 안내문)", {"b": 1}),
    ("p", "⏳ 웨이팅: 입구 태블릿에 등록 (매장 안내문)", {"b": 1}),
    ("p", "🍽 런치: 오후 4시까지 (매장 안내문)", {"b": 1}),
    ("p", "11/28(토) 오후 1시 반 방문 기준이에요."),
    ("p", "저희는 [[B:기다림 없이 바로 입장]]했답니다! 🙌"),
    ("p", "안내문을 보니 5명 이상 일행은 대기가 1시간 넘게 길어질 수 있다고 적혀 있더라고요. 😮"),
    ("p", "여럿이 가신다면 입구 태블릿에 웨이팅부터 걸어 두세요. 주차는 GMG타워 주차장을 쓰면 1시간 30분까지 무료라 차로 오셔도 부담이 적어요. 🚗"),
    ("img", ["0394", "0396"]),
    ("p", "입구에는 '아웃백 런치타임은 오후 4시까지'라는 안내가 큼직하게 붙어 있어요. ⏰"),
    ("p", "T 멤버십 고객 대상 T day(12/2) 25% 할인·적립 포스터도 있었답니다. 💳"),

    ("hl", "🪑 넓은 부스석 매장"),
    ("img", ["0398", "0399"]),
    ("img", ["0400f"]),
    ("p", "안은 아웃백 특유의 나무 칸막이 부스석이 쭉 이어져 있죠. 🪵"),
    ("p", "주말 점심이라 가족 단위 손님이 정말 많았어요."),
    ("p", "칸막이가 있어서 옆 테이블이 크게 신경 쓰이진 않았답니다. 👨‍👩‍👧"),

    ("hl", "💵 아웃백 런치 메뉴 & 가격"),
    ("img", ["0401", "0402"]),
    ("img", ["0403"]),
    ("p", "메뉴판 맨 위에 '부시맨 브레드부터 수프, 에이드 그리고 커피까지'라고 적혀 있어요. 📖"),
    ("p", "아웃백 런치는 메인 하나에 스타터·음료·커피가 같이 나오는 풀코스랍니다. ☕"),
    ("p", "식사 뒤에는 커피나 녹차 한 잔으로 마무리하는 구성이라 따로 카페 갈 필요가 없겠더라고요."),
    ("menu", "🍖 [[y:베이비 백 립]] (스타터+음료+커피)", [("[[p:베이비 백 립 500g: 50,900원]] (사이드 오지 칩 1개)", {"b": 1}), "씨즐링 크라운 베이비 백 립 400g: 52,900원"]),
    ("menu", "🍝 [[y:라이스 & 파스타]] (스타터+음료+커피)", [("[[p:스파이시 투움바 파스타: 27,900원]]", {"b": 1}), "투움바 파스타: 27,900원", "마라 투움바 파스타: 28,900원", "트러플 머쉬룸 투움바: 29,900원", "랍스터 & 쉬림프 감바스 파스타: 40,900원"]),
    ("menu", "🥗 [[y:샐러드]] (스타터+음료+커피)", ["그릴드 치킨 시저 샐러드: 23,900원", "치킨 텐더 샐러드: 23,900원"]),
    ("menu", "🥩 [[y:스테이크]]", ["짐볼바 스테이크: 38,900원", "페퍼콘 스트립로인: 48,900원", "갈릭 립아이: 50,900원", "트러플 크림 안심 스테이크: 68,000원"]),
    ("p", "메뉴판 아래에는 2천 원을 더 내면 에이드를 하우스 와인이나 생맥주로 바꿀 수 있다고 적혀 있어요. 🍷"),
    ("p", "3천 원을 더 내면 과일 블렌디드로도 바꿀 수 있대요."),
    ("p", "스테이크는 스타터·음료에 사이드 두 가지나 프리미엄 사이드 하나를 고르는 구성이더라고요."),
    ("p", "씨즐링 크라운 베이비 백 립은 왕관 모양으로 세운 립을 뜨거운 철판에 올려 주는 메뉴로 소개돼 있었어요."),
    ("p", "마라 투움바 파스타는 마라 강도를 1단계부터 3단계까지 고를 수 있다고 적혀 있었고요."),
    ("p", "랍스터 & 쉬림프 감바스 파스타에는 NEW 표시가 붙어 있었답니다."),
    ("p", "베이비 백 립은 '부드러운 돼지 등갈비에 특제 소스를 발라 구운 바비큐'라고 소개돼 있답니다."),

    ("hl", "😋 오늘 주문한 메뉴 솔직 후기"),
    ("p", "오늘 주문한 메뉴는 [[p:베이비 백 립, 스파이시 투움바 파스타, 오지치즈 후라이즈]]예요!", {"b": 1}),
    ("p", "음료는 런치에 포함된 오렌지 에이드랑 자몽 에이드로 골랐답니다. 🍹 에이드가 따로 돈이 안 드니 완전 든든하죠."),
    ("img", ["0412", "0415"]),

    ("h", "1. 부시맨 브레드 & 수프"),
    ("img", ["0404", "0405"]),
    ("img", ["0406"]),
    ("p", "자리에 앉으면 부시맨 브레드가 먼저 나오죠. 🍞"),
    ("p", "따뜻한 빵에 버터를 듬뿍 발라 먹는 그 맛이죠! 🧈"),
    ("img", ["0407", "0416"]),
    ("p", "런치 스타터로 나온 양송이 수프도 같이 먹었답니다. 🥣"),
    ("p", "건더기 양송이가 숟가락에 가득 올라오더라고요."),
    ("p", "빵이랑 수프만 먹어도 벌써 배가 반쯤 찬 느낌이었죠."),

    ("h", "2. 치킨핑거 샐러드"),
    ("img", ["0408", "0417"]),
    ("img", ["0411.gif"]),
    ("p", "스타터 샐러드는 허니머스타드 드레싱으로 고르고 치킨핑거를 추가했어요. 🥗"),
    ("p", "메뉴판을 보니 드레싱은 허니머스타드, 블루치즈, 레몬 딜 비네거렛, 랜치 중에 고를 수 있더라고요."),
    ("p", "영수증을 보니 허니머스타드 샐러드 1,400원, 치킨핑거 1개 2,900원이 더해졌더라고요."),
    ("p", "🍗 식감: 치킨핑거가 [[r:바삭]]해서 샐러드랑 먹기 딱 좋았어요!", {"b": 1}),

    ("h", "3. 오지치즈 후라이즈 (쿠폰으로 무료)"),
    ("img", ["0409", "0410"]),
    ("img", ["0413"]),
    ("p", "아웃백 멤버십 쿠폰으로 10,900원짜리 오지치즈 후라이즈를 무료로 받았어요! 🎁"),
    ("p", "🧀 토핑: [[B:치즈가 듬뿍]] 올라가 있어서 포크로 집을 때마다 쭉 따라와요.", {"b": 1}),
    ("p", "쿠폰 있으시면 꼭 챙겨 가세요. 진짜 이득이에요! 😆"),
    ("p", "영수증에는 쿠폰 이름이 '2026 멤버십 부메랑 오지치즈 후라이즈'로 찍혀 있었어요."),

    ("h", "4. 스파이시 투움바 파스타 (27,900원)"),
    ("img", ["0418", "0424"]),
    ("img", ["0422.gif"]),
    ("p", "아웃백 대표 투움바 소스에 매운맛을 더한 파스타랍니다. 🌶"),
    ("p", "🍝 맛: 살짝 매콤해서 크림 파스타인데도 느끼하지 않아요.", {"b": 1}),
    ("p", "크림 파스타가 느끼해서 망설이셨다면 스파이시 투움바를 골라 보세요! 👍"),

    ("h", "5. 베이비 백 립 500g (50,900원)"),
    ("img", ["0420", "0421"]),
    ("img", ["0423.gif"]),
    ("p", "오늘의 메인, 아웃백 베이비백립이에요! 🍖"),
    ("p", "🍯 소스: [[r:달달하고 짭조름한]] 바비큐 소스가 립에 듬뿍 발려 있어요.", {"b": 1}),
    ("p", "🍠 곁들이: 같이 나온 구운 고구마가 진짜 맛있었어요.", {"b": 1}),
    ("img", ["0425"]),
    ("p", "립 생각날 때는 역시 아웃백 베이비백립이죠. 😆"),
    ("p", "500g이라 둘이 파스타랑 나눠 먹기에 넉넉했답니다."),
    ("p", "립 옆에는 사이드로 오지 칩도 같이 나와서 접시가 꽉 차 보였어요."),

    ("p", "💳 합계는 94,000원이었는데 KT 멤버십 할인과 쿠폰으로 23,365원을 빼서 [[B:70,635원]]을 냈어요."),
    ("p", "영수증을 보면 KT 멤버십으로 12,465원, 멤버십 쿠폰으로 10,900원이 빠졌더라고요."),
    ("p", "둘이 나누면 1인 약 35,300원이죠."),
    ("p", "런치라 음료랑 스타터까지 포함돼서 정말 좋았답니다! 😊"),

    ("hr",),
    ("hl", "📋 아웃백 공항점 솔직 총평"),
    ("p", "- 좋았던 점", {"b": 1}),
    ("p", "[[bl:✔️ 달달·짭조름한 소스의 베이비 백 립 500g과 맛있는 구운 고구마]]\n[[bl:✔️ 살짝 매콤해서 안 느끼한 스파이시 투움바 파스타]]\n[[bl:✔️ 치즈 듬뿍 오지치즈 후라이즈, 바삭한 치킨핑거 샐러드]]\n[[bl:✔️ 런치라 스타터·음료·커피 포함, GMG타워 주차 1시간 30분 무료]]"),
    ("p", "- 아쉬웠던 점", {"b": 1}),
    ("p", "[[o:💦 딱히 없었어요. 런치는 오후 4시까지라 시간만 맞춰 가세요.]]"),
    ("p", "📌 재방문 의사 및 총평: 🙆‍♀️🙆‍♀️🙆‍♀️🙆‍♀️", {"b": 1}),
    ("p", "스타터·음료·커피까지 챙겨 주는 런치라 주말 점심 외식으로 딱이었어요."),
    ("p", "립 생각나면 또 갈 거예요!"),
    ("p", "주말 점심 마곡 맛집 찾으신다면 아웃백 공항점 런치 꼭 드셔 보세요 🫶"),
]

TAGS = "#마곡맛집 #아웃백 #아웃백공항점 #아웃백런치 #마곡지엠지타워 #아웃백베이비백립 #스파이시투움바파스타 #오지치즈후라이즈 #마곡패밀리레스토랑 #마곡점심 #강서구맛집 #마곡아웃백 #베이비백립 #투움바파스타 #주말외식"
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
