import random

import streamlit as st

st.set_page_config(page_title="오늘의 점심 룰렛", page_icon="🍱")
st.title("중앙고 오늘의 점심 & 행운 룰렛")
mood = st.radio("오늘 기분은?", ["피곤함", "보통", "최고"])
menus = ["돈가스", "잔치국수", "김치볶음밥", "제육덮밥", "떡볶이"]
cheers = ["오늘도 충분히 잘하고 있어요!", "작은 한 걸음이 큰 변화를 만들어요!", "맛있는 점심 먹고 힘내요!"]
colors = ["라벤더 💜", "하늘색 💙", "민트색 💚", "노란색 💛", "분홍색 🩷"]

if st.button("오늘의 추천 뽑기!", type="primary"):
    results = [
        ("🍱 추천 메뉴", random.choice(menus)),
        ("💬 응원 한마디", random.choice(cheers)),
        ("🎨 행운의 색깔", random.choice(colors)),
    ]
    st.subheader(f"{mood}인 오늘의 행운 결과")
    cards = st.columns(3)
    for column, (label, result) in zip(cards, results):
        with column:
            with st.container(border=True):
                st.markdown(f"#### {label}")
                st.write(result)
    st.balloons()
