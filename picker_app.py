from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="모두의 랜덤 픽",
    page_icon="🎲",
    layout="wide",
)


def main() -> None:
    picker_path = Path(__file__).resolve().with_name("picker.html")
    if not picker_path.is_file():
        st.error("picker.html 파일이 없어 랜덤 픽을 불러올 수 없습니다.")
        st.stop()

    picker_html = picker_path.read_text(encoding="utf-8")
    picker_html = picker_html.replace(
        '<a class="brand" href="./index.html">',
        '<a class="brand" href="#page-title">',
    )
    picker_html = picker_html.replace(
        '<a class="back-link" href="./index.html">← 포트폴리오</a>',
        "",
    )
    components.html(picker_html, height=1450, scrolling=True)


if __name__ == "__main__":
    main()
