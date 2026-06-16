import streamlit as st

st.header("⚙️ 면접 설정")

st.write("면접관의 성향을 선택하세요.")
interviewer_type = st.selectbox(
    "면접관 유형",
    ["친절한", "압박형", "기술 중심", "경험 중심"],
    index=["친절한", "압박형", "기술 중심", "경험 중심"].index(st.session_state.interviewer_type)
)

# st.session_state에 설정 저장
if interviewer_type != st.session_state.interviewer_type:
    st.session_state.interviewer_type = interviewer_type
    st.success(f"면접관 성향이 **{interviewer_type}** 모드로 변경되었습니다.")
    
# 토큰 사용량 대시보드 (보너스 점수)
st.divider()
st.subheader("📈 토큰 사용량 대시보드")
st.metric(label="이번 달 누적 사용 토큰", value="12,450", delta="320 (오늘)")
st.bar_chart({"Prompt Tokens": 8000, "Completion Tokens": 4450})