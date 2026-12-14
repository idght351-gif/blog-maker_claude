"""이삭토스트 마곡발산역점 (3번 폴더, 12/13 토 오전 11시 40분쯤, 둘이서 아침). 잠봉 스페셜 베이글 세트 7,900원 + 햄스페셜 세트 7,100원 = 15,000원. 템플릿 T4.
사진 자르지 않음, 장소 지도 없음. 영수증 사진(0929)은 영수증 리뷰용이라 제외. 0940 영상은 GIF."""
import base64, html, io, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "drafts"
COLORS = {"r": "#f12f22", "p": "#f02c8c", "g": "#00a350", "bl": "#0076c8", "o": "#ff9c23"}
ALIGN = "left"
LINE = 22
PHOTOS = ROOT / "photos" / "isaac" / "blur"
RESEARCH_DIR = str(ROOT / "data" / "research" / "isaac")
CROP, NOCROP, ROTATE = {}, set(), {}
NDS_QUERY = ""
CATEGORY = "먹보여행"
NO_PLACE = True
TEMPLATE_ID = "T4"
TARGET_CHARS = 2684
STORE = "이삭토스트"
MENU_KW = "잠봉 스페셜 베이글"
VISIT_DATE = "12/13(토) 오전"
THUMB_FILE = "drafts/thumbs/final/이삭토스트_썸네일.jpg"
MEMO = {"동행·계기": "둘이서 아침 먹으러, 베이글 신메뉴가 궁금해서", "주문": "잠봉 스페셜 베이글 세트 7,900원 + 햄스페셜 세트 7,100원 (포테이토 팝·제로 사이다)",
        "베이글": "쫄깃, 이삭토스트에서 먹는 베이글이라 새로움, 달콤한 소스 맛있음", "햄스페셜·사이드": "햄스페셜은 익숙한 그 맛, 포테이토 팝 바삭",
        "매장": "자리 여유, 바로 앉음, 키오스크 주문 편함", "재방문": "근처 오면 또", "아쉬운 점": "답 없음 → 품절 팁(조사 사실)으로", "영수증 리뷰 별점": "5점"}
MAIN_KW = "발산역 맛집"
SUB_KWS = ["마곡 토스트", "이삭토스트 베이글", "발산역 아침"]

