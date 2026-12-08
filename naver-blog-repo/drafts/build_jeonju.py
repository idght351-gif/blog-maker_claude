"""전주감자탕뼈해장국 (4번 폴더, 12/6 일 저녁 6시쯤, 남편과). 뼈해장국 2그릇 22,000원. 템플릿 T1.
사진 자르지 않음, 장소 지도 없음. 영수증 사진(0753)은 영수증 리뷰용이라 제외."""
import base64, html, io, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "drafts"
COLORS = {"r": "#f12f22", "p": "#f02c8c", "g": "#00a350", "bl": "#0076c8", "o": "#ff9c23"}
ALIGN = "left"
LINE = 22
PHOTOS = ROOT / "photos" / "jeonju" / "blur"
RESEARCH_DIR = str(ROOT / "data" / "research" / "jeonju")
CROP, NOCROP, ROTATE = {}, set(), {}
NDS_QUERY = ""
CATEGORY = "먹보여행"
NO_PLACE = True
TEMPLATE_ID = "T1"
TARGET_CHARS = 2665
STORE = "전주감자탕뼈해장국"
MENU_KW = "뼈해장국"
THUMB_FILE = "drafts/thumbs/final/전주감자탕뼈해장국_썸네일.jpg"
MEMO = {"동행": "남편과 저녁", "주문": "뼈해장국 2그릇 (22,000원)", "국물": "진하고 칼칼, 깔끔·시원",
        "고기·우거지": "살이 쏙 발라짐, 고기 양 많음, 우거지 듬뿍", "붐빔": "거의 만석, 바로 앉음",
        "먹는 법": "고기 소스 찍먹, 깍두기랑 같이", "아쉬운 점": "없음", "재방문": "무조건", "한마디": "살이 쏙쏙, 우거지 듬뿍"}
MAIN_KW = "까치산 맛집"
SUB_KWS = ["화곡동 뼈해장국", "까치산역 감자탕", "강서구 해장국"]

TITLE = "[까치산 맛집 전주감자탕뼈해장국] 뼈해장국 11,000원 24시간, 살 쏙쏙 우거지 듬뿍!"

