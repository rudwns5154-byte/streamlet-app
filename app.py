import os
import streamlit as st
import pandas as pd

# 🔥 기본 설정
st.set_page_config(layout="wide")

# 🔥 상태 초기화
if "page" not in st.session_state:
    st.session_state.page = "home"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# =========================
# 🔐 로그인 함수
# =========================
def admin_login():
    st.subheader("관리자 로그인")

    username = st.text_input("아이디")
    password = st.text_input("비밀번호", type="password")

    col1, col2 = st.columns([1,1])

    with col1:
        if st.button("로그인"):
            if username == "admin" and password == "1234":
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("로그인 실패")

    with col2:
        if st.button("홈으로"):
            st.session_state.page = "home"


# =========================
def admin_page():
    st.title("관리자 페이지")
    st.write("기능을 선택하세요")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("심사위원 배정", use_container_width=True):
            st.info("준비중")

    with col2:
        if st.button("심의위원 배정", use_container_width=True):
            st.info("준비중")

    with col3:
        if st.button("신청명단", use_container_width=True):
            st.session_state.show_table = True

    # 🔥 테이블 표시 + 수정 기능
    if st.session_state.get("show_table", False):
        try:
            df = pd.read_excel("결과파일.xlsx")

            st.subheader("📋 신청 명단 (수정 가능)")

            # 🔥 핵심: 수정 가능한 테이블
            edited_df = st.data_editor(
                df,
                use_container_width=True,
                height=600,
                num_rows="dynamic"  # 행 추가 가능
            )

            col_save, col_download = st.columns(2)

            # 💾 저장 버튼
            with col_save:
                if st.button("💾 저장"):
                    edited_df.to_excel("결과파일.xlsx", index=False)
                    st.success("저장 완료!")

            # 📥 다운로드 버튼
            with col_download:
                st.download_button(
                    "📥 다운로드",
                    edited_df.to_csv(index=False).encode("utf-8-sig"),
                    file_name="신청명단.csv",
                    mime="text/csv"
                )

        except Exception as e:
            st.error(f"파일 불러오기 실패: {e}")

        # ❌ 닫기 버튼
        if st.button("닫기"):
            st.session_state.show_table = False

    # 🔐 로그아웃
    if st.button("로그아웃"):
        st.session_state.logged_in = False
        st.session_state.page = "home"

# =========================
# 🏠 홈
# =========================
def home_page():
    st.title("KCL")
    st.image("1434.png", use_container_width=True)


# =========================
# 👨‍⚖️ 심사위원
# =========================
def judge_page():
    st.title("심사위원 페이지")


# =========================
# 📋 심의위원
# =========================
def review_page():
    st.title("심의위원 페이지")


# =========================
# 📊 진행현황
# =========================
def status_page():
    st.title("📊 진행현황 조회")

    school_name = st.text_input("학교 이름을 입력하세요")

    try:
        df = pd.read_excel("2025년 심의일정표(안)_1112에 복사해옴.xlsx", sheet_name="섭외현황")      # 심의대장 파일 이름 입력

        if school_name:
            filtered_df = df[
                df["학교명"].astype(str).str.contains(
                    school_name,
                    case=False,
                    na=False
                )
            ]

            st.subheader(f"🔎 검색 결과: {school_name}")

            if not filtered_df.empty:
                st.dataframe(filtered_df, use_container_width=True, height=500)
            else:
                st.warning("검색 결과가 없습니다.")
        else:
            st.info("학교 이름을 입력해주세요.")

    except Exception as e:
        st.error(f"파일 불러오기 실패: {e}")


# =========================
# 🎛 사이드바
# =========================
st.sidebar.title("메뉴")

if st.sidebar.button("홈", use_container_width=True):
    st.session_state.page = "home"

if st.sidebar.button("관리자", use_container_width=True):
    st.session_state.page = "admin"

if st.sidebar.button("심사위원", use_container_width=True):
    st.session_state.page = "judge"

if st.sidebar.button("심의위원", use_container_width=True):
    st.session_state.page = "review"

if st.sidebar.button("진행현황", use_container_width=True):
    st.session_state.page = "status"


# =========================
# 🔀 라우팅 (핵심)
# =========================
page = st.session_state.page

if page == "home":
    home_page()

elif page == "admin":
    if st.session_state.logged_in:
        admin_page()
    else:
        admin_login()

elif page == "judge":
    judge_page()

elif page == "review":
    review_page()

elif page == "status":
    status_page()

else:
    st.write("페이지 오류")