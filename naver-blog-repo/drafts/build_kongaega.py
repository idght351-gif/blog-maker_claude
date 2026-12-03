"""콩애가 (6번 폴더, 11/29 토 13:22, 남편과 주말 나들이). 콩애가 한상 2인. 템플릿 T1.
사진 자르지 않음, 장소 지도 없음."""
import base64, html, io, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "drafts"
COLORS = {"r": "#f12f22", "p": "#f02c8c", "g": "#00a350", "bl": "#0076c8", "o": "#ff9c23"}
ALIGN = "left"
LINE = 22
PHOTOS = ROOT / "photos" / "kongaega" / "blur"
RESEARCH_DIR = str(ROOT / "data" / "research" / "kongaega")
CROP, NOCROP, ROTATE = {}, set(), {}
NDS_QUERY = ""
CATEGORY = "먹보여행"
NO_PLACE = True
TEMPLATE_ID = "T1"
TARGET_CHARS = 2600
STORE = "콩애가"
MENU_KW = "한상"
THUMB_FILE = "drafts/thumbs/final/콩애가_썸네일.jpg"
NOCROP = set()
MEMO = {"동행": "남편과 주말 나들이", "최고": ["하얀순두부", "청국장"], "맛": "순두부가 부드럽고 고소함, 청국장 냄새 강하지 않고 구수함, 솥밥·누룽지가 좋음",
        "양": "둘이 먹기엔 양이 넉넉", "대기": "바로 입장", "재방문": "무조건 또, 부모님 모시고"}
MAIN_KW = "일산 맛집"
SUB_KWS = ["장항동 맛집", "일산 순두부", "일산 청국장"]

TITLE = "[일산 맛집 콩애가] 콩애가 한상 23,000원 순두부·청국장 구수, 브레이크타임 팁"

