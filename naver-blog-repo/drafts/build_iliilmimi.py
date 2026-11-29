"""일일미미 마곡 케이스퀘어점 (2번 폴더, 11/15 일 점심, 가족 모임 4~6명). 내돈내산(영수증 리뷰 4점 등록함, 카드는 사용자가 직접). 템플릿 T3.
사진 자르지 않음, 장소 지도 없음."""
import base64, html, io, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "drafts"
COLORS = {"r": "#f12f22", "p": "#f02c8c", "g": "#00a350", "bl": "#0076c8", "o": "#ff9c23"}
ALIGN = "left"
LINE = 22
PHOTOS = ROOT / "photos" / "iliilmimi" / "blur"
RESEARCH_DIR = str(ROOT / "data" / "research" / "iliilmimi")
CROP, NOCROP, ROTATE = {}, set(), {}
NDS_QUERY = ""
CATEGORY = "먹보여행"
NO_PLACE = True
TEMPLATE_ID = "T3"
TARGET_CHARS = 4475
STORE = "일일미미"
MEMO = {"자리": "주말 가족 외식", "매장": "음식이 빨리 나옴", "단맛": "탕수육 소스, 간짜장", "다음": "딤섬·샤오롱바오", "동행": "가족 모임(4~6명)", "계기": "모임 장소로 찾아서", "최고": ["등심 탕수육", "갓볶은 간짜장"],
        "탕수육": "고기가 두툼하고 부드러움", "간짜장": "불맛이 살아 있음, 달걀프라이가 좋음", "크림새우·짬뽕": "둘 다 맛있음",
        "만두·볶음밥": "새우볶음밥 맛있음, 아이들이 잘 먹음", "대기": "바로 입장", "아쉬움": "전반적으로 단맛이 있음",
        "별점": "4점, 특별한 이유 없음", "재방문": "모임 때 또 올 듯", "한마디": "간짜장은 꼭 시키기"}
MAIN_KW = "마곡 맛집"
SUB_KWS = ["일일미미", "마곡 중식 맛집", "마곡 케이스퀘어 맛집", "마곡 가족모임"]

TITLE = "[마곡 맛집 일일미미] 간짜장은 꼭 시키세요! 케이스퀘어 가족 모임 중식, 주차 팁"

