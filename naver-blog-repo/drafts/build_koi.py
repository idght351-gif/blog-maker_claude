"""코이라멘 압구정점 (1번 폴더, 12/12 토 오전 11시쯤, 혼자). 매운라멘 11,000원 + 코이타임 차슈 1장 무료토핑. 템플릿 T2.
사진 자르지 않음, 장소 지도 없음. 영수증 사진(0880)은 영수증 리뷰용이라 제외."""
import base64, html, io, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "drafts"
COLORS = {"r": "#f12f22", "p": "#f02c8c", "g": "#00a350", "bl": "#0076c8", "o": "#ff9c23"}
ALIGN = "left"
LINE = 22
PHOTOS = ROOT / "photos" / "koi" / "blur"
RESEARCH_DIR = str(ROOT / "data" / "research" / "koi")
CROP, NOCROP, ROTATE = {}, set(), {}
NDS_QUERY = ""
CATEGORY = "먹보여행"
NO_PLACE = True
TEMPLATE_ID = "T2"
TARGET_CHARS = 2600
STORE = "코이라멘"
MENU_KW = "매운라멘"
VISIT_DATE = "12/12(토) 오전"
THUMB_FILE = "drafts/thumbs/final/코이라멘_썸네일.jpg"
MEMO = {"동행": "혼자 (혼밥)", "주문": "매운라멘 11,000원 + 코이타임 차슈 1장 무료토핑 (키오스크)",
        "국물": "진하고 얼큰, 맵기 적당", "면·토핑": "면 쫄깃·국물이 잘 배임, 양파·옥수수 토핑 좋음",
        "매장": "김치·단무지 셀프 좋음, 바 좌석이라 혼밥 편함, 키오스크 주문 편함",
        "붐빔": "여유, 바로 앉음", "아쉬운 점": "없음", "재방문": "근처 오면 또", "한마디": "진하고 얼큰한 매운라멘",
        "영수증 리뷰 별점": "5점"}
MAIN_KW = "압구정로데오 맛집"
SUB_KWS = ["압구정 라멘", "신사동 혼밥", "압구정로데오역 라멘"]

TITLE = "[압구정로데오 맛집 코이라멘] 매운라멘 11,000원 혼밥 바 좌석, 공깃밥 무료"

