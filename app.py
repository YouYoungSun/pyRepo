import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime, timedelta

# 1. 페이지 기본 설정 (제목, 아이콘, 레이아웃)
st.set_page_config(
    page_title="Streamlit 자동 배포 실습 앱",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. 메인 헤더 세션
st.success("🔥 [자동 배포 성공] 실시간으로 코드가 변경되었습니다! 🎉")
st.title("🎉 실시간으로 웹사이트가 성공적으로 변경되었습니다! 🎉")
st.caption("GitHub 레포지토리에 푸시하면 Streamlit Community Cloud에서 자동으로 실시간 감지하여 반영합니다.")
st.markdown("---")

# 3. 사이드바 설정 (사용자 입력 컨트롤)
st.sidebar.header("⚙️ 앱 설정 및 필터")
st.sidebar.markdown("사이드바에서 옵션을 변경하면 화면이 실시간으로 반응합니다.")

# 사용자 입력 요소들
user_name = st.sidebar.text_input("사용자 이름", value="개발자")
selected_category = st.sidebar.selectbox("데이터 카테고리 선택", ["전체", "전자제품", "의류", "식품"])
sample_count = st.sidebar.slider("생성할 샘플 데이터 수", min_value=10, max_value=100, value=30, step=5)
show_raw_data = st.sidebar.checkbox("원본 데이터 보기", value=True)

st.sidebar.markdown("---")
st.sidebar.info("💡 **Tip**: `app.py` 코드를 수정하고 `git push`를 실행해보세요!")

# 4. 환영 인사 카드
st.subheader(f"👋 환영합니다, {user_name}님!")
st.write("Streamlit을 이용하면 파이썬 코드만으로 손쉽게 상호작용 가능한 대시보드 웹 앱을 만들 수 있습니다.")

# 5. 가상 샘플 데이터 생성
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

# 카테고리 필터링
if selected_category != "전체":
    filtered_df = df[df["카테고리"] == selected_category]
else:
    filtered_df = df

# 6. KPI 요약 지표 (Metrics)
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

# 7. 시각화 (탭 구성)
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

# 8. 대화형 인터랙티브 실험 섹션
st.markdown("---")
st.subheader("✨ 버튼 클릭 테스트")
col_b1, col_b2 = st.columns([1, 3])

with col_b1:
    if st.button("🎉 축하 버튼 누르기"):
        st.balloons()
        st.success("GitHub 자동 배포 성공을 미리 축하합니다! 🎉")

with col_b2:
    user_feedback = st.text_input("앱 테스트 의견 한마디", placeholder="예: Streamlit 정말 편리하네요!")
    if user_feedback:
        st.info(f"의견 전달됨: '{user_feedback}'")

# 9. 푸터 정보
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #888888; font-size: 0.9em;'>
        Made with ❤️ using <b>Streamlit</b> | GitHub Community Cloud Automated Deployment Demo
    </div>
    """,
    unsafe_allow_html=True
)