B = [
    ("img", ["20261115_114922"]),
    ("p", "마곡 맛집 중에서 가족 모임 장소 고를 때 제일 고민되는 게 뭔지 아세요? 🤔 어른들 입맛도 맞추고 아이들도 잘 먹을 메뉴가 있어야 한다는 거죠! 😂", {"keep": 1}),
    ("p", "이번 주말 가족 외식은 [[r:마곡 중식 맛집]]으로 정했는데요, 마곡 케이스퀘어 맛집으로 소문난 [[B:일일미미]]에 다녀왔답니다. 🏢 일요일 점심에 가족 4~6명이 모여서 메뉴를 무려 일곱 가지나 시켰죠. 🥢", {"keep": 1}),
    ("p", "먹어 보고 나니 제일 먼저 드리고 싶은 말은 딱 하나예요. [[B:간짜장은 꼭 시키세요!]]", {"b": 1}),

    ("hq", "📍 마곡 맛집 일일미미 / 위치·영업시간·주차·예약 정보"),
    ("img", ["20261115_112122"]),
    ("p", "케이스퀘어 마곡 건물 안에 있는데 금빛 '日日美味 일일미미' 간판이 멀리서도 잘 보여요. ✨ 간판 옆에 큼직한 짜장 문구가 같이 붙어 있는데 이게 이 집 대표 메뉴랍니다. 🍝 마곡 맛집 찾다 보면 한 번쯤 들어 보셨을 그 간짜장이죠!", {"keep": 1}),
    ("img", ["20261115_112129", "20261115_112200"]),
    ("p", "입구 앞 배너랑 화면에도 간짜장이랑 진한 고기 짬뽕이 큼직하게 나와 있더라고요. 들어가기 전부터 메뉴 반은 정해졌죠. 😆 다른 분들 후기를 보니 여긴 일반 짜장 없이 [[B:간짜장이랑 유니짜장]]만 내는 짜장 특화 집이라고 하더라고요. 그만큼 짜장에 자신 있다는 뜻이겠죠? 😏", {"keep": 1}),
    ("p", "🏠 상호: 일일미미 마곡 케이스퀘어점", {"b": 1}),
    ("p", "🗺 주소: 서울 강서구 마곡중앙로 105-7 케이스퀘어 마곡 B동 B204-1호 (영수증 기준)", {"b": 1}),
    ("p", "🚇 위치: 마곡나루역 5번 출구에서 걸어서 약 300m", {"b": 1}),
    ("p", "⏰ 영업: 매일 11:00~21:00 / 브레이크타임 15:00~17:00 / 라스트오더 14:30·20:30 (11월 방문 기준, 방문 전 확인 추천)", {"b": 1}),
    ("p", "🚗 주차: 케이스퀘어 건물 주차 지원", {"b": 1}),
    ("p", "📝 예약: 네이버 예약 가능, 룸 좌석도 있어요", {"b": 1}),
    ("img", ["20261115_112151", "20261115_112155"]),
    ("p", "저희는 오전 11시 20분쯤 도착했는데 [[B:기다림 없이 바로 입장]]했답니다. 🙌 주말 점심엔 손님이 몰린다는 얘기가 많으니 모임이면 오픈 시간 맞춰 가거나 네이버 예약을 해 두시는 걸 추천해요! ⏰ 주차는 건물 지하 주차장을 쓰면 되는데, 신축 건물이라 주차 공간이 여유 있다는 후기가 많더라고요. 🚗 가족끼리 차 한 대로 움직이기에도 편하겠죠? 차가 없으시면 마곡나루역 5번 출구에서 300m 정도라 지하철로 오셔도 금방이랍니다. 🚇 브레이크타임이 오후 3시부터 5시까지라 늦은 점심이면 시간 꼭 확인하고 가세요.", {"keep": 1}),

    ("hq", "🏠 넓고 깔끔한 매장 / (바 좌석·테이블석·아치형 공간)"),
    ("img", ["20261115_112215", "20261115_112222"]),
    ("p", "안으로 들어가면 생각보다 훨씬 넓어서 깜짝 놀랐답니다. 😲 창가 쪽으로 바 좌석이 길게 이어져 있고 안쪽엔 4인 테이블이 줄지어 있답니다. 🪑", {"keep": 1}),
    ("img", ["20261115_112226", "20261115_112233"]),
    ("p", "한쪽엔 아치형으로 꾸며진 공간도 있는데 조명이 은은해서 분위기가 꽤 세련됐답니다. ✨ 다른 분들 후기를 보니 6인 룸도 있고 룸 두 개를 이어서 최대 12명까지 쓸 수 있다고 하니, 인원이 많은 모임이면 예약할 때 룸을 물어보세요. 테이블 간격도 여유로워서 여럿이 앉아도 답답하지 않더라고요. 마곡 가족모임이나 회식 장소로 딱이겠다 싶었죠. 👨‍👩‍👧‍👦 아이 데려가시는 분들은 매장에 아기의자도 준비돼 있다고 하니 미리 말씀드리면 편하답니다. 👶", {"keep": 1}),
    ("img", ["20261115_113330", "20261115_113343"]),
    ("p", "자리에 앉으면 단무지랑 김치 같은 기본 찬이 나오죠. 🥬 중식집엔 역시 단무지가 있어야 든든하죠! 🥢 그리고 하나 더 좋았던 건 [[B:음식이 정말 빨리 나왔다는 것]]! 일곱 가지나 시켰는데도 오래 기다리지 않아서 배고픈 아이들이 보채기 전에 상이 차려졌어요. 😮‍💨", {"keep": 1}),

    ("hq", "📋 일일미미 메뉴 & 가격 / (식사류·튀김류·딤섬·요리류)"),
    ("img", ["20261115_112139", "20261115_112143", "20261115_112147"]),
    ("p", "메뉴판이 식사류, 튀김류, 딤섬, 요리류로 나뉘어 있어서 보기 편하더라고요. 📖 사진이 큼직하게 같이 있어서 처음 가도 고르기 어렵지 않았답니다. 👀 짜장만 해도 간짜장, 고추 간짜장, 소고기 유니짜장까지 골라 먹을 수 있어서 짜장 좋아하는 분들한텐 고민되는 메뉴판이죠. 😆", {"keep": 1}),
    ("menu", "🍜 [[y:식사류]]", [("[[p:간짜장: 10,000원]]", {"b": 1}), "고추 간짜장: 11,000원", "100% 소고기 유니짜장: 10,000원", ("[[p:진한 고기 짬뽕: 12,000원]]", {"b": 1}), "삼선 짬뽕: 14,000원", ("[[p:새우 볶음밥: 12,000원]]", {"b": 1}), "게살 볶음밥: 15,000원", "마파두부밥: 13,000원 / 잡채밥: 12,000원"]),
    ("menu", "🍤 [[y:튀김류]]", [("[[p:등심 탕수육: 중 28,000원 / 대 38,000원]]", {"b": 1}), "깐풍기·유린기: 각 30,000원", "칠리새우: 32,000원", ("[[p:크림새우: 32,000원]]", {"b": 1})]),
    ("menu", "🥟 [[y:딤섬]]", ["딤섬 플래터(10pcs): 24,000원", "샤오롱바오(4pcs): 7,500원", "하가우(4pcs): 8,500원", ("[[p:수제 동파육 왕군만두(5pcs): 15,000원]]", {"b": 1})]),
    ("menu", "🍲 [[y:요리류]]", ["동파육: 48,000원", "어향동고: 38,000원", "팔보채·양장피: 각 35,000원", "유산슬: 32,000원"]),
    ("p", "요리류는 동파육이 48,000원으로 제일 비싸고 팔보채·양장피가 35,000원이라, 어른들 위주 모임이면 요리 하나에 식사 메뉴를 곁들이는 조합도 괜찮아 보였어요. 🍲 저희는 이번엔 튀김류랑 식사류 위주로 골랐답니다.", {"keep": 1}),
    ("p", "저희는 등심 탕수육(대), 크림새우, 간짜장, 진한 고기 짬뽕, 수제 동파육 왕군만두, 새우 볶음밥 두 개에 음료까지 시켜서 [[B:총 133,000원]]이 나왔답니다. 💳", {"keep": 1}),
    ("p", "요리류가 3만 원대라 싸다고는 못 하지만 가족 여럿이 나눠 먹으니 1인당으로 치면 나쁘지 않았답니다. 👍 그리고 후기들을 보니 [[B:공기밥 추가가 무료]]라고 하더라고요. 🍚 짜장 소스나 짬뽕 국물이 남으면 공기밥 하나 받아서 짜장밥, 짬뽕밥으로 마무리해도 좋겠죠?", {"keep": 1}),

    ("hq", "😋 오늘 주문한 메뉴 / 하나씩 솔직 후기"),
    ("p", "오늘 주문한 메뉴는 [[p:등심 탕수육, 크림새우, 간짜장, 진한 고기 짬뽕, 왕군만두, 새우 볶음밥]]이에요!", {"b": 1}),
    ("p", "🍤 [[y:등심 탕수육]] (대 38,000원)", {"b": 1}),
    ("img", ["9819"]),
    ("p", "제일 맛있었던 메뉴 첫 번째! 등심 탕수육은 ✨고기가 두툼하고 정말 부드러웠답니다✨.", {"b": 1}),
    ("p", "한 조각 씹으면 튀김 안에 등심이 꽉 차 있어서 먹는 내내 고기를 먹는 느낌이 확실하더라고요. 여럿이 나눠 먹어도 한 조각 한 조각이 든든했죠. 🥰 튀김옷이 두껍지 않아서 고기 맛이 먼저 느껴지는 것도 좋았답니다. 😋 다만 소스는 단맛이 조금 있는 편이라, 새콤달콤보다 덜 단 탕수육을 좋아하시면 소스는 찍먹으로 조금씩 드셔 보세요.", {"keep": 1}),

    ("p", "🍝 [[y:간짜장]] (10,000원)", {"b": 1}),
    ("img", ["9821", "20261115_114922"]),
    ("p", "그리고 대망의 간짜장! 이 집 이름을 걸고 내놓는 대표 메뉴답게 [[r:불맛이 제대로]] 살아 있었답니다. 🔥", {"b": 1}),
    ("p", "이름처럼 갓 볶아 나와서 그런지 불향이 확 느껴지고 위에 올라간 달걀프라이가 또 신의 한 수예요. 노른자를 톡 터뜨려서 같이 비벼 먹으면 더 맛있답니다! 🍳 면에 짜장 소스가 고루 묻도록 쓱쓱 비비면 윤기가 자르르 돌아서 보기만 해도 침이 고이죠. 🤤", {"keep": 1}),
    ("p", "간짜장도 살짝 달달한 편이었는데 불맛이 워낙 좋아서 저는 금방 비웠답니다. 😅 다음에 누가 일일미미 간다고 하면 저는 무조건 이렇게 말할 거예요. 다른 건 몰라도 간짜장은 꼭 시키라고요! 💯", {"keep": 1}),

    ("p", "🦐 [[y:크림새우]] (32,000원)", {"b": 1}),
    ("img", ["20261115_114500", "9817", "9818"]),
    ("p", "통통한 새우튀김에 하얀 크림소스가 듬뿍 덮여 나와요. 크림새우도 정말 맛있었답니다. 🤤 아이들도 어른들도 젓가락이 자주 가는 메뉴라 여럿이 가면 하나쯤 시켜 볼 만하죠. 🦐", {"keep": 1}),

    ("p", "🍜 [[y:진한 고기 짬뽕]] (12,000원)", {"b": 1}),
    ("img", ["20261115_114855"]),
    ("p", "빨간 국물에 고기가 듬뿍 올라간 짬뽕이랍니다. 🌶 짬뽕도 맛있었어요! 간짜장이랑 짬뽕을 같이 시켜서 나눠 먹으니 짜장 vs 짬뽕 고민할 필요가 없었죠. 😎 여럿이 가면 이렇게 하나씩 시켜서 덜어 먹는 게 제일 좋은 방법인 것 같아요.", {"keep": 1}),

    ("p", "🥟 [[y:왕군만두 & 새우 볶음밥]]", {"b": 1}),
    ("img", ["20261115_114205"]),
    ("p", "수제 동파육 왕군만두는 이름처럼 큼직한 군만두가 다섯 개 나와요. 겉이 노릇하게 구워져서 보기만 해도 먹음직스럽더라고요. 😍", {"keep": 1}),
    ("img", ["9820", "9822"]),
    ("p", "새우 볶음밥도 맛있었는데요, 특히 [[B:아이들이 정말 잘 먹었어요]]. 아이 있는 가족 모임이라면 볶음밥은 하나쯤 꼭 시키시길 추천해요! 👶", {"keep": 1}),
    ("img", ["9823", "9824", "9825"]),
    ("p", "일곱 가지 메뉴를 한 상에 펼쳐 놓으니 진짜 잔칫상이 따로 없었어요. 가족들이랑 이것저것 나눠 먹는 재미가 쏠쏠했답니다. 🎉 다음 모임 때는 이번에 못 먹어 본 딤섬이랑 샤오롱바오도 꼭 시켜 보려고요. 메뉴판에 딤섬 플래터(10pcs) 24,000원, 샤오롱바오(4pcs) 7,500원이 있어서 여럿이 하나씩 맛보기 좋아 보였어요! 🥟", {"keep": 1}),

    ("hq", "💡 일일미미 가족 모임 / 꿀팁 정리"),
    ("p", "1️⃣ 간짜장은 꼭 시키세요. 불맛 나는 간짜장이 이 집 대표 메뉴랍니다.\n2️⃣ 여럿이 가면 등심 탕수육은 대 사이즈로! 고기가 두툼해서 인기 만점이었어요.\n3️⃣ 아이와 함께라면 새우 볶음밥을 추천해요.\n4️⃣ 주말엔 오픈 시간에 맞춰 가거나 네이버 예약을 해 두면 마음이 편해요.\n5️⃣ 케이스퀘어 건물 주차 지원이 돼서 차 가져가기도 괜찮아요.\n8️⃣ 공기밥 추가가 무료라고 하니 짜장 소스 남으면 짜장밥으로 마무리!\n9️⃣ 15:00~17:00는 브레이크타임이라 늦은 점심이면 시간을 꼭 확인하고 가세요. ⏰\n6️⃣ 단맛이 조금 있는 편이라 덜 단 맛을 좋아하시면 탕수육 소스는 찍먹 추천!\n7️⃣ 음식이 빨리 나와서 아이 동반 가족 모임에도 부담이 덜해요."),

    ("hr",),
    ("hq", "📋 마곡 중식 맛집 일일미미 / 솔직 총평"),
    ("p", "✨ 좋았던 점", {"b": 1}),
    ("p", "[[bl:✨ 불맛 살아 있는 간짜장과 고소한 달걀프라이]]\n[[bl:✨ 고기가 두툼하고 부드러운 등심 탕수육]]\n[[bl:✨ 크림새우·짬뽕·새우 볶음밥까지 메뉴가 고루 맛있음]]\n[[bl:✨ 넓은 매장이라 가족 모임하기 좋음]]\n[[bl:✨ 일곱 가지를 시켜도 음식이 빨리 나옴]]"),
    ("p", "✨ 아쉬웠던 점", {"b": 1}),
    ("p", "[[o:💵 전반적으로 단맛이 조금 있는 편이에요. 특히 탕수육 소스랑 간짜장이 달달한 쪽이라 단 걸 안 좋아하시면 참고하세요.]]"),
    ("p", "✨ 재방문 의사: 모임 때 또 올 것 같아요! 🙆‍♀️🙆‍♀️🙆‍♀️", {"b": 1}),
    ("p", "마곡 맛집 찾으시는 분들, 주말 가족 외식 장소로 일일미미 어떠세요? 🥢 다음엔 저도 딤섬 먹으러 또 갈게요. 간짜장이랑 탕수육 꼭 드셔 보세요! 🫶", {"keep": 1}),
    ("p", "별점을 매기자면 저는 [[B:4점]]이에요. ⭐ 특별한 이유가 있는 건 아니고, 가족 모임으로 다 같이 맛있게 먹고 온 날이라 그 정도면 충분했답니다. 😊", {"keep": 1}),
]

TAGS = "#마곡맛집 #일일미미 #마곡중식맛집 #일일미미마곡 #마곡케이스퀘어맛집 #마곡가족모임 #마곡나루역맛집 #마곡간짜장 #등심탕수육 #크림새우 #마곡중국집 #케이스퀘어마곡 #마곡단체모임 #강서구중식 #마곡짬뽕 #마곡주말점심"

INLINE = re.compile(r"\[\[(r|p|y|g|bl|o|B|u|i):(.+?)\]\]", re.S)
EMO = re.compile(r'(?:[\U0001F300-\U0001FAFF☀-➿⭐⭕⌚-⏿](?:️)?(?:‍[\U0001F300-\U0001FAFF☀-➿](?:️)?)*)')


def plain(t):
    return INLINE.sub(lambda m: m.group(2), t)


def load(n):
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