B = [
    ("img", ["THUMB"]),
    ("p", "안녕하세요 여러분, 은똥잉이에요! 🙋‍♀️"),
    ("p", "일요일 저녁에 남편이랑 까치산 맛집 [[r:전주감자탕뼈해장국]]에 다녀왔어요. 🍲"),
    ("p", "뼈해장국 두 그릇을 시켰는데, 살이 쏙쏙 발라지고 우거지가 듬뿍이었답니다! 😋"),
    ("p", "까치산역 감자탕 집으로 오래 알려진 곳이랍니다."),
    ("q", "전주감자탕뼈해장국 / 뼈해장국 11,000원 · 24시간 영업"),
    ("bubble", "미리보기"),
    ("img", ["0740", "0746", "0745", "0752"]),

    ("hq", "📍 까치산 맛집 전주감자탕뼈해장국 / 위치·영업시간·주차"),
    ("img", ["0729"]),
    ("p", "노란 간판에 빨간 글씨로 '전주 뼈해장국'이 큼직하게 적혀 있어요. 💛"),
    ("p", "옆 세로 간판에도 '전주 뼈해장국'이 있어서 멀리서도 잘 보이더라고요."),
    ("p", "간판 아래쪽에는 '원조 뼈해장국 전문'이라는 글씨도 보였답니다."),
    ("p", "가게 앞에는 파란 상자와 커다란 항아리들이 줄지어 놓여 있었죠. 🏺"),
    ("img", ["0730"]),
    ("p", "빨간 글씨로 '출입문'이라고 적힌 유리문으로 들어가면 된답니다. 🚪"),
    ("p", "문에는 '24시간 포장합니다'라는 안내가 붙어 있었죠."),
    ("p", "옆 유리에도 '뼈해장국', '포장됨' 글씨가 큼직하게 붙어 있더라고요."),
    ("info", ["📌 매장 정보", "🏠 상호: 전주감자탕뼈해장국", "🗺 주소: 서울 강서구 강서로5길 10, 1층", "🚇 위치: 까치산역 근처",
              "⏰ 영업: 24시간", "🚗 주차: 전용 주차장 없음", "📅 방문: 12/6(일) 저녁 6시쯤"]),
    ("p", "까치산역에서 가까워서 걸어가기 편한 곳이에요. 🚇"),
    ("p", "까치산 맛집 중에서도 역 근처라 찾아가기 쉬운 편이랍니다."),
    ("p", "가게 전용 주차장은 없으니 대중교통을 추천드려요."),
    ("p", "매장은 [[B:거의 만석]]이었는데, 저희는 기다리지 않고 바로 앉았답니다! 🙌"),

    ("hq", "🏠 30년 전통 감자탕집 / 셀프 반찬바"),
    ("img", ["0731", "0732"]),
    ("p", "안에는 긴 원목 테이블과 나무 의자가 쭉 놓여 있답니다. 🪑"),
    ("p", "테이블 가운데에는 감자탕 냄비를 올리는 둥근 화구가 있더라고요."),
    ("p", "기둥 위쪽에는 TV가 걸려 있어서 밥 먹으면서 보기 좋겠더라고요. 📺"),
    ("p", "일요일 저녁인데도 테이블마다 손님이 정말 꽉 차 있었죠. 👨‍👩‍👧"),
    ("p", "테이블마다 삼삼오오 둘러앉은 손님들로 북적였어요."),
    ("p", "벽에는 달력이랑 메뉴판, 선풍기가 걸려 있어서 동네 오래된 식당 느낌이 물씬 나더라고요."),
    ("p", "이 자리에서 [[B:30년 넘게]] 감자탕과 뼈해장국을 끓여 온 오래된 집이랍니다. 🏅"),
    ("img", ["0739"]),
    ("p", "주방 위에는 노란 바탕의 '포장해 드립니다' 현수막이 크게 걸려 있답니다. 🥡"),
    ("p", "현수막 아래에는 국내산 돼지 뼈만 쓴다는 문구가 적혀 있죠. 🐷"),
    ("p", "주방 창 옆에는 소주·맥주 가격표와 원산지 표시판도 붙어 있더라고요."),
    ("p", "포장할 때는 공깃밥이 따로라는 안내도 있었답니다."),
    ("p", "일회용 수저·젓가락은 쓰지 않는다고 하니 참고하세요."),
    ("img", ["0734"]),
    ("img", ["0735", "0736"]),
    ("img", ["0737", "0738"]),
    ("p", "반찬 추가는 [[B:셀프]]예요! 🥢"),
    ("p", "기둥 앞 반찬바에서 깍두기, 풋고추, 장을 직접 덜어 오면 된답니다."),
    ("p", "반찬통 옆에 집게와 수저통까지 모여 있어서 한 번에 챙기기 편하죠."),
    ("p", "'깍두기 국물 붓지 마세요'라는 안내가 있으니 건더기만 담아 주세요. 😉"),
    ("p", "드실 만큼만 담아 남김없이 드셔 달라는 안내문도 붙어 있더라고요. 🙏"),
    ("p", "남은 깍두기는 절대 다시 쓰지 않는다는 안내도 함께 있었답니다."),

    ("hq", "📋 전주감자탕뼈해장국 메뉴 & 가격 / 식사·주류"),
    ("img", ["0733"]),
    ("menu", "🍲 [[y:식사]]", [("[[p:뼈해장국: 11,000원]]", {"b": 1}), "우거지해장국: 11,000원", "감자탕: 대 52,000원 / 중 46,000원", "볶음밥: 4,000원 (2인부터)", "공깃밥: 1,000원"]),
    ("menu", "🍺 [[y:주류·음료]]", ["소주·맥주: 5,000원", "청하: 6,000원 / 막걸리: 4,000원", "음료수: 2,000원"]),
    ("p", "메뉴가 딱 일곱 줄이라 고민할 게 별로 없답니다. 😆"),
    ("p", "메뉴판 아래에는 '우거지 추가 없습니다'라고 적혀 있죠. 📝"),
    ("p", "저희는 뼈해장국 두 그릇을 시켜서 [[B:22,000원]]이 나왔답니다. 🧾"),
    ("p", "감자탕은 대·중 두 가지라 여럿이 가면 볶음밥까지 곁들이기 좋겠더라고요."),
    ("p", "24시간 문을 여니 강서구 해장국 집 찾을 때 시간 걱정이 없겠더라고요."),

    ("hq", "😋 전주감자탕뼈해장국 뼈해장국 / 솔직 후기"),
    ("p", "오늘 주문한 메뉴는 [[p:뼈해장국 2그릇]]이에요!", {"b": 1}),
    ("img", ["0752"]),
    ("p", "뚝배기 두 개에 공깃밥, 깍두기, 풋고추, 장, 소스까지 한 상이 차려졌죠. 🍚"),
    ("p", "뚝배기는 검은 받침에 하나씩 올려져 나온답니다."),
    ("p", "다 먹은 뼈를 담는 큰 그릇도 같이 나왔답니다. 🦴"),

    ("h", "1. 뼈해장국 (11,000원)"),
    ("img", ["0740"]),
    ("img", ["0741.gif"]),
    ("p", "뚝배기가 보글보글 끓는 채로 나왔답니다! ♨️"),
    ("p", "위에 우거지가 수북하게 올라가 있고, 그 아래로 큼직한 뼈가 숨어 있더라고요."),
    ("p", "전주감자탕뼈해장국 뼈해장국은 처음 받았을 때부터 그릇이 넘칠 듯 꽉 차 있었죠."),
    ("p", "🍲 국물: [[r:진하고 칼칼해요]]!", {"b": 1}),
    ("p", "그런데 뒷맛은 [[B:깔끔하고 시원]]한 국물이었어요. 😌"),
    ("img", ["0743", "0744"]),
    ("p", "🥬 우거지: [[r:정말 듬뿍]] 들어 있답니다!", {"b": 1}),
    ("p", "젓가락으로 들어 올리면 부드러운 우거지가 진짜 길게 딸려 올라오죠."),
    ("p", "우거지 추가는 안 되지만 처음부터 넉넉해서 전혀 아쉽지 않았어요. 👍"),
    ("img", ["0745", "0746"]),
    ("p", "🍖 고기: [[r:살이 쏙쏙 발라져요]]!", {"b": 1}),
    ("p", "뼈 사이사이에 붙은 살까지 정말 잘 떨어지더라고요."),
    ("p", "젓가락만 대도 뼈에서 살이 쏙 떨어져서 먹기 편했답니다. 😆"),
    ("p", "뼈도 크고 [[B:고기 양이 많아서]] 앞접시에 덜어 놓으니 한가득이었죠."),
    ("p", "✨살이 쏙쏙, 우거지 듬뿍✨"),
    ("p", "전주감자탕뼈해장국 뼈해장국은 고기랑 우거지 둘 다 푸짐한 게 매력이에요!"),
    ("img", ["0742.gif"]),

    ("hq", "🥢 이렇게 먹어 보세요 / 소스 찍먹 & 깍두기"),
    ("img", ["0751", "0749"]),
    ("p", "발라낸 고기는 [[B:노란 소스에 콕 찍어]] 먹었답니다! 💛"),
    ("p", "그냥 먹어도 좋지만 소스에 찍어 먹는 방법도 꼭 해 보세요. 😋"),
    ("img", ["0750", "0748"]),
    ("p", "그리고 해장국 한 숟갈에 깍두기 하나! 🥢"),
    ("p", "✨해장국엔 깍두기✨"),
    ("p", "깍두기랑 같이 먹으니 진짜 잘 어울리더라고요."),
    ("p", "풋고추와 장도 반찬바에서 더 가져다 먹을 수 있답니다. 🌶"),
    ("img", ["0747"]),
    ("p", "뼈해장국에 공깃밥이 같이 나와서 밥은 따로 시키지 않아도 된답니다. 🍚"),
    ("p", "공깃밥은 스테인리스 공기에 소복하게 담겨 나와요."),

    ("hr",),
    ("hq", "✨ 전주감자탕뼈해장국 솔직 총평 / 좋았던 점"),
    ("p", "📌 좋았던 점", {"b": 1}),
    ("p", "[[bl:✔️ 진하고 칼칼한데 깔끔·시원한 국물]]\n[[bl:✔️ 살이 쏙쏙 발라지는 큰 뼈, 많은 고기 양]]\n[[bl:✔️ 우거지 듬뿍, 셀프 반찬바]]\n[[bl:✔️ 24시간 영업, 만석이어도 바로 착석]]"),
    ("p", "📌 아쉬운 점", {"b": 1}),
    ("p", "[[o:💦 딱히 없었어요. 전용 주차장이 없다고 하니 대중교통을 추천드려요.]]"),
    ("p", "📌 재방문 의사 및 총평: 🙆‍♀️🙆‍♀️🙆‍♀️🙆‍♀️🙆‍♀️", {"b": 1}),
    ("p", "살이 쏙쏙, 우거지 듬뿍인 뼈해장국이었답니다."),
    ("p", "까치산 맛집 찾으시는 분들께 정말 추천드려요."),
    ("p", "화곡동 뼈해장국 찾으신다면 여기, 저는 무조건 또 갈 거예요!"),
    ("p", "이상 까치산 전주감자탕뼈해장국 다녀온 은똥잉의 솔직후기였습니다! 🤍"),
]

