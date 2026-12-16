"""Streamlit version of the Central High School portfolio."""

from html import escape

import streamlit as st


st.set_page_config(
    page_title="중앙고등학교 | 진학 포트폴리오",
    page_icon="🎓",
    layout="wide",
)

PROJECTS = [
    {
        "category": "웹·코딩",
        "title": "나의 진학 포트폴리오",
        "summary": "관심 분야와 탐구 활동을 한눈에 보여주는 웹페이지를 만들었습니다.",
        "tools": "HTML · CSS · JavaScript",
        "icon": "💻",
        "motivation": "관심 분야와 활동 기록을 보기 쉽게 정리하고 싶었습니다.",
        "process": "페이지 구조를 설계하고 반응형 카드, 메뉴, 테마 전환 기능을 구현했습니다.",
        "reflection": "사용자 관점에서 정보를 구조화하고 작은 기능을 끝까지 연결하는 경험을 했습니다.",
    },
    {
        "category": "교과탐구",
        "title": "급식 잔반 데이터 탐구",
        "summary": "급식 잔반 기록을 정리해 줄일 수 있는 방법을 탐색합니다.",
        "tools": "스프레드시트 · 데이터 분석 · 차트",
        "icon": "🍽️",
        "motivation": "학교에서 실천할 수 있는 환경 보호 방법을 찾고자 했습니다.",
        "process": "날짜별 잔반 기록을 모아 항목별로 분류하고 변화 양상을 비교합니다.",
        "reflection": "자료를 일정한 기준으로 모아야 의미 있는 비교와 제안이 가능합니다.",
    },
    {
        "category": "교과탐구",
        "title": "생활 속 센서 실험 기록",
        "summary": "센서 측정값을 기록해 조건에 따른 변화를 살펴봅니다.",
        "tools": "Python · 센서 · 그래프",
        "icon": "🧪",
        "motivation": "주변 현상을 측정 가능한 데이터로 살펴보고 싶었습니다.",
        "process": "측정 조건을 정하고 반복 기록을 모아 표와 그래프로 비교합니다.",
        "reflection": "반복 측정과 변인 통제가 결과 해석에 중요하다는 점을 배웠습니다.",
    },
    {
        "category": "동아리",
        "title": "생성형 AI 아이디어 실험",
        "summary": "Ollama를 활용해 질문 설계에 따른 답변 차이를 비교합니다.",
        "tools": "Ollama · 프롬프트 · 기록",
        "icon": "🤝",
        "motivation": "생성형 AI의 답변이 질문 방식에 따라 달라지는지 알아보고 싶었습니다.",
        "process": "같은 주제에 여러 질문을 만들고 응답의 정확성과 유용성을 비교합니다.",
        "reflection": "AI 답변의 근거를 확인하고 비판적으로 평가해야 함을 배웠습니다.",
    },
]

BOOKS = [
    {
        "title": "팩트풀니스",
        "author": "한스 로슬링 · 올라 로슬링 · 안나 로슬링 뢴룬드",
        "quote": "[독서 후 원문에서 핵심 문장을 직접 인용해 입력]",
        "connection": "데이터를 바탕으로 문제를 정확히 이해하는 태도와 연결됩니다.",
    },
    {
        "title": "클린 코드",
        "author": "로버트 C. 마틴",
        "quote": "[독서 후 원문에서 핵심 문장을 직접 인용해 입력]",
        "connection": "읽기 쉽고 유지하기 좋은 소프트웨어를 만드는 기준을 탐구합니다.",
    },
    {
        "title": "코스모스",
        "author": "칼 세이건",
        "quote": "[독서 후 원문에서 핵심 문장을 직접 인용해 입력]",
        "connection": "근거를 모아 질문을 검증하는 과학적 사고와 연결됩니다.",
    },
]

ACTIVITIES = [
    ("예시", "급식 잔반 줄이기 데이터 분석", "교과 탐구", "자료를 정리하고 개선 아이디어 제안"),
    ("예시", "개인 포트폴리오 웹 제작", "프로젝트", "페이지 구성 및 인터랙션 구현"),
    ("예시", "과학 탐구 실험 보고서", "탐구 활동", "측정 기록과 결과 해석"),
    ("예시", "프로그래밍 동아리 공동 활동", "동아리", "아이디어 공유 및 협업"),
]

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False
if "project_filter" not in st.session_state:
    st.session_state.project_filter = "전체"

