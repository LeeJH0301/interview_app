import streamlit as st

def export_interview_report():
    """대화 내역을 바탕으로 리포트를 생성하여 다운로드 버튼 제공"""
    if "messages" not in st.session_state or not st.session_state.messages:
        st.warning("아직 대화 내역이 없습니다.")
        return

    report_content = "# AI 면접 리포트\n\n"
    for msg in st.session_state.messages:
        role = "👤 지원자" if msg["role"] == "user" else "🤖 면접관"
        report_content += f"**{role}**: {msg['content']}\n\n"

    st.download_button(
        label="📥 면접 리포트 다운로드",
        data=report_content,
        file_name="interview_report.md",
        mime="text/markdown"
    )