B = [
    ("img", ["THUMB"]),
    ("p", "토요일 오전, 혼자서 뜨끈한 라멘 한 그릇이 생각나더라고요. 🍜"),
    ("p", "그래서 압구정로데오 맛집 [[r:코이라멘]]에 혼밥하러 다녀왔답니다!"),
    ("p", "오전 11시 문 열자마자 들어가서 [[B:매운라멘]] 한 그릇 먹고 왔어요. 😋"),
    ("q", "코이라멘 / 매운라멘 11,000원 · 공깃밥 무료"),
    ("img", ["0884.gif"]),

    ("hb", "📍 압구정로데오 맛집 코이라멘, 빨간 간판 라멘집"),
    ("img", ["0856", "0860"]),
    ("p", "건물 1층에 '濃いラーメン' 간판이 큼직하게 걸려 있어요. 🏮"),
    ("p", "빨간 차양에 큰 유리창까지 있어서 멀리서도 눈에 확 띄더라고요."),
    ("p", "창문에는 라멘 그림이 크게 붙어 있어서 라멘집인 게 딱 보이죠."),
    ("img", ["0857", "0858"]),
    ("p", "입구에는 'OPEN 11:00~22:00, NO BREAK' 안내가 붙어 있답니다. ⏰"),
    ("p", "쉬는 시간이 없어서 애매한 시간에 가도 편해요."),
    ("p", "옆에는 편의점과 함께 만든 라멘 상품 포스터도 붙어 있더라고요."),
    ("p", "편의점 컵라멘으로도 나왔다니 꽤 이름난 라멘집이구나 싶었죠. 🍥"),
    ("info", ["📌 매장 정보", "🏠 상호: 코이라멘 압구정점", "🗺 주소: 서울 강남구 압구정로32길 11, 1층",
              "🚇 위치: 압구정로데오역 근처", "⏰ 영업: 매일 11:00~22:00 (라스트오더 21:00, 브레이크 없음)",
              "🚗 주차: 대중교통 추천", "📅 방문: 12/12(토) 오전 11시쯤"]),
    ("p", "압구정로데오역에서 가까워서 걸어가기 좋은 압구정 라멘 집이에요. 🚶‍♀️"),
    ("p", "토요일 오전이라 그런지 자리가 [[B:여유]] 있어서 바로 앉았답니다."),

    ("hb", "🪑 혼밥하기 딱 좋은 바 좌석"),
    ("img", ["0862", "0891"]),
    ("p", "안으로 들어가면 주방 앞으로 [[B:긴 바 좌석]]이 쭉 이어져 있어요."),
    ("p", "혼자 앉아서 먹기 정말 편한 구조라 신사동 혼밥 장소로 딱이랍니다! 🙌"),
    ("p", "위쪽에는 검은 천에 노란 글씨가 걸려 있어서 일본 라멘집 느낌이 나죠."),
    ("img", ["0861"]),
    ("p", "입구 쪽에는 둘이 앉는 나무 테이블 자리도 몇 개 있답니다."),
    ("img", ["0874", "0883"]),
    ("p", "자리마다 수저통, 컵, 마늘짜개가 놓여 있어요. 🧄"),
    ("p", "벽 쪽에는 카드 결제기가 붙어 있더라고요."),
    ("p", "마늘짜개는 마늘을 안쪽 홈에 넣고 손잡이를 꾹 누르면 작은 구멍으로 마늘이 나와요."),
    ("p", "라멘에 생마늘을 바로 짜 넣어 먹을 수 있는 게 진짜 재밌더라고요. 😆"),

    ("hb", "📱 키오스크 주문, 메뉴와 가격"),
    ("img", ["0863"]),
    ("p", "주문은 자리 앞 [[B:키오스크]]로 하면 돼요."),
    ("p", "장바구니에 담고 결제까지 끝내면 되니 혼자 가도 정말 편했답니다. 👍"),
    ("p", "주문한 뒤에는 자리를 바꿀 수 없다는 안내가 있으니 먼저 앉을 자리를 정하세요."),
    ("p", "앞치마나 반찬이 필요하면 테이블 오더로 부르면 된답니다."),
    ("p", "현금이나 기프티콘 결제는 카운터에서 하면 돼요."),
    ("p", "공깃밥은 한 공기, 반 공기, 4분의 1 공기 중에 골라 주문할 수 있답니다. 🍚"),
    ("p", "국물이 짜거나 싱거우면 직원분께 말하면 바로 맞춰 준다는 안내도 있었어요."),
    ("img", ["0866", "0867"]),
    ("img", ["0868", "0869"]),
    ("menu", "🍜 [[y:라멘]]", ["오리지널 라멘: 10,500원", ("[[p:매운라멘: 11,000원]]", {"b": 1}), "김 라멘(김토핑 9p): 11,500원",
                          "네기라멘(계란+차슈 포함): 11,000원", "차슈지옥라멘: 16,900원", "79 라멘: 7,900원 / 매운 79 라멘: 8,500원"]),
    ("menu", "🥢 [[y:마제소바]]", ["마제소바: 11,500원", "마제소바 오모리(곱빼기): 14,000원", "코이 매운마제소바: 12,000원"]),
    ("img", ["0870", "0871"]),
    ("menu", "➕ [[y:토핑·사이드]]", ["차슈추가: 2,500원 / 간장계란추가: 2,000원", "면추가: 2,000원 / 멘마추가: 2,000원",
                              "미니차슈덮밥: 4,500원", "치킨가라아게 5pc: 4,500원", "튀김왕교자: 5,500원"]),
    ("img", ["0872", "0873"]),
    ("p", "음료와 주류, 포장·밀키트 메뉴도 따로 있어요. 🥤"),
    ("p", "콜라, 사이다 같은 음료는 2,000원이고 생맥주도 있더라고요."),
    ("p", "포장·배달도 된다고 하니 집에서 먹고 싶을 때도 좋겠죠. 🥡"),
    ("p", "다만 지로라멘은 포장·배달이 안 된다고 적혀 있었어요."),
    ("p", "오전 11시~11시 30분에는 [[B:코이타임]]이라 차슈 1장을 무료로 올려 준답니다! 🎁"),
    ("p", "저는 딱 그 시간에 가서 매운라멘에 차슈 무료토핑까지 받았죠."),
    ("img", ["0864"]),
    ("p", "벽에는 네이버 영수증리뷰 이벤트 안내와 지로라멘 소개판도 붙어 있었어요."),
    ("img", ["0859"]),
    ("p", "입구 쪽 메뉴판에는 지로라멘과 매운지로라멘도 보이더라고요. 🍥"),
    ("p", "지로라멘은 일반 라멘보다 양이 2~3배 많다고 적혀 있답니다."),

    ("hb", "🥢 셀프바, 김치·단무지·공깃밥 무료"),
    ("img", ["0875"]),
    ("p", "한쪽에는 [[B:셀프바]]가 있어요!"),
    ("img", ["0876", "0877", "0878"]),
    ("p", "김치, 단무지, 붉은 생강절임을 직접 덜어 오면 된답니다. 🥬"),
    ("p", "김치랑 단무지를 셀프로 마음껏 가져다 먹을 수 있어서 정말 좋았어요."),
    ("img", ["0879"]),
    ("p", "셀프바 위에는 [[B:공깃밥 무료]] 안내가 크게 붙어 있죠. 🍚"),
    ("p", "라멘은 먼저 육수 맛을 그대로 즐기고, 마늘·깨·후추를 기호에 맞게 넣어 먹으라고 적혀 있어요."),
    ("p", "면을 다 먹은 뒤 남은 육수에 공깃밥을 말아 먹는 방법도 소개돼 있더라고요."),
    ("p", "마제소바는 노른자를 터뜨려 잘 비빈 뒤, 남은 소스에 공깃밥을 비벼 먹으라고 해요."),

    ("hb", "😋 코이라멘 매운라멘 솔직 후기"),
    ("p", "오늘 주문한 메뉴는 [[p:매운라멘 (차슈 1장 무료토핑)]]이에요!", {"b": 1}),
    ("img", ["0881", "0882"]),
    ("p", "코이라멘 매운라멘은 빨간 국물 위에 토핑이 정말 푸짐하게 올라가 나와요. 🔥"),
    ("p", "두툼한 차슈, 김, 다진 양파, 옥수수, 파가 그릇 한가득이랍니다."),
    ("p", "그릇 테두리에는 빨간 글씨로 RAMEN이 빙 둘러 적혀 있어서 사진 찍기에도 예뻐요. 📸"),
    ("p", "코이라멘 매운라멘은 국물 색부터 진한 주황빛이랍니다."),
    ("img", ["0885.gif"]),
    ("p", "🌶 국물: [[r:진하고 얼큰해요]]!", {"b": 1}),
    ("p", "맵기가 [[B:적당]]해서 부담 없이 정말 쭉쭉 들어가더라고요."),
    ("p", "빨간 국물인데 맵기만 한 게 아니라 진한 맛이 확 살아 있었죠. 😌"),
    ("img", ["0888"]),
    ("img", ["0889.gif"]),
    ("p", "🍜 면: [[r:쫄깃해요]]!", {"b": 1}),
    ("p", "가는 면에 국물이 잘 배어서 한 젓가락씩 들 때마다 맛이 진하게 느껴졌어요."),
    ("img", ["0887"]),
    ("p", "🌽 토핑: [[r:양파·옥수수 최고]]!", {"b": 1}),
    ("p", "다진 양파랑 옥수수가 같이 씹혀서 식감이 정말 좋았답니다."),
    ("p", "✨진하고 얼큰한 매운라멘✨"),
    ("img", ["0886", "0890"]),
    ("p", "무료토핑으로 받은 차슈도 들어 올려 보고, 반숙란도 꺼내 봤어요. 🥚"),
    ("p", "셀프로 가져온 김치랑 단무지도 옆에 두고 같이 먹었답니다."),
    ("p", "압구정로데오역 라멘 찾으신다면 매운라멘 꼭 드셔 보세요!"),

    ("hr",),
    ("hb", "✨ 코이라멘 솔직 총평"),
    ("p", "📌 좋았던 점", {"b": 1}),
    ("p", "[[bl:✔️ 진하고 얼큰한데 맵기는 적당한 국물]]\n[[bl:✔️ 국물이 잘 배는 쫄깃한 면, 양파·옥수수 토핑]]\n"
          "[[bl:✔️ 혼밥하기 편한 바 좌석, 키오스크 주문]]\n[[bl:✔️ 김치·단무지 셀프, 공깃밥 무료]]\n[[bl:✔️ 브레이크 없이 영업, 오전 코이타임 차슈 무료토핑]]"),
    ("p", "📌 아쉬운 점", {"b": 1}),
    ("p", "[[o:💦 딱히 없었어요. 주문 후엔 자리를 바꿀 수 없으니 앉을 자리부터 정하세요.]]"),
    ("p", "📌 재방문 의사 및 총평: 🙆‍♀️🙆‍♀️🙆‍♀️🙆‍♀️", {"b": 1}),
    ("p", "진하고 얼큰한 매운라멘, 혼자서도 편하게 즐기고 왔어요."),
    ("p", "압구정로데오 맛집 찾다가 근처 오면 또 들를 거랍니다! 🙌"),
    ("p", "이상 코이라멘 다녀온 은똥잉의 솔직후기였습니다! 🤍"),
]

TAGS = "#압구정로데오맛집 #코이라멘 #코이라멘압구정점 #압구정라멘 #신사동혼밥 #압구정로데오역라멘 #매운라멘 #압구정맛집 #신사동맛집 #라멘맛집 #혼밥맛집 #마제소바 #압구정로데오역맛집 #강남라멘 #공깃밥무료 #지로라멘"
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