if st.session_state.dark_mode:
    page_background = "#0f172a"
    card_background = "#1e293b"
    text_color = "#f8fafc"
    muted_color = "#cbd5e1"
    border_color = "#334155"
    accent_color = "#a5b4fc"
    soft_surface = "#312e81"
    hero_background = "linear-gradient(120deg, #312e81, #164e63)"
else:
    page_background = "#f8fafc"
    card_background = "#ffffff"
    text_color = "#0f172a"
    muted_color = "#475569"
    border_color = "#e2e8f0"
    accent_color = "#4f46e5"
    soft_surface = "#eef2ff"
    hero_background = "linear-gradient(120deg, #f3e8ff, #e0f2fe)"

st.markdown(
    f"""
    <style>
    :root {{
      --page-bg: {page_background};
      --card-bg: {card_background};
      --text: {text_color};
      --muted: {muted_color};
      --border: {border_color};
      --accent: {accent_color};
      --soft: {soft_surface};
      --hero: {hero_background};
    }}
    html {{ scroll-behavior: smooth; scroll-padding-top: 5rem; }}
    [data-testid="stAppViewContainer"] {{ background: var(--page-bg); color: var(--text); }}
    [data-testid="stHeader"] {{ background: var(--page-bg); }}
    [data-testid="stMain"] {{ color: var(--text); }}
    .block-container {{ max-width: 1180px; padding-top: 1rem; }}
    h1, h2, h3, p, label {{ color: var(--text); }}
    .topnav {{
      position: sticky; top: 0; z-index: 20; display: flex; justify-content: space-between;
      align-items: center; gap: 1rem; padding: 1rem 1.4rem; margin-bottom: 1rem;
      border-bottom: 1px solid var(--border); background: var(--card-bg);
    }}
    .topnav a {{ color: var(--muted); text-decoration: none; margin-left: 1rem; white-space: nowrap; }}
    .topnav a:hover {{ color: var(--accent); }}
    .logo {{ color: var(--text) !important; font-weight: 700; font-size: 1.1rem; }}
    .hero {{
      padding: 5rem 1.5rem; margin: 1.5rem 0; border-radius: 1.5rem;
      text-align: center; background: var(--hero);
    }}
    .hero h1 {{ font-size: clamp(2rem, 5vw, 3.4rem); line-height: 1.2; margin: 1rem 0; }}
    .hero p {{ color: var(--muted); font-size: 1.1rem; }}
    .badge, .tag {{
      display: inline-block; padding: .3rem .75rem; border-radius: 999px;
      color: var(--accent); background: var(--soft); font-size: .88rem; font-weight: 600;
    }}
    .card {{
      height: 100%; padding: 1.35rem; margin-bottom: 1rem; border: 1px solid var(--border);
      border-radius: 1rem; background: var(--card-bg); transition: transform .2s, box-shadow .2s;
    }}
    .card:hover {{ transform: translateY(-3px); box-shadow: 0 12px 28px #0f172a24; }}
    .card p, .muted {{ color: var(--muted); }}
    .project-banner {{
      display: grid; min-height: 7rem; place-items: center; margin: -1.35rem -1.35rem 1rem;
      border-radius: 1rem 1rem 0 0; font-size: 3rem;
      background: linear-gradient(135deg, #c4b5fd, #818cf8);
    }}
    .timeline {{ border-left: 2px solid var(--border); margin-left: .5rem; padding-left: 1.5rem; }}
    .timeline .card {{ position: relative; }}
    .timeline .card:before {{
      content: ""; position: absolute; top: 1.3rem; left: -2.05rem; width: .9rem; height: .9rem;
      border: 3px solid var(--page-bg); border-radius: 50%; background: var(--accent);
    }}
    blockquote {{ border-left: 3px solid var(--accent); color: var(--muted); padding-left: 1rem; }}
    .footer {{ text-align: center; padding: 2rem 1rem; border-top: 1px solid var(--border); }}
    [data-testid="stDataFrame"], [data-testid="stTable"] {{ background: var(--card-bg); }}
    @media (max-width: 768px) {{
      .block-container {{ padding-left: 1rem; padding-right: 1rem; }}
      .topnav {{ align-items: flex-start; flex-direction: column; padding: .8rem; }}
      .topnav nav {{ display: flex; gap: .75rem; overflow-x: auto; width: 100%; }}
      .topnav a {{ margin-left: 0; }}
      .hero {{ padding: 3rem 1rem; }}
    }}
    @media print {{
      .topnav, [data-testid="stSidebar"], [data-testid="stToolbar"],
      [data-testid="stButton"], [data-testid="stTextInput"] {{ display: none !important; }}
      body, [data-testid="stAppViewContainer"], .card {{ color: #000 !important; background: #fff !important; }}
      .card {{ border: 1px solid #444 !important; box-shadow: none !important; }}
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div id="top" class="topnav">
      <a class="logo" href="#top">중앙고 포트폴리오</a>
      <nav aria-label="주요 메뉴">
        <a href="#about">소개</a><a href="#projects">프로젝트</a>
        <a href="#roadmap">진로로드맵</a><a href="#reading">독서탐구</a>
        <a href="#activities">활동기록</a><a href="#subjects">교과 세특</a>
      </nav>
    </div>
    """,
    unsafe_allow_html=True,
)