TITLE = "[발산역 맛집 이삭토스트] 잠봉 스페셜 베이글 4,900원 신메뉴 아침"
B = [
    ("img", ["THUMB"]),
    ("p", "이삭토스트에서 베이글을 판다고요?! 😳"),
    ("p", "토스트 집에서 베이글이라니, 이건 그냥 못 지나치죠!"),
    ("p", "신메뉴가 너무 궁금해서 둘이서 발산역 맛집 [[r:이삭토스트]]로 아침 먹으러 다녀왔어요!"),
    ("p", "오늘의 주인공은 바로 [[B:잠봉 스페셜 베이글]]이랍니다. 🥯"),
    ("q", "이삭토스트 마곡발산역점 / 잠봉 스페셜 베이글 4,900원"),
    ("bubble", "미리보기"),
    ("img", ["0944", "0937", "0941"]),

    ("hl", "🪑 토요일 아침, 자리 있을까?"),
    ("p", "주말 오전이라 사람 많으면 어쩌나 싶으시죠? 🤔"),
    ("img", ["0930", "0931"]),
    ("p", "토요일 11시 40분쯤이었는데 자리가 [[B:여유]] 있어서 바로 앉았답니다! 🙌"),
    ("p", "주문은 입구 쪽 [[B:키오스크]]로 하면 된답니다."),
    ("p", "메뉴 사진 보면서 콕콕 누르면 끝이라 진짜 편했어요! 👆"),

    ("hl", "🥯 이삭토스트에 베이글이?!"),
    ("p", "근데 이삭토스트 베이글, 언제 나온 거냐고요?"),
    ("img", ["0932"]),
    ("p", "11월 16일에 나온 따끈따끈한 신메뉴예요! ✨"),
    ("p", "포스터에도 '고소한 치즈로 풍미를 더한 이삭토스트 베이글'이라고 딱 적혀 있죠."),
    ("p", "메뉴는 두 가지랍니다."),
    ("p", "잠봉 스페셜 베이글은 4,900원, 잠봉 치즈 베이글은 5,200원이랍니다."),
    ("p", "그럼 둘이 뭐가 다르냐면요~"),
    ("p", "잠봉 스페셜에는 [[B:양배추랑 화이트치즈소스]]가 들어가요. 🥬"),
    ("p", "잠봉 치즈에는 계란이랑 콘이 들어간답니다! 🌽"),
    ("p", "저희는 양배추 가득한 쪽이 궁금해서 잠봉 스페셜로 골랐어요."),
    ("img", ["0936"]),
    ("p", "그리고 매장 안에 이런 포스터도 있었어요!"),
    ("p", "앱에서 베이글 토스트를 3번 주문하면 응모되는 [[B:골드베이글 챌린지]]예요. 🏆"),
    ("p", "당첨되면 금 3돈짜리 골드베이글을 받는다니 스케일 무엇?! 😮"),
    ("p", "소스랑 브랜드 굿즈를 받는 선착순 혜택도 있었답니다."),
    ("p", "근데 이 이벤트, 베이글 출시랑 같이 시작해서 12월 13일에 끝났거든요."),
    ("p", "두둥! 저희가 간 날이 바로 [[r:마지막 날]]이었답니다 ㅎㅎ"),

    ("hl", "📋 메뉴판 정독 타임"),
    ("p", "베이글 말고 다른 메뉴는 뭐가 있을까요? 👀"),
    ("img", ["0933", "0934", "0935"]),
    ("p", "치킨이 들어간 [[B:프라이드 토스트]] 라인이 먼저 보여요."),
    ("p", "리얼 양념치킨 세트 8,300원, 소이 크런치 치킨 세트 8,400원이에요. 🍗"),
    ("p", "리얼 칠리 새우 세트는 8,200원, 새우 스페셜 세트는 8,100원이고요!"),
    ("p", "브리오슈 빵으로 만든 프렌치 브리오슈 토스트도 8,100원부터 있답니다. 🍞"),
    ("p", "이삭 하면 떠오르는 기본 토스트는 스테디 토스트 쪽에 모여 있어요."),
    ("p", "햄치즈 세트 6,600원, 햄스페셜 세트 7,100원이죠."),
    ("p", "세트로 시키면 단품에 3,000원을 더해서 사이드랑 음료가 같이 나와요! 🥤"),
    ("p", "사이드는 포테이토 팝 말고도 양송이 크림 스프, 칠리 포테이토 팝, 치즈 팝이 있더라고요."),
    ("p", "음료도 탄산음료, 아이스티, 오렌지 주스까지 골라 마실 수 있답니다. 🧃"),

    ("h", "1. 이삭토스트 잠봉 스페셜 베이글 세트 (7,900원)"),
    ("p", "오늘 주문한 메뉴는 [[p:잠봉 스페셜 베이글 세트 + 햄스페셜 세트]]예요!", {"b": 1}),
    ("img", ["0937"]),
    ("p", "쟁반에 토스트 두 개, 포테이토 팝, 사이다 두 캔까지 한가득이죠! 😆"),
    ("p", "그럼 이삭토스트 잠봉 스페셜 베이글부터 먼저 볼까요?"),
    ("img", ["0938", "0944"]),
    ("p", "베이글 위에 치즈가 노릇하게 구워져 있어요. 🧀"),
    ("p", "포스터에 적힌 고소한 치즈가 바로 이 부분이었던 거죠!"),
    ("p", "그 사이로 잠봉 햄이 여러 겹 들어가 있답니다."),
    ("p", "양배추도 수북하게 올라가서 단면이 정말 꽉 차 보여요!"),
    ("img", ["0940.gif"]),
    ("p", "🥯 베이글: [[r:쫄깃해요]]!", {"b": 1}),
    ("p", "한 입 베어 무니까 베이글이 쫄깃쫄깃~"),
    ("p", "이삭토스트에서 베이글을 먹는다는 것부터 진짜 새로운 느낌이었답니다!"),
    ("p", "🍯 소스: [[r:달콤해요]]!", {"b": 1}),
    ("p", "그리고 이삭 하면 역시 그 달콤한 소스죠?!"),
    ("p", "빵이 바뀌어도 소스는 역시 정말 맛있었죠! 😋"),
    ("img", ["0945"]),
    ("p", "✨쫄깃한 베이글에 달콤한 이삭 소스✨"),

    ("h", "2. 햄스페셜 세트 (7,100원)"),
    ("p", "베이글이 처음 먹는 맛이라면, 햄스페셜은요? 🤔"),
    ("img", ["0939", "0943"]),
    ("p", "두툼한 식빵 사이에 계란, 햄, 양배추, 치즈가 차곡차곡 들어가 있어요."),
    ("img", ["0946"]),
    ("p", "단면을 보면 노란 계란이 넓게 깔려 있죠! 🍳"),
    ("p", "맛은 딱 [[B:익숙한 그 맛]]이에요."),
    ("p", "이삭토스트 하면 생각나는 딱 그 맛이랍니다! 😊"),
    ("p", "그래서 둘이 하나씩 시키면 처음 먹는 맛이랑 아는 맛을 같이 즐길 수 있죠!"),

    ("h", "3. 포테이토 팝 & 제로 사이다 (세트 구성)"),
    ("p", "세트에 같이 나온 사이드는 뭐였냐면요?"),
    ("img", ["0941"]),
    ("p", "동글동글한 [[B:포테이토 팝]]이에요! 🥔"),
    ("p", "겉이 정말 바삭해서 토스트 사이사이 집어 먹기 딱이었답니다."),
    ("img", ["0942"]),
    ("p", "음료는 칠성사이다 제로로 골랐어요. 🥤"),
    ("p", "제로 칼로리 사이다라 토스트랑 같이 홀짝홀짝!"),

    ("hl", "🏠 다 먹고 나오면서 본 발산역 맛집"),
    ("p", "마지막으로 매장이랑 가게 앞은 어떻게 생겼을까요? 📸"),
    ("img", ["0947", "0948"]),
    ("p", "매장 안은 회색 소파 자리랑 나무 테이블이 길게 이어져 있어요."),
    ("p", "벽에는 토스트 그림이 걸려 있어서 분위기가 밝답니다! ☀️"),
    ("p", "테이블은 2인석으로 놓여 있어서 둘이 앉기 딱이랍니다."),
    ("img", ["0949", "0950"]),
    ("p", "나가는 길엔 입구 옆 전체 메뉴판까지 한 번 더 체크! 📋"),
    ("p", "영업시간은 평일, 주말 모두 오전 8시부터 밤 9시 30분까지예요. ⏰"),
    ("p", "아침 8시부터 문을 여니까 발산역 아침 메뉴로도 딱이죠!"),
    ("img", ["0951"]),
    ("p", "빨간 [[B:ISAAC TOAST]] 간판이 보이면 바로 여기예요! ❤️"),
    ("info", ["📌 매장 정보", "🏠 상호: 이삭토스트 마곡발산역점", "🗺 주소: 서울 강서구 강서로 385 1층 101호",
              "🚇 위치: 발산역 2번 출구에서 걸어서 약 2분", "⏰ 영업: 매일 08:00~21:30",
              "🚗 교통: 역 바로 앞이라 대중교통 추천", "📅 방문: 12/13(토) 오전 11시 40분쯤"]),
    ("p", "발산역 2번 출구에서 걸어서 2분이라 찾아가기 쉬워요. 🚶‍♀️"),
    ("p", "참! 이삭토스트 베이글은 매장마다 품절될 때가 있으니 가기 전에 확인해 보세요."),
    ("p", "마곡 토스트 찾으신다면 한 번 들러 보셔도 좋겠죠? 🥪"),

    ("hr",),
    ("h", "📌 좋았던 점"),
    ("p", "[[bl:✔️ 쫄깃한 이삭토스트 베이글]]\n[[bl:✔️ 베이글에도 잘 어울리는 달콤한 소스]]\n[[bl:✔️ 익숙한 그 맛 햄스페셜]]\n[[bl:✔️ 바삭한 포테이토 팝]]\n[[bl:✔️ 키오스크 주문 + 여유 있는 자리]]"),
    ("p", "📌 아쉬운 점", {"b": 1}),
    ("p", "[[o:💦 베이글이 매장마다 품절될 때가 있어서 확인이 필요해요.]]"),
    ("p", "📌 재방문 의사 및 총평: 🙆‍♀️🙆‍♀️🙆‍♀️🙆‍♀️", {"b": 1}),
    ("p", "쫄깃한 베이글이랑 익숙한 햄스페셜, 둘이서 하나씩 나눠 먹기 딱 좋은 조합이었답니다."),
    ("p", "발산역 맛집 찾으신다면? 저희는 근처 오면 또 들를 거랍니다! 🥯"),
    ("p", "이상 이삭토스트 잠봉 스페셜 베이글 먹고 온 은똥잉의 솔직후기였습니다! 🤍"),
]

TAGS = "#발산역맛집 #이삭토스트 #이삭토스트마곡발산역점 #이삭토스트베이글 #잠봉스페셜베이글 #잠봉베이글 #이삭토스트신메뉴 #마곡토스트 #발산역아침 #마곡맛집 #강서구맛집 #햄스페셜 #포테이토팝 #골드베이글챌린지 #토스트맛집 #발산역토스트"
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
