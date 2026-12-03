"""도미노피자 발산점 포장 (4번 폴더, 12/1 화 17:12, 남편과). 제품 리뷰. KT 달달혜택 50%. 템플릿 T6.
사진 자르지 않음, 장소 지도 없음."""
import base64, html, io, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "drafts"
COLORS = {"r": "#f12f22", "p": "#f02c8c", "g": "#00a350", "bl": "#0076c8", "o": "#ff9c23"}
ALIGN = "left"
LINE = 22
PHOTOS = ROOT / "photos" / "domino" / "blur"
RESEARCH_DIR = str(ROOT / "data" / "research" / "domino")
CROP, NOCROP, ROTATE = {}, set(), {}
NDS_QUERY = ""
CATEGORY = "제품리뷰"
NO_PLACE = True
TEMPLATE_ID = "T6"
TARGET_CHARS = 2600
STORE = "도미노"
MENU_KW = "블랙타이거 슈림프"
THUMB_FILE = "drafts/thumbs/final/도미노_썸네일.jpg"
NOCROP = set()
MEMO = {"동행": "남편과", "계기": "KT 50% 할인이라서", "맛": "새우가 크고 탱글탱글, 여러 토핑이 푸짐", "매운맛": "거의 안 매움",
        "추가 토핑": "그릴드비프 추가 추천, 불맛 미침", "가격": "할인가로는 가성비 최고", "포장": "앱 주문·할인 적용 쉬움", "재주문": "할인 기간에 또 시킬 듯"}
MAIN_KW = "도미노피자"
SUB_KWS = ["KT 달달혜택", "도미노피자 발산점", "도미노 포장 할인"]

TITLE = "[도미노피자 포장 블랙타이거 슈림프] KT 달달혜택 50% 22,350원, 토핑 팁"

