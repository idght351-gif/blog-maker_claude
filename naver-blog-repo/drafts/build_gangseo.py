"""강서객잔 (8번 폴더, 11/28 토 저녁 8시, 남편과, 생맥주만). 종이 영수증 없음. 템플릿 T2.
사진 자르지 않음, 장소 지도 없음."""
import base64, html, io, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "drafts"
COLORS = {"r": "#f12f22", "p": "#f02c8c", "g": "#00a350", "bl": "#0076c8", "o": "#ff9c23"}
ALIGN = "left"
LINE = 22
PHOTOS = ROOT / "photos" / "gangseo" / "blur"
RESEARCH_DIR = str(ROOT / "data" / "research" / "gangseogaekjan")
CROP, NOCROP, ROTATE = {}, set(), {}
NDS_QUERY = ""
CATEGORY = "먹보여행"
NO_PLACE = True
TEMPLATE_ID = "T2"
TARGET_CHARS = 2600
STORE = "강서객잔"
MENU_KW = "생맥주"
NOCROP = {"0428", "0430"}
MEMO = {"동행": "남편과, 생맥주만", "생맥주": "거품이 쫀쫀하고 부드러움, 다른 데 카스랑 확실히 다름", "주문": "카스1, 기린1 시켰고 카스1잔 더는 리뷰이벤트로 받음",
        "분위기": "넓고 깔끔함, 조용해서 얘기하기 좋음, 한산했음", "정보": "외부 음식 반입 1인 5,000원, 와인·위스키 콜키지, 리뷰 이벤트(카스 1잔 or 나초)",
        "아쉬움": "안주가 애매함, 아래 득이네 가게에서 바로 사서 먹기 가능, 안주 안 시키고 먹기 가능"}
MAIN_KW = "화곡 술집"
SUB_KWS = ["강서객잔", "강서구 생맥주", "득이네 주류하우스"]

TITLE = "[화곡 술집 강서객잔] 카스 생맥주 5,000원 거품 쫀쫀! 외부 음식 반입 가능"

