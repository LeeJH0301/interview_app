import streamlit as st
import uuid
from dotenv import load_dotenv

# API 키 등 환경변수 로드 (.env)
load_dotenv()

# st.session_state 초기화 (멀티 세션 보너스)
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if "interviewer_type" not in st.session_state:
    st.session_state.interviewer_type = "친절한"
if "messages" not in st.session_state:
    st.session_state.messages = []

# 멀티페이지 구조 구성 (B등급 기준)
st.set_page_config(page_title="AI 면접 코치", page_icon="🎤")

st.title("🎤 AI 면접 코치 웹앱")
st.sidebar.success("왼쪽 메뉴에서 원하는 페이지를 선택하세요.")

st.markdown("""
### 환영합니다!
좌측 메뉴를 통해 면접을 진행하거나 이력서를 업로드하세요.
- **면접 진행 (Interview)**: 실시간 면접 연습
- **이력서 업로드 (Resume)**: 맞춤형 면접 준비
- **설정 (Settings)**: 면접관 성향 및 옵션 변경
""")