B = [
    ("img", ["THUMB"]),
    ("p", "도미노피자가 KT 달달혜택으로 포장 50% 할인을 한다길래 바로 주문했어요! 🍕"),
    ("p", "남편이랑 함께 고른 메뉴는 [[r:도미노 블랙타이거 슈림프]] L 사이즈랍니다."),
    ("p", "토핑까지 추가했는데도 결제 금액은 [[B:22,350원]]이었죠! 😆"),
    ("img", ["0596"]),

    ("hb", "📌 KT 달달혜택, 도미노 포장 50%"),
    ("img", ["0581"]),
    ("p", "매장 유리창에 KT 멤버십 달달혜택 포스터가 큼직하게 붙어 있었어요. 👀"),
    ("p", "기간은 2026년 12월 1일(화)부터 12월 31일(목)까지랍니다."),
    ("p", "포스터 맨 위에 '평일, 주말 원하는 날 언제나'라고 적혀 있어서 요일 상관없이 쓸 수 있다는 게 엄청 좋더라고요! 🗓"),
    ("p", "온라인으로 주문하고 매장에 가서 포장해 오면 50% 할인이죠. 🛍"),
    ("p", "포스터 아래 작은 글씨를 보면 최소 주문 25,000원 이상, 최대 22,500원까지 할인이라고 적혀 있더라고요."),
    ("p", "그래서 토핑을 조금 추가해서 4만 원대로 맞추면 할인을 거의 꽉 채워 받을 수 있어요. 💡"),
    ("img", ["0592c"]),
    ("p", "도미노 앱에서 결제할 때 통신사 제휴 할인 목록에서 'KT 달.달.혜택(방문포장 50% 할인)'을 고르면 돼요. 📱"),
    ("p", "앱으로 주문하고 할인 적용하는 게 정말 쉬웠답니다!"),
    ("p", "순서는 포장 주문 → 매장 고르기 → 피자·도우·토핑 고르기 → 할인 고르기 → 결제예요."),
    ("p", "저희는 네이버페이로 미리 결제하고 매장에서는 받기만 했어요. 💳"),
    ("p", "같은 화면에 도미노스데이 포장 40% 할인도 떠 있었는데, KT 50%가 더 커서 이걸로 골랐어요."),
    ("p", "할인은 하나만 고를 수 있으니 금액을 비교해 보고 큰 쪽을 고르세요! ✅"),

    ("hb", "📍 도미노피자 발산점 포장"),
    ("img", ["0580"]),
    ("p", "저희는 도미노피자 발산점에서 포장했답니다. 🏪"),
    ("img", ["0584c"]),
    ("p", "🏠 매장: 도미노피자 발산점", {"b": 1}),
    ("p", "🗺 주소: 서울 강서구 강서로 211, 1층 (앱 기준)", {"b": 1}),
    ("p", "⏱ 포장: 앱에 '15분 소요'로 나와요", {"b": 1}),
    ("p", "12/1(화) 저녁 5시쯤 주문해서 찾아왔답니다."),
    ("img", ["0593", "0594"]),
    ("p", "하얀 도미노 봉투에 피자 박스가 담겨 나왔죠. 🛍"),
    ("p", "박스 겉면에는 광고 모델 사진이 크게 들어가 있더라고요."),

    ("hb", "🦐 도미노피자 블랙타이거 슈림프 메뉴 & 옵션"),
    ("img", ["0585c"]),
    ("p", "앱 피자 목록에서 블랙타이거 슈림프에는 빨간 '시그니처' 딱지가 붙어 있어요. 🏷"),
    ("p", "가격은 L 38,400원부터, M 31,000원부터죠."),
    ("p", "옆에 있는 LA 치즈폴레 스테이크, 랍스터 슈림프, 와일드 와일드 웨스트 스테이크는 L 35,400원부터, M 29,000원부터더라고요."),
    ("p", "새우 피자 중에서는 블랙타이거 슈림프가 조금 더 비싼 편이죠."),
    ("img", ["0588c"]),
    ("p", "앱 메뉴 설명에는 '바다와 육지의 대왕이 하나로'라고 적혀 있더라고요. 🌊"),
    ("p", "망고하바네로 소스를 써서 어린이나 매운맛에 민감한 분은 맵게 느낄 수 있다는 안내도 있었죠. 🌶"),
    ("p", "주문할 때는 도우랑 엣지, 추가 토핑을 하나씩 고르게 되죠. 🧀"),
    ("menu", "🍕 [[y:도우·엣지 옵션]]", ["오리지널 도우 / 나폴리 도우: 추가 금액 없음", "오리지널·나폴리 하이 프로틴 도우: +3,000원", "더블 씬 크러스트 도우: +2,000원", "트리플 치즈 버스트 엣지: +5,000원"]),
    ("p", "저희는 나폴리 도우로 골랐답니다. 🍕 주문 내역에 '(나)'라고 찍힌 게 나폴리 도우랍니다."),
    ("p", "추가 토핑 칸에는 '블랙타이거 슈림프에 잘 어울리는 추천 토핑 TOP3'가 따로 나와요. 파인애플 40g은 500원, 도미노치즈 100g은 3,300원이었어요."),
    ("img", ["0587c"]),
    ("p", "알레르기 정보도 앱에서 바로 볼 수 있답니다. 📋"),
    ("p", "블랙타이거 슈림프에는 달걀, 우유, 대두, 밀, 새우, 쇠고기, 조개류(굴)가 들어간다고 적혀 있답니다."),
    ("p", "새우 알레르기가 있는 분은 진짜 꼭 확인하고 주문하세요! ⚠️"),
    ("img", ["0582c"]),
    ("menu", "🧾 [[y:오늘 주문 내역]]", [("[[p:블랙타이거 슈림프 L: 38,400원]]", {"b": 1}), "+ 그릴드비프(직화 스테이크) 35g: 3,000원", "+ 도미노치즈 100g: 3,300원", "갈릭디핑소스·핫소스·우리피클: 기본 제공", "주문 금액 44,700원 → KT 50% 할인 -22,350원", ("[[p:결제 금액: 22,350원]]", {"b": 1})]),
    ("p", "토핑까지 다 넣은 L 사이즈가 2만 원대 초반이라니 진짜 놀랐어요! 😲"),
    ("p", "사이드 특가로는 콘샐러드 콤보 3,900원, 파스타 콤보·핫윙 콤보가 각 9,800원으로 나와 있었어요. 🍗"),
    ("p", "음료는 코카콜라 1.25L가 2,500원, 510ml가 1,800원이었죠."),
    ("p", "저희는 피자만 먹을 거라 사이드나 음료는 따로 담지 않았답니다."),

    ("hb", "😋 도미노 블랙타이거 슈림프 솔직 후기"),
    ("p", "오늘 주문한 메뉴는 [[p:블랙타이거 슈림프 L + 그릴드비프·도미노치즈 추가]]예요!", {"b": 1}),
    ("img", ["0597", "0599"]),
    ("img", ["0595.gif"]),
    ("p", "박스를 열자마자 새우가 피자 위에 쭉 올라가 있더라고요. 🦐"),
    ("p", "L 사이즈라 박스를 열면 식탁이 꽉 차는 느낌이었어요! 😍"),
    ("p", "치즈를 추가해서 그런지 새우 사이사이로 노란 치즈가 가득 덮여 있었죠."),
    ("p", "🦐 새우: [[r:크고 탱글탱글]]해요.", {"b": 1}),
    ("p", "🍕 토핑: 새우, 고기, 채소까지 여러 토핑이 푸짐하게 올라가 있어요.", {"b": 1}),
    ("p", "🌶 매운맛: 망고하바네로 소스라 걱정했는데 저희는 거의 안 매웠어요.", {"b": 1}),
    ("img", ["0601", "0602"]),
    ("img", ["0598.gif"]),
    ("p", "🔥 그릴드비프: 추가한 직화 스테이크 토핑은 [[r:불맛이 미쳤어요]]!", {"b": 1}),
    ("p", "3,000원 추가인데 이건 꼭 넣으시길 추천해요. 👍"),
    ("p", "도미노 블랙타이거 슈림프를 시키신다면 그릴드비프 추가는 완전 필수랍니다!"),
    ("img", ["0603"]),
    ("p", "새우 한 마리가 통째로 올라간 조각이 많아서 먹는 재미가 엄청 있었답니다. 😋"),
    ("img", ["0600"]),
    ("p", "기본으로 오는 우리피클이랑 갈릭디핑소스, 핫소스도 같이 챙겨 줘요. 🥒"),
    ("p", "피클은 초록색 봉투에 담겨 왔답니다. 🥒"),
    ("p", "주문 내역을 보니 갈릭디핑소스도 L 사이즈로 들어 있더라고요! 🧄"),
    ("p", "핫소스도 기본으로 들어 있어서 매운 걸 좋아하면 뿌려 먹으면 된답니다."),
    ("p", "정가로는 4만 원대지만 할인가로 먹으니 [[B:가성비 최고]]였어요!"),

    ("hr",),
    ("hb", "📋 도미노피자 블랙타이거 슈림프 총평"),
    ("p", "📌 좋았던 점", {"b": 1}),
    ("p", "[[bl:✔️ 크고 탱글탱글한 새우, 푸짐한 토핑]]\n[[bl:✔️ 불맛 미친 그릴드비프 추가 토핑 3,000원]]\n[[bl:✔️ KT 달달혜택 50%로 44,700원 → 22,350원]]\n[[bl:✔️ 앱 주문·할인 적용이 쉬움]]"),
    ("p", "📌 아쉬운 점", {"b": 1}),
    ("p", "[[o:💦 망고하바네로 소스라 매운맛에 민감한 분이나 아이는 조금 매울 수 있다는 안내가 있어요. 저희는 거의 안 매웠어요.]]"),
    ("p", "📌 재방문 의사 및 총평: 🙆‍♀️🙆‍♀️🙆‍♀️🙆‍♀️", {"b": 1}),
    ("p", "할인가로 새우 피자를 푸짐하게 먹고 싶다면 이만한 게 없었어요."),
    ("p", "할인 기간에 또 시킬 듯해요!"),
    ("p", "12월 31일까지니까 KT 쓰시면 도미노 포장 할인 꼭 챙겨 보세요 🫶"),
]

TAGS = "#도미노피자 #블랙타이거슈림프 #도미노블랙타이거슈림프 #KT달달혜택 #도미노피자발산점 #도미노포장할인 #도미노50프로할인 #KT멤버십할인 #도미노피자추천 #새우피자 #그릴드비프 #피자포장 #강서구피자 #발산역피자 #도미노신메뉴"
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