B = [
    ("img", ["0435"]),
    ("p", "토요일 저녁, 남편이랑 생맥주 딱 한 잔이 생각나서 화곡 술집을 찾았어요. 🍺"),
    ("p", "주류 가게 득이네 주류하우스 위층에 있는 [[r:강서객잔]]이랍니다! 🥂"),
    ("p", "이날은 안주 없이 생맥주만 마시고 왔는데요, 맥주 맛 하나로 진짜 기억에 남는 곳이 됐어요. 😆"),

    ("hb", "📍 화곡 술집 강서객잔, 득이네 주류하우스 2층"),
    ("img", ["0431f", "0433"]),
    ("p", "건물 아래층은 술을 사 가는 가게이고, 계단으로 올라가면 바로 강서객잔이 나와요. 🏢"),
    ("p", "후기를 보니 주소는 서울 강서구 화곡로 283 2층이더라고요."),
    ("p", "영업은 매일 저녁 6시부터라는 후기가 있으니 방문 전에 한 번 확인해 보세요! ⏰"),
    ("p", "저희는 11/28(토) 저녁 8시쯤 갔답니다."),
    ("p", "안은 [[B:넓고 깔끔했어요]]. ✨"),
    ("p", "테이블 간격이 넉넉해서 옆자리 신경 쓸 일이 없더라고요."),
    ("p", "토요일 저녁인데도 손님이 많지 않아 한산했답니다."),
    ("p", "조용해서 남편이랑 이야기 나누기 정말 좋았어요! 💑"),
    ("img", ["0432", "0440"]),
    ("p", "바 뒤쪽 선반에는 위스키 잔이랑 와인 잔이 가득 놓여 있었죠. 🥃"),
    ("p", "생맥주집이면서 위스키 바 느낌도 나서 분위기가 차분했답니다. 😍"),
    ("p", "한쪽에는 와인 병과 박스가 쌓여 있어서 아래층 술 가게랑 이어진 곳이라는 게 느껴졌어요."),

    ("hb", "🍺 강서구 생맥주 맛집이라 불리는 이유"),
    ("img", ["0441", "0442"]),
    ("p", "벽에 걸린 [[B:마스터 드래프트 매니저]] 인증패가 제일 먼저 눈에 띄었어요! 🏅"),
    ("p", "생맥주 관리를 제대로 배운 분들이 따라 주는 곳이라는 뜻이겠죠?"),
    ("p", "강서구 생맥주 맛집을 찾는다면 이 인증패부터 믿음이 가더라고요."),
    ("img", ["0436"]),
    ("p", "생맥주 기계는 파란 조명이 들어오는 탭이더라고요."),
    ("img", ["0437.gif"]),
    ("p", "잔에 맥주를 채우고 마지막에 거품을 따로 올려 주더라고요! 🫧"),
    ("img", ["0438"]),
    ("p", "따르기 전에는 잔도 한 번 헹궈서 준비한답니다."),
    ("p", "이렇게 정성껏 따라 주니 맛이 다를 수밖에 없겠죠?"),

    ("hb", "📱 강서객잔 메뉴 & 가격 (QR 주문)"),
    ("img", ["0428"]),
    ("p", "주문은 테이블에 있는 QR을 찍어서 휴대폰으로 한답니다. 📱"),
    ("p", "같이 간 사람도 QR을 찍으면 한 테이블로 함께 주문할 수 있답니다."),
    ("menu", "🍺 [[y:생맥주]]", [("[[p:카스 생맥주: 5,000원]]", {"b": 1}), ("[[p:기린 생맥주: 8,000원]]", {"b": 1})]),
    ("menu", "🍷 [[y:콜키지·반입]]", ["외부 음식 반입: 1인 5,000원", "와인·사케 콜키지: 1인 5,000원", "위스키 콜키지: 1병 30,000원"]),
    ("p", "[[B:외부 음식을 들고 와도 되는 술집]]이라는 게 진짜 신기했어요! 🍕"),
    ("p", "1인 5,000원만 내면 먹고 싶은 음식을 사 들고 와서 생맥주랑 먹을 수 있어요."),
    ("p", "아래층 가게에서 산 와인이나 위스키도 콜키지를 내고 바로 마실 수 있답니다."),
    ("menu", "🧀 [[y:가벼운 안주]]", ["크림치즈 크래커: 5,000원 (베이컨대파 크림치즈)", "딥치즈 나초 & 닭강정: 10,000원", "치즈햄 카나페·타코와사비: 각 10,000원", "구운명란과 오이: 12,000원 (청양간장마요 소스)", "멜론 프로슈토·초콜릿 플래터: 각 15,000원", "마른안주 한상: 16,000원 (육포·쥐포·황태채)"]),
    ("p", "가벼운 안주는 5,000원짜리 크림치즈 크래커부터 시작한답니다. 🧀"),
    ("p", "베이컨이랑 대파를 넣은 크림치즈를 크래커에 올려 먹는 메뉴래요."),
    ("p", "맥주 안주로 많이 찾는 나초는 닭강정이랑 같이 나와서 10,000원이죠. 🌮"),
    ("p", "구운명란과 오이에는 청양간장마요 소스가 같이 나온다고 적혀 있었답니다."),
    ("p", "초콜릿 플래터는 파베 생초콜릿에 견과류, 크래커를 곁들인 '달달한 데이트 안주'라고 소개돼 있더라고요."),
    ("menu", "🍕 [[y:든든한 안주]]", ["단짠맵 치킨 봉: 18,000원", "소시지 한상: 21,000원", "객잔 시그니처 한상: 25,000원", "콤비네이션·핫 불닭 바베큐 피자: 각 21,900원", "트러플 머쉬룸 피자: 22,900원"]),
    ("p", "배가 고프면 피자나 한상 메뉴를 고르면 된답니다. 🍕 단짠맵 치킨 봉에는 '맥주가 계속 땡기는 맛'이라는 설명이 있었어요. 🍗"),
    ("p", "소시지 한상은 여러 가지 소시지에 감자튀김, 케첩, 홀그레인 머스타드가 같이 나온대요."),
    ("p", "객잔 시그니처 한상은 콜비잭, 고다, 스모크, 브리치즈에 과일치즈와 크래커, 햄, 올리브까지 올라간 모둠이에요."),
    ("p", "핫 불닭 바베큐 피자는 메뉴판에 '꽤 맵습니다'라고 적혀 있으니 매운 거 약하면 참고하세요! 🌶 트러플 머쉬룸 피자는 '트러플의 향긋한 향'이 매력이라고 적혀 있었어요. 🍄"),
    ("img", ["0430"]),
    ("menu", "🥃 [[y:위스키 (20ml)]]", ["글렌드로낙 오드 투 더 다크: 12,900원", "아드벡 앤쏠로지 15년: 18,900원", "라프로익 10 CS: 19,900원", "글렌터렛 15년: 28,900원", "아벨라워 18년: 43,900원", "벤리악 25년: 59,900원"]),
    ("p", "위스키는 20ml 잔으로 팔아서 여러 종류를 조금씩 맛볼 수 있어요. 🥃"),
    ("p", "위스키 메뉴가 정말 길어요."),
    ("p", "아드벡이나 라프로익처럼 피트 향 위스키부터 25년 숙성 벤리악까지 있답니다."),
    ("p", "가격은 20ml 한 잔에 1만 원대 초반부터 5만 원대까지 다양해요. 💸"),
    ("p", "글렌터렛 15년에는 '매년 국내에 들어오는 수량이 매우 한정적'이라는 설명이 붙어 있었어요. 📖"),
    ("p", "라프로익 10 CS는 '피트 좋아하시는 분들의 원픽'이라고 소개돼 있더라고요. 🔥"),
    ("p", "메뉴판에는 도수랑 '깊고 진한 쉐리의 풍미' 같은 설명이 하나하나 붙어 있더라고요."),
    ("p", "피트 위스키 좋아하는 분들을 위한 옥토모어도 여러 개 있어서 위스키 좋아하시면 고르는 재미가 엄청 클 것 같아요. 😎"),

    ("hb", "😋 오늘 주문한 메뉴, 강서객잔 생맥주 후기"),
    ("img", ["0434"]),
    ("p", "오늘 주문한 메뉴는 [[p:카스 생맥주 1잔, 기린 생맥주 1잔]]이에요!", {"b": 1}),
    ("p", "카스 한 잔은 리뷰 이벤트로 [[B:한 잔 더]] 받았답니다. 🎁"),
    ("p", "그래서 결제한 금액은 카스 한 잔, 기린 한 잔 값인 13,000원이었어요."),
    ("p", "🫧 거품: [[r:쫀쫀하고 부드러워요]].", {"b": 1}),
    ("p", "🍺 맛: 다른 데서 마시는 카스랑 확실히 달라요!", {"b": 1}),
    ("p", "똑같은 카스인데 관리를 잘하면 이렇게 다르구나 싶었어요. 진짜 확실히 다르더라고요! 😲"),
    ("p", "강서객잔 생맥주 마시러 일부러 가도 될 정도랍니다! 👍"),
    ("img", ["0439"]),
    ("p", "카운터 옆 칠판에는 [[B:리뷰 이벤트]] 안내가 있어요. 📝"),
    ("p", "포토존 사진을 인스타그램 스토리에 올리거나 네이버 영수증 리뷰를 쓰면 카스 1잔이나 나초를 서비스로 준답니다! 🍻"),
    ("p", "QR 메뉴 맨 위에 '이벤트 참여할게요'라는 0원짜리 항목이 있으니, 리뷰 이벤트를 하실 거면 그걸 같이 담아서 주문하면 돼요."),
    ("p", "이달의 위스키는 불랑톤 싱글배럴 20ml가 16,900원에서 9,900원으로 할인 중이었답니다."),

    ("hr",),
    ("hb", "📋 강서객잔 솔직 총평"),
    ("p", "👍 좋았던 점", {"b": 1}),
    ("p", "[[bl:✔️ 거품이 쫀쫀하고 부드러운 강서객잔 생맥주, 카스 5,000원]]\n[[bl:✔️ 넓고 깔끔하고 조용해서 이야기하기 좋음]]\n[[bl:✔️ 외부 음식 반입 1인 5,000원, 와인·위스키 콜키지 가능]]\n[[bl:✔️ 리뷰 이벤트로 카스 1잔 서비스]]"),
    ("p", "💦 아쉬웠던 점", {"b": 1}),
    ("p", "[[o:💦 안주는 조금 애매했어요. 대신 1층 득이네 가게에서 바로 사 와서 먹을 수 있고, 안주 안 시키고 술만 마셔도 돼요.]]"),
    ("p", "🎯 추천 대상", {"b": 1}),
    ("p", "🧡 관리 잘된 생맥주 한 잔이 생각나는 분\n🧡 조용한 화곡 술집 찾는 분\n🧡 집에 있는 와인·위스키 들고 가고 싶은 분"),
]

TAGS = "#화곡술집 #강서객잔 #강서구생맥주 #득이네주류하우스 #강서객잔생맥주 #화곡맥주 #화곡동술집 #강서구술집 #강서구바 #카스생맥주 #기린생맥주 #콜키지 #외부음식반입 #강서구위스키 #화곡데이트"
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
