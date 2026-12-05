"""인하찹쌀순대 (3번 폴더, 12/5 금 점심, 남편과, 비 오는 날). 순대국1+따로국밥1 (영수증엔 순대국2+공깃밥). 템플릿 T3.
사진 자르지 않음, 장소 지도 없음."""
import base64, html, io, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "drafts"
COLORS = {"r": "#f12f22", "p": "#f02c8c", "g": "#00a350", "bl": "#0076c8", "o": "#ff9c23"}
ALIGN = "left"
LINE = 22
PHOTOS = ROOT / "photos" / "insun" / "blur"
RESEARCH_DIR = str(ROOT / "data" / "research" / "insun")
CROP, NOCROP, ROTATE = {}, set(), {}
NDS_QUERY = ""
CATEGORY = "먹보여행"
NO_PLACE = True
TEMPLATE_ID = "T3"
TARGET_CHARS = 2600
STORE = "인하찹쌀순대"
MENU_KW = "순대국"
THUMB_FILE = "drafts/thumbs/final/인하찹쌀순대_썸네일.jpg"
NOCROP = set()
MEMO = {"동행": "남편과", "계기": "비 오는 날 뜨끈한 국밥이 당겨서", "주문": "순대국 1, 따로국밥 1 (영수증엔 순대국 2 + 공깃밥 1로 찍힘, 합계 23,000원)",
        "순대국": "국물이 진하고 구수함", "따로국밥": "순대국이랑 비슷하게 맛있음", "반찬": "깍두기가 맛있음", "대기": "바로 입장",
        "양·가격": "양이 넉넉함, 가격 대비 만족", "재방문": "비 오는 날 또 올 듯"}
MAIN_KW = "송내 맛집"
SUB_KWS = ["부천 순대국", "송내동 국밥", "백년가게"]

TITLE = "[송내 맛집 인하찹쌀순대] 순대국 11,000원 40년 백년가게 국밥, 주차 팁"

B = [
    ("img", ["THUMB"]),
    ("p", "비 오는 날이면 왜 이렇게 뜨끈한 국밥이 당길까요? 🌧"),
    ("p", "남편이랑 점심으로 송내 맛집 [[r:인하찹쌀순대]]에 다녀왔답니다."),
    ("p", "1985년부터 이어 온 백년가게 순대국집이랍니다! 🍲"),
    ("img", ["132900"]),

    ("hq", "📍 송내 맛집 인하찹쌀순대 / 위치·주차·영업시간"),
    ("img", ["132447", "132451"]),
    ("img", ["132500"]),
    ("p", "2층짜리 오래된 건물에 '인하찹쌀순대' 간판이 큼직하게 걸려 있죠. 🏠"),
    ("p", "유리창에는 '찹쌀순대 국밥전문'이라는 글씨가 붙어 있답니다. 🪟"),
    ("p", "출입문 유리에는 대나무 무늬가 들어가 있어서 옛날 식당 느낌이 물씬 났어요."),
    ("p", "이날은 비가 와서 입구 옆에 우산들이 줄줄이 기대어 있었죠. ☔"),
    ("img", ["132414", "132415"]),
    ("img", ["132506"]),
    ("p", "가게 근처에 '주차장' 표지판이 세워진 주차 공간이 있답니다. 🚗"),
    ("p", "사진처럼 차 여러 대를 나란히 댈 수 있는 크기랍니다."),
    ("p", "가게 유리문에도 '인하순대 주차장' 화살표 안내가 붙어 있어서 따라가면 된답니다."),
    ("img", ["132509"]),
    ("p", "🏠 상호: 인하찹쌀순대", {"b": 1}),
    ("p", "🗺 주소: 경기 부천시 소사구 송내동 600-28 (영수증 기준)", {"b": 1}),
    ("p", "⏰ 영업: 아침 9:00 ~ 저녁 8:00 (매장 안내문)", {"b": 1}),
    ("p", "🚗 주차: 가게 전용 주차 공간 (표지판 안내)", {"b": 1}),
    ("p", "12/5(금) 오후 1시 반쯤 방문 기준이에요."),
    ("p", "저희는 [[B:기다림 없이 바로 입장]]했죠! 🙌"),
    ("p", "저녁 8시에 영업이 끝나니 저녁에 가실 땐 시간을 꼭 확인하세요. 아침 9시부터 문을 열어서 해장 국밥으로도 딱이에요. ⏰"),

    ("hq", "🏅 40년 전통 백년가게 / Since 1985"),
    ("img", ["135501"]),
    ("p", "벽에는 'Since 1985' 액자가 걸려 있더라고요. 📜"),
    ("p", "1985년 부천 어느 경찰서 앞에서 작은 가게를 처음 열었다는 이야기가 적혀 있더라고요. 📖"),
    ("p", "같은 자리에서 40년 동안 '인하찹쌀순대' 간판을 걸어 왔다고 해요."),
    ("p", "액자 속 옛날 가게 사진을 보니 지금 건물과 모양이 거의 같더라고요. 🏚"),
    ("p", "송내동 국밥집 중에서도 이렇게 오래된 곳은 흔치 않죠."),
    ("img", ["135506", "135625"]),
    ("img", ["135512"]),
    ("p", "중소벤처기업부에서 받은 [[B:백년가게 확인서]]도 액자로 걸려 있었답니다. 🏆"),
    ("p", "확인서에는 2023년 11월 20일에 백년가게로 선정됐다고 적혀 있었죠."),
    ("p", "백년가게는 오래 한자리를 지켜 온 가게를 나라에서 골라 확인해 주는 제도라 믿음이 가더라고요."),
    ("p", "입구에는 백년가게 간판과 국제 식품안전 교육 인증(ServSafe) 표지판도 붙어 있었어요. ✅"),
    ("p", "ServSafe 표지판에는 인증 기간이 2026년 7월부터 2031년 7월까지로 적혀 있었답니다."),

    ("hq", "🪑 방 좌석 매장 / 셀프 깍두기"),
    ("img", ["132616", "132626"]),
    ("p", "안쪽에는 신발 벗고 앉는 방 좌석이 있더라고요. 🧦"),
    ("p", "낮은 상이 줄지어 놓여 있고, 영수증에도 '[방] 테이블 10'으로 찍혀 있더라고요."),
    ("img", ["132525", "135534"]),
    ("p", "주방 위에는 순대국밥·국밥·따로국밥·술국·찹쌀순대·모듬고기가 세로 현수막으로 쭉 걸려 있어요. 🎏"),
    ("p", "주방 앞 선반에는 반찬 그릇이 줄지어 준비되고 있었답니다."),
    ("img", ["132646", "132649"]),
    ("p", "벽에 '깍두기는 드실 만큼 덜어 드세요'라는 안내가 붙어 있죠. 🥢"),
    ("p", "깍두기는 셀프로 원하는 만큼 덜어 먹는 방식이랍니다."),

    ("hq", "📋 인하찹쌀순대 메뉴 & 가격 / 식사류·안주류"),
    ("img", ["132611"]),
    ("menu", "🍲 [[y:식사류]]", [("[[p:순대국밥 (머리고기·내장·순대): 11,000원]]", {"b": 1}), "국밥 (머리고기·내장): 특 11,000원 / 보통 10,000원", ("[[p:따로국밥 (머리고기·내장·공기밥): 12,000원]]", {"b": 1}), "술국: 11,000원"]),
    ("menu", "🥩 [[y:안주류]]", ["찹쌀순대: 반접시 8,000원 / 한접시 15,000원", "모듬고기: 20,000원"]),
    ("p", "차림표 아래에는 '국내산 돼지고기만 사용하고 있습니다'라고 적혀 있답니다. 🐷"),
    ("p", "메뉴가 딱 여섯 가지라 고민할 게 정말 별로 없어요! 😆"),
    ("p", "저희는 순대국 하나랑 따로국밥 하나를 시켰답니다."),
    ("p", "영수증에는 순대국 두 그릇에 공깃밥 하나로 찍혀 나왔는데, 합계는 똑같이 [[B:23,000원]]이었답니다. 🧾"),
    ("p", "따로국밥이 순대국에 공깃밥 값을 더한 12,000원이라 그렇게 계산된 것 같아요."),

    ("hq", "😋 인하찹쌀순대 순대국 / 따로국밥 솔직 후기"),
    ("p", "오늘 주문한 메뉴는 [[p:순대국, 따로국밥]]이에요!", {"b": 1}),
    ("img", ["132858"]),
    ("p", "국밥 두 그릇에 깍두기, 고추·마늘, 양념장, 공깃밥까지 한 상 가득 차려졌어요! 🍚"),
    ("p", "작은 접시에는 청양고추랑 생마늘이 담겨 나오고, 빨간 양념장도 두 종류 따로 나와요. 🌶"),
    ("p", "국물에 양념장을 조금씩 풀어서 입맛대로 간을 맞추면 된답니다."),
    ("p", "물은 물병째 갖다주고 종이컵이 같이 나왔답니다. 🥤"),
    ("p", "방 좌석 벽에도 분홍색 메뉴판과 액자들이 걸려 있어서 자리에 앉은 채로 메뉴를 볼 수 있어요."),
    ("p", "둘이 먹기에 [[B:양이 진짜 넉넉했어요]]! 😋"),
    ("p", "국밥 한 그릇에 11,000원이면 요즘 물가 생각하면 가격 대비 정말 만족스러웠답니다."),
    ("img", ["132903", "132905"]),
    ("img", ["132909"]),
    ("p", "🥬 깍두기: [[r:깍두기가 정말 맛있었어요]]!"),
    ("p", "국밥집은 깍두기가 맛있어야 한다고 하잖아요. 여기는 그 기준을 완전 통과예요! 👍", {"b": 1}),

    ("h", "1. 순대국 (11,000원)"),
    ("img", ["132900"]),
    ("img", ["132914.gif"]),
    ("p", "🍲 국물: [[r:진하고 구수해요]].", {"b": 1}),
    ("p", "비 오는 날 당겼던 바로 그 뜨끈한 국물이었답니다. 😌"),
    ("p", "인하찹쌀순대 순대국은 숟가락으로 휘저으면 고기랑 파가 듬뿍 올라와요."),
    ("p", "부천 순대국 찾으시는 분들께 이 국물은 꼭 맛보시라고 하고 싶어요!"),
    ("p", "머리고기, 내장, 찹쌀순대가 같이 들어가는 순대국밥이랍니다."),

    ("h", "2. 따로국밥 (12,000원)"),
    ("img", ["132948", "132956"]),
    ("img", ["133008"]),
    ("p", "🍚 맛: 순대국이랑 비슷하게 진짜 맛있었어요!", {"b": 1}),
    ("p", "따로국밥은 머리고기와 내장이 들어간 국에 공깃밥이 따로 나오는 메뉴죠."),
    ("p", "순대 없이 고기 위주로 드시고 싶다면 따로국밥을 골라 보세요. 👍"),

    ("hr",),
    ("hq", "💡 인하찹쌀순대 꿀팁 / 가기 전에 알아 두기"),
    ("p", "1️⃣ 영업은 아침 9시부터 저녁 8시까지예요.\n2️⃣ 주차는 '인하순대 주차장' 표지판이 있는 전용 공간으로.\n3️⃣ 깍두기는 셀프라 드실 만큼 덜어 드세요.\n4️⃣ 순대 없이 고기만 원하면 따로국밥(12,000원).\n5️⃣ 찹쌀순대만 따로 먹고 싶다면 반접시 8,000원도 있어요."),

    ("hq", "✨ 인하찹쌀순대 솔직 총평 / 좋았던 점"),
    ("p", "📌 좋았던 점", {"b": 1}),
    ("p", "[[bl:✔️ 국물이 진하고 구수한 순대국 11,000원]]\n[[bl:✔️ 순대국만큼 맛있는 따로국밥]]\n[[bl:✔️ 맛있는 깍두기, 넉넉한 양]]\n[[bl:✔️ 1985년부터 이어 온 백년가게, 바로 입장]]"),
    ("p", "📌 아쉬운 점", {"b": 1}),
    ("p", "[[o:💦 딱히 없었어요. 저녁 8시에 문을 닫으니 늦은 저녁엔 못 가요.]]"),
    ("p", "📌 재방문 의사 및 총평: 🙆‍♀️🙆‍♀️🙆‍♀️🙆‍♀️", {"b": 1}),
    ("p", "양도 넉넉하고 가격 대비 만족스러운 오래된 국밥집이에요."),
    ("p", "비 오는 날 또 올 듯해요!"),
    ("p", "송내 맛집 찾으신다면 인하찹쌀순대 순대국 꼭 드셔 보세요 🫶"),
]

TAGS = "#송내맛집 #인하찹쌀순대 #부천순대국 #송내동국밥 #백년가게 #부천맛집 #송내역맛집 #순대국맛집 #따로국밥 #찹쌀순대 #부천국밥 #소사구맛집 #비오는날맛집 #40년전통 #국밥맛집"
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