TAGS = "#까치산맛집 #전주감자탕뼈해장국 #화곡동뼈해장국 #까치산역감자탕 #강서구해장국 #화곡동맛집 #까치산역맛집 #강서구맛집 #뼈해장국 #뼈해장국맛집 #감자탕맛집 #24시해장국 #화곡동감자탕 #우거지해장국 #노포맛집 #해장국맛집"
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
    return f"""<title>전주감자탕뼈해장국 초안</title>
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
<div class="meta">은똥잉 · 2026. 12. 6. 방문</div>
{chr(10).join(parts)}
<div class="tags">{tags}</div>
</div>"""


def build_md():
    out = [f"# {TITLE}", ""]
    for blk in B:
        k = blk[0]
        if k == "img":
            out.append(" ".join(f"![IMG_{n}](../photos/jeonju/blur/IMG_{n}.jpg)" for n in blk[1]))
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
    (OUT / "jeonju.html").write_text(build_html())
    (OUT / "jeonju.md").write_text(build_md())
    lines = [l for b in B if b[0] == "p" for l in plain(b[1]).split("\n")]
    print("ok", (OUT / "jeonju.html").stat().st_size // 1024, "KB",
          "| emoji", sum(len(EMO.findall(l)) for l in lines),
          "| lines w/ emoji %.0f%%" % (100 * sum(1 for l in lines if EMO.search(l)) / len(lines)),
          "| chars", sum(len(plain(b[1])) for b in B if b[0] == "p"))