theme_column, _ = st.columns([1, 8])
with theme_column:
    if st.button(
        "☀️ 라이트모드" if st.session_state.dark_mode else "🌙 다크모드",
        key="theme_toggle",
    ):
        st.session_state.dark_mode = not st.session_state.dark_mode
        st.rerun()

st.markdown(
    """
    <section class="hero">
      <span class="badge">중앙고등학교 바이브코딩 시작!</span>
      <h1>[심준혁]의 진로·탐구 포트폴리오</h1>
      <p>소프트웨어로 사회 문제를 해결하는 예비 개발자</p>
      <a href="#projects">프로젝트 보기</a>　<a href="#about">자기소개 요약</a>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div id="about"></div>', unsafe_allow_html=True)
st.header("나의 진로 비전 & 지원 동기")
about_left, about_right = st.columns(2)
with about_left:
    st.markdown(
        """
        <div class="card">
          <h3>나의 진로 비전 &amp; 지원 동기</h3>
          <p>소프트웨어학과 진학을 목표로, 코드로 일상의 문제를 해결하는 개발자로 성장하고 싶습니다.</p>
          <p>문제 해결과 데이터 분석을 관심 키워드로 삼아, 데이터를 읽고 유용한 서비스를 설계하겠습니다.</p>
          <p>학교의 탐구와 협업 경험을 바탕으로 책임감 있는 소프트웨어를 만들어 사회에 기여하겠습니다.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with about_right:
    st.markdown(
        """
        <div class="card">
          <h3>나의 관심 분야</h3>
          <p><strong>희망 전공</strong>　소프트웨어학과</p>
          <p><strong>핵심 관심사</strong>　문제 해결 · 데이터 분석</p>
          <p><strong>대표 기술</strong>　Python · HTML · JavaScript</p>
          <span class="tag">#문제해결</span> <span class="tag">#데이터분석</span> <span class="tag">#협업</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

stats = st.columns(3)
for column, label, amount in zip(
    stats,
    ("수행 프로젝트", "심화 탐구 보고서", "진로 연계 독서"),
    ("4건", "6편", "12권"),
):
    with column:
        st.markdown(
            f'<div class="card" style="text-align:center"><p class="muted">{label}</p>'
            f'<h2 style="color:var(--accent)">{amount}</h2></div>',
            unsafe_allow_html=True,
        )

st.markdown('<div id="subjects"></div>', unsafe_allow_html=True)
st.header("교과 세특 연계 역량")
subject_columns = st.columns(3)
for column, subject, description in zip(
    subject_columns,
    ("정보·프로그래밍", "확률과 통계", "과학 탐구 실험"),
    (
        "코드로 문제를 나누고 해결하는 역량",
        "데이터를 해석하고 근거를 찾는 역량",
        "가설을 세우고 실험으로 검증하는 역량",
    ),
):
    with column:
        st.markdown(
            f'<div class="card"><h3>{subject}</h3><p>{description}</p></div>',
            unsafe_allow_html=True,
        )

st.markdown('<div id="projects"></div>', unsafe_allow_html=True)
st.header("대표 탐구 & 바이브코딩 프로젝트")
filter_columns = st.columns(4)
for column, category in zip(filter_columns, ("전체", "웹·코딩", "교과탐구", "동아리")):
    with column:
        if st.button(
            category,
            key=f"filter_{category}",
            type="primary" if st.session_state.project_filter == category else "secondary",
            use_container_width=True,
        ):
            st.session_state.project_filter = category
            st.rerun()

visible_projects = [
    project
    for project in PROJECTS
    if st.session_state.project_filter == "전체"
    or project["category"] == st.session_state.project_filter
]
project_columns = st.columns(3)
for index, project in enumerate(visible_projects):
    with project_columns[index % 3]:
        safe_tools = " · ".join(escape(tool.strip()) for tool in project["tools"].split("·"))
        st.markdown(
            f"""
            <div class="card">
              <div class="project-banner">{project["icon"]}</div>
              <span class="tag">{escape(project["category"])}</span>
              <h3>{escape(project["title"])}</h3>
              <p>{escape(project["summary"])}</p>
              <p><strong>도구</strong>　{safe_tools}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("자세히 보기", key=f"details_{project['title']}"):
            st.session_state.selected_project = project

if "selected_project" in st.session_state:
    selected = st.session_state.selected_project

    @st.dialog(selected["title"])
    def show_project_details(project):
        st.subheader("탐구 동기")
        st.write(project["motivation"])
        st.subheader("해결 과정")
        st.write(project["process"])
        st.subheader("느낀 점")
        st.write(project["reflection"])
        if st.button("닫기", key="close_project_dialog"):
            del st.session_state["selected_project"]
            st.rerun()

    show_project_details(selected)

st.markdown('<div id="roadmap"></div>', unsafe_allow_html=True)
st.header("고교 3년 진로 성장 로드맵")
roadmap = (
    ("1학년 · 기초 탐색", "프로그래밍 기초를 익히고 다양한 분야를 경험하며 관심 주제를 찾습니다."),
    ("2학년 · 심화 탐구", "소프트웨어와 데이터 주제를 정해 탐구를 진행하고 결과를 기록합니다."),
    ("3학년 · 전공 연결", "탐구 경험을 전공 관심과 연결하고 진학 포트폴리오로 정리합니다."),
)
st.markdown('<div class="timeline">', unsafe_allow_html=True)
for year, plan in roadmap:
    st.markdown(
        f'<div class="card"><h3>{year}</h3><p>{plan}</p></div>',
        unsafe_allow_html=True,
    )
st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div id="reading"></div>', unsafe_allow_html=True)
st.header("진로 연계 독서 탐구 기록")
book_columns = st.columns(3)
for column, book in zip(book_columns, BOOKS):
    with column:
        st.markdown(
            f"""
            <div class="card">
              <h3>{escape(book["title"])}</h3>
              <p>저자: {escape(book["author"])}</p>
              <blockquote>{escape(book["quote"])}</blockquote>
              <p>{escape(book["connection"])}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown('<div id="activities"></div>', unsafe_allow_html=True)
st.header("수상 및 주요 활동 기록")
activity_query = st.text_input("활동 기록 검색", placeholder="활동명, 역할, 시기 검색")
filtered_activities = [
    row
    for row in ACTIVITIES
    if activity_query.casefold() in " ".join(row).casefold()
]
activity_rows = "".join(
    "<tr>" + "".join(f"<td>{escape(value)}</td>" for value in row) + "</tr>"
    for row in filtered_activities
)
st.markdown(
    f"""
    <div style="overflow-x:auto;border:1px solid var(--border);border-radius:12px">
      <table style="width:100%;border-collapse:collapse;background:var(--card-bg)">
        <thead><tr><th>시기</th><th>활동명</th><th>구분</th><th>역할 및 성과</th></tr></thead>
        <tbody>{activity_rows}</tbody>
      </table>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="card">
      <h3>활동 요약 예시 · 실제 수행 내용과 자료에 맞게 수정하세요</h3>
      <p><strong>동기:</strong> 급식 잔반을 줄일 방법을 찾기 위해 잔반 현황을 데이터로 살펴보고자 했다.</p>
      <p><strong>과정:</strong> 기간별 기록을 정리하고 항목에 따른 차이를 비교해 원인을 탐색했다.</p>
      <p><strong>결과:</strong> 분석 내용을 바탕으로 실천 가능한 개선 아이디어를 제안했다. (실제 수치·결과 입력)</p>
      <p><strong>배운 점:</strong> 자료를 근거로 문제를 정의하고, 실행 가능한 해결책으로 연결하는 과정을 배웠다.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="footer">중앙고등학교 | 심준혁 진학 포트폴리오</div>', unsafe_allow_html=True)
st.caption("이메일 복사 · 실제 이메일 주소로 바꾼 뒤 코드 블록의 복사 버튼을 사용하세요.")
st.code("your-email@example.com")
st.caption("실제 활동 결과와 독서 인용문도 본인의 기록으로 수정해 주세요.")
st.markdown('<p style="text-align:right"><a href="#top">↑ 맨 위로</a></p>', unsafe_allow_html=True)