B = [
    ("img", ["THUMB"]),
    ("p", "안녕하세요 여러분, 은똥잉이에요! 🙋‍♀️"),
    ("p", "주말에 남편이랑 일산 나들이 갔다가 점심으로 일산 맛집 [[r:콩애가]]에 들렀어요. 🫘"),
    ("p", "순두부랑 청국장을 한 번에 먹고 싶어서 콩애가 한상 2인을 시켰답니다."),
    ("p", "점심 먹고 나서는 근처 카페까지 들르는 주말 나들이 코스였어요. ☕"),
    ("q", "콩애가 한상 / 하얀순두부·청국장·모두부·수육·전·솥밥 한 번에"),
    ("bubble", "미리보기"),
    ("img", ["0464", "0468", "0467", "0470"]),

    ("hq", "📍 일산 맛집 콩애가 / 위치·영업시간"),
    ("img", ["0480"]),
    ("p", "장항동 코오롱레이크폴리스 1층에 '청국장·순두부' 간판이 크게 걸려 있어요. 🏢"),
    ("p", "다른 분들 후기를 보니 일산 호수공원 맞은편 대로변이라 호수공원 나들이 코스로 들르기 좋대요. 🌳"),
    ("p", "주차는 레이크폴리스 건물 지하주차장을 쓰면 되고, 나갈 때 주차 등록은 꼭 하라는 후기가 많았어요. 🚗"),
    ("p", "장항동 맛집 찾으시는 분들은 주차 등록만 잊지 마세요!"),
    ("img", ["0478", "0479"]),
    ("p", "입구 기둥에는 청국장·얼큰순두부·하얀순두부 사진 배너가 붙어 있더라고요."),
    ("p", "배너 아래에 '모든 먹거리는 국내산으로 정성껏 만들고 있습니다'라고 적혀 있었죠."),
    ("p", "옆에는 SBS 투데이 청국장 편, KBS 생생정보 순두부찌개 1위, 맛있는 녀석들 방송 포스터도 있었어요. 📺"),
    ("p", "방송에 여러 번 나온 집이라 그런지 주말 점심에도 손님이 꾸준히 들어오더라고요. 콩 요리 전문점답게 메뉴판도 순두부·청국장·콩국수처럼 콩으로 만든 메뉴가 대부분이더라고요."),
    ("img", ["0476"]),
    ("p", "🏠 상호: 콩애가", {"b": 1}),
    ("p", "🗺 주소: 경기 고양시 일산동구 호수로 606, 코오롱레이크폴리스1 (영수증 기준)", {"b": 1}),
    ("p", "⏰ 영업: 11:00~20:50", {"b": 1}),
    ("p", "🍽 라스트오더: 점심 15:20 / 저녁 20:10", {"b": 1}),
    ("p", "☕ 브레이크타임: 16:00~17:00", {"b": 1}),
    ("p", "11/29(토) 오후 1시 20분쯤 방문 기준이에요."),
    ("p", "저희는 [[B:기다림 없이 바로 입장]]했답니다! 🙌"),
    ("p", "점심 라스트오더가 3시 20분이라 늦은 점심이면 시간을 꼭 확인하고 가세요. ⏰"),
    ("p", "4시부터 5시까지는 브레이크타임이라 그 사이엔 식사를 할 수 없답니다."),

    ("hq", "🏠 넓은 매장 / 테이블 태블릿 주문"),
    ("img", ["0443", "0444"]),
    ("img", ["0445", "0446f"]),
    ("p", "안은 원목 테이블이 쭉 놓인 넓은 식당이랍니다. 🪑"),
    ("p", "주말 점심이라 손님이 꽤 많았답니다. 👨‍👩‍👧"),
    ("img", ["0472"]),
    ("p", "한쪽에는 쌀 포대랑 연천 햇 서리태를 쌓아 두고 팔고 있더라고요. 🫘"),
    ("p", "서리태는 4kg에 35,000원이라고 적혀 있더라고요. 콩 요리 집답게 콩을 이렇게 쌓아 두니 믿음이 가죠! 😊"),
    ("img", ["0447", "0448"]),
    ("img", ["0449", "0450", "0451"]),
    ("p", "주문은 테이블에 있는 태블릿으로 한답니다. 📱"),
    ("p", "메뉴 사진이 같이 떠서 처음 가도 고르기 어렵지 않았어요."),
    ("p", "베스트 메뉴, 식사류, 사이드 메뉴, 음료·주류로 나뉘어 있어서 보기 편하더라고요."),

    ("hq", "📋 콩애가 메뉴 & 가격 / 차림표·원산지"),
    ("img", ["0473"]),
    ("menu", "🫘 [[y:식사]]", ["청국장·하얀순두부·얼큰순두부: 각 12,000원 (공깃밥 포함, 솥밥 변경 +2,000원)", "코다리 조림: 1인 16,000원 (2인 이상)", ("[[p:콩애가 한상: 1인 23,000원 (2인 이상)]]", {"b": 1})]),
    ("menu", "🍖 [[y:요리]]", ["돼지수육: 대 52,000원 / 중 42,000원", "두부김치: 15,000원", "모두부: 8,000원 / 메밀전: 11,000원"]),
    ("menu", "🍜 [[y:하절기 메뉴]] (자가제면)", ["메밀콩국수: 13,000원 / 양 많이 15,000원", "메밀비빔국수: 12,000원 / 양 많이 14,000원", "콩국: 8,000원 / 포장 1.5L 21,000원·0.9L 15,000원"]),
    ("p", "테이블 태블릿에는 공깃밥 1,000원, 돌솥밥 3,000원도 따로 있었어요. 🍚"),
    ("p", "콩애가 한상에는 하얀순두부, 청국장, 모두부, 돼지수육, 전, 솥밥이 다 나오죠. 🍚"),
    ("p", "순두부랑 청국장을 다 맛보고 싶어서 한상으로 골랐죠."),
    ("p", "혼자 가신다면 한상은 2인 이상이라 공깃밥이 포함된 순두부나 청국장 단품(12,000원)을 고르시면 돼요. 💡"),
    ("img", ["0474", "0477"]),
    ("p", "원산지 표시판을 보니 콩은 연천산, 쌀·배추는 국내산이랍니다. 🌾"),
    ("p", "고춧가루는 국내산과 중국산을 같이 쓴다고 적혀 있더라고요."),
    ("p", "벽에도 한상을 기본 밥상이라고 소개하는 큰 글씨가 걸려 있었어요. ✨"),

    ("hq", "😋 콩애가 한상 / 하나씩 솔직 후기"),
    ("p", "오늘 주문한 메뉴는 [[p:콩애가 한상 2인 (46,000원)]]이에요!", {"b": 1}),
    ("p", "둘이 먹기엔 양이 넉넉했어요! 😆"),
    ("p", "한상 2인분을 시키면 테이블이 금방 꽉 차더라고요."),
    ("h", "1. 기본 반찬"),
    ("img", ["0452", "0453"]),
    ("img", ["0454", "0455", "0456"]),
    ("img", ["0459", "0460"]),
    ("img", ["0461", "0462"]),
    ("p", "콩나물무침, 나물, 무생채, 김치에 젓갈까지 반찬이 여러 가지로 깔려 나오죠. 🥢"),
    ("p", "작은 접시에 조금씩 담겨 나와서 상이 정갈해 보였답니다."),
    ("p", "분홍빛 명란젓도 한 접시 나와서 밥반찬으로 진짜 딱이었어요! 😋"),

    ("h", "2. 하얀순두부"),
    ("img", ["0457", "0463"]),
    ("p", "하얀순두부는 하얀 그릇에 몽글몽글한 순두부가 가득 담겨 나온답니다. 🥣"),
    ("p", "옆에 빨간 양념장이 따로 나와서 입맛대로 넣어 먹을 수 있게 돼 있더라고요."),
    ("img", ["0464"]),
    ("p", "🤍 식감: 순두부가 [[r:부드럽고 고소해요]].", {"b": 1}),
    ("p", "제일 맛있었던 메뉴 중 하나랍니다! 😍"),
    ("p", "빨간 양념이 없는 하얀순두부라 맵지 않았답니다."),
    ("p", "일산 순두부 맛집 찾으시는 분들께 하얀순두부부터 추천하고 싶답니다. 부드러운 순두부를 좋아하시면 분명 만족하실 거예요."),

    ("h", "3. 청국장"),
    ("img", ["0468", "0469"]),
    ("p", "청국장은 검은 뚝배기에 보글보글 끓는 채로 나오죠. 🔥"),
    ("p", "두부랑 파가 듬뿍 들어 있어서 건더기가 엄청 많았답니다."),
    ("p", "🫘 맛: 청국장 냄새가 강하지 않고 [[r:구수해요]].", {"b": 1}),
    ("p", "청국장도 제일 맛있었던 메뉴죠! 👍"),
    ("p", "냄새 때문에 망설이셨던 분들도 부담 없이 드실 수 있을 것 같아요."),
    ("p", "일산 청국장 찾으신다면 여기 진짜 괜찮답니다."),

    ("h", "4. 모두부·돼지수육·전"),
    ("img", ["0458"]),
    ("img", ["0465.gif"]),
    ("img", ["0467", "0466"]),
    ("p", "모두부, 돼지수육, 전까지 한상에 같이 나와서 반찬처럼 곁들여 먹기 좋았죠. 🍖"),
    ("p", "모두부는 큼직하게 썰린 두부 두 덩이가 접시에 담겨 나왔답니다."),
    ("p", "수육은 얇게 썰어 접시에 펼쳐 나오고, 전은 동그랗게 부쳐서 네 조각으로 잘라 주더라고요."),

    ("h", "5. 솥밥 & 누룽지"),
    ("img", ["0470", "0471"]),
    ("img", ["0475"]),
    ("p", "🍚 밥: 솥밥이랑 누룽지가 정말 좋았어요.", {"b": 1}),
    ("p", "솥밥은 그릇에 덜어 먹고 남은 누룽지까지 먹었답니다. 😋"),
    ("p", "따끈한 밥에 순두부랑 청국장을 번갈아 떠서 먹으니 정말 든든했답니다!"),

    ("hr",),
    ("hq", "✨ 콩애가 솔직 총평 / 좋았던 점"),
    ("p", "📌 좋았던 점", {"b": 1}),
    ("p", "[[bl:✔️ 부드럽고 고소한 하얀순두부]]\n[[bl:✔️ 냄새가 강하지 않고 구수한 청국장]]\n[[bl:✔️ 솥밥·누룽지까지 나오는 콩애가 한상, 둘이 먹기 넉넉]]\n[[bl:✔️ 콩은 연천산, 기다림 없이 바로 입장]]"),
    ("p", "📌 아쉬운 점", {"b": 1}),
    ("p", "[[o:💦 한상은 2인 이상부터라 혼자서는 주문할 수 없어요. 브레이크타임(16~17시)도 확인하고 가세요.]]"),
    ("p", "📌 재방문 의사 및 총평: 🙆‍♀️🙆‍♀️🙆‍♀️🙆‍♀️🙆‍♀️", {"b": 1}),
    ("p", "순두부랑 청국장을 한 번에 맛보고 싶다면 콩애가 한상이 딱이에요."),
    ("p", "무조건 또, 다음엔 부모님 모시고 갈 거예요!"),
    ("p", "일산 맛집 찾으신다면 콩애가 꼭 들러 보세요 🫶"),
]

TAGS = "#일산맛집 #콩애가 #콩애가한상 #장항동맛집 #일산순두부 #일산청국장 #일산한식 #하얀순두부 #청국장맛집 #순두부맛집 #일산호수공원맛집 #킨텍스맛집 #일산솥밥 #고양맛집 #주말나들이"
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
