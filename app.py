import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime, timedelta

# 1. 페이지 기본 설정
st.set_page_config(
    page_title="Streamlit 실습 & 대시보드 웹 앱",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. 세션 상태 (Session State) 초기화
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""

# -----------------------------------------------------------------------------
# 3. 로그인 화면 함수
# -----------------------------------------------------------------------------
def show_login_page():
    # 화면 중앙 정렬을 위한 컬럼 구성
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.title("🔒 서비스 로그인")
        st.caption("대시보드에 접근하려면 먼저 로그인해 주세요.")

        st.info("💡 **데모 로그인 안내**\n- **아이디**: 원하는 이름 (예: `admin` 또는 `개발자`)\n- **비밀번호**: `1234`")

        with st.form(key="login_form"):
            user_input = st.text_input("👤 아이디 (사용자 이름)", value="admin")
            pass_input = st.text_input("🔑 비밀번호", type="password", value="1234")
            submit_button = st.form_submit_button(label="로그인 🚀", use_container_width=True)

        if submit_button:
            # 간단한 비밀번호 검증 (데모용: 1234)
            if pass_input == "1234" and user_input.strip() != "":
                st.session_state.logged_in = True
                st.session_state.username = user_input.strip()
                st.success("로그인 성공! 대시보드로 이동합니다...")
                st.rerun()
            else:
                st.error("비밀번호가 올바르지 않거나 아이디를 입력하지 않으셨습니다. (데모 비밀번호: 1234)")

# -----------------------------------------------------------------------------
# 4. 메인 대시보드 화면 함수
# -----------------------------------------------------------------------------
def show_dashboard():
    # 4-1. 사이드바 구성 및 로그아웃 버튼
    st.sidebar.header("⚙️ 앱 설정 및 프로필")
    st.sidebar.success(f"👤 접속 중인 계정: **{st.session_state.username}**님")

    if st.sidebar.button("🚪 로그아웃", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()

    st.sidebar.markdown("---")

    selected_category = st.sidebar.selectbox("데이터 카테고리 선택", ["전체", "전자제품", "의류", "식품"])
    sample_count = st.sidebar.slider("생성할 샘플 데이터 수", min_value=10, max_value=100, value=30, step=5)
    show_raw_data = st.sidebar.checkbox("원본 데이터 보기", value=True)

    st.sidebar.markdown("---")
    st.sidebar.info("💡 **Tip**: `app.py` 코드를 수정하고 `git push`를 실행해보세요!")

    # 4-2. 메인 헤더
    st.success("🔥 [자동 배포 성공] 실시간으로 코드가 변경되었습니다! 🎉")
    st.title("🎉 대시보드 메인 화면")
    st.caption("GitHub 레포지토리에 푸시하면 Streamlit Community Cloud에서 자동으로 실시간 감지하여 반영합니다.")
    st.markdown("---")

    # 4-3. 환영 인사
    st.subheader(f"👋 환영합니다, {st.session_state.username}님!")
    st.write("로그인이 정상적으로 완료되어 보호된 대시보드 페이지에 접속하셨습니다.")

    # 4-4. 가상 샘플 데이터 생성
    np.random.seed(42)
    date_today = datetime.now()
    dates = [date_today - timedelta(days=i) for i in range(sample_count)]

    categories = ["전자제품", "의류", "식품"]
    df = pd.DataFrame({
        "날짜": dates[::-1],
        "카테고리": np.random.choice(categories, size=sample_count),
        "매출액(만원)": np.random.randint(100, 1000, size=sample_count),
        "방문자수": np.random.randint(50, 500, size=sample_count)
    })

    if selected_category != "전체":
        filtered_df = df[df["카테고리"] == selected_category]
    else:
        filtered_df = df

    # 4-5. KPI 요약 지표 (Metrics)
    col1, col2, col3, col4 = st.columns(4)

    total_sales = filtered_df["매출액(만원)"].sum()
    avg_sales = round(filtered_df["매출액(만원)"].mean(), 1) if len(filtered_df) > 0 else 0
    total_visitors = filtered_df["방문자수"].sum()
    record_count = len(filtered_df)

    col1.metric(label="💰 총 매출액", value=f"{total_sales:,} 만원")
    col2.metric(label="📊 평균 매출액", value=f"{avg_sales:,} 만원")
    col3.metric(label="👥 총 방문자 수", value=f"{total_visitors:,} 명")
    col4.metric(label="📋 데이터 건수", value=f"{record_count} 건")

    st.markdown("---")

    # 4-6. 시각화 (탭 구성)
    tab1, tab2, tab3 = st.tabs(["📈 매출 추이 차트", "📊 카테고리별 비교", "📝 데이터 테이블"])

    with tab1:
        st.subheader("일별 매출 추이")
        if not filtered_df.empty:
            fig_line = px.line(
                filtered_df,
                x="날짜",
                y="매출액(만원)",
                color="카테고리" if selected_category == "전체" else None,
                title="일자별 매출액 변동 그래프",
                markers=True
            )
            fig_line.update_layout(height=400)
            st.plotly_chart(fig_line, use_container_width=True)
        else:
            st.warning("선택한 조건에 해당하는 데이터가 없습니다.")

    with tab2:
        st.subheader("카테고리별 평균 방문자 수 및 매출")
        grouped_df = df.groupby("카테고리")[["매출액(만원)", "방문자수"]].mean().reset_index()
        fig_bar = px.bar(
            grouped_df,
            x="카테고리",
            y="매출액(만원)",
            color="카테고리",
            text_auto=".1f",
            title="카테고리별 평균 매출액 비교"
        )
        fig_bar.update_layout(height=400)
        st.plotly_chart(fig_bar, use_container_width=True)

    with tab3:
        st.subheader("데이터 상세 목록")
        if show_raw_data:
            st.dataframe(filtered_df, use_container_width=True)
        else:
            st.info("사이드바에서 '원본 데이터 보기' 체크박스를 선택하면 데이터표가 표시됩니다.")

    # 4-7. 대화형 버튼 실험 섹션
    st.markdown("---")
    st.subheader("✨ 버튼 클릭 테스트")
    col_b1, col_b2 = st.columns([1, 3])

    with col_b1:
        if st.button("🎉 축하 버튼 누르기"):
            st.balloons()
            st.success("GitHub 자동 배포 및 로그인 연동 성공을 축하합니다! 🎉")

    with col_b2:
        user_feedback = st.text_input("앱 테스트 의견 한마디", placeholder="예: 로그인 기능이 아주 잘 되네요!")
        if user_feedback:
            st.info(f"의견 전달됨: '{user_feedback}'")

    # 4-8. 푸터
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #888888; font-size: 0.9em;'>
            Made with ❤️ using <b>Streamlit</b> | GitHub Community Cloud Automated Deployment Demo
        </div>
        """,
        unsafe_allow_html=True
    )

# -----------------------------------------------------------------------------
# 5. 로그인 여부에 따른 메인 분기 로직
# -----------------------------------------------------------------------------
if not st.session_state.logged_in:
    show_login_page()
else:
    show_dashboard()
