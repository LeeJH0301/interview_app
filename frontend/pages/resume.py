import streamlit as st
from frontend.report import export_interview_report

st.header("📄 이력서 업로드 및 리포트")

uploaded_file = st.file_uploader("이력서를 업로드하세요 (PDF, TXT)", type=["pdf", "txt"])

if uploaded_file is not None:
    st.success("이력서가 성공적으로 업로드되었습니다! (맞춤형 질문 생성 준비 완료)")
    # 실제 구현 시: 파일을 백엔드로 전송하여 파싱 및 8주차 에이전트와 연동

st.divider()

st.subheader("📊 면접 리포트 다운로드")
st.write("지금까지 진행한 면접 대화 내역을 마크다운 파일로 저장합니다.")
export_interview_report() # report.py의 유틸 함수 호출