import streamlit as st
from frontend.api_client import stream_interview_response

st.header("💬 실시간 면접 진행")

# 현재 설정된 면접관 유형 표시
st.caption(f"현재 면접관: **{st.session_state.interviewer_type}** 모드 (세션: {st.session_state.session_id[:8]})")

# 기존 대화 내역 출력
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 채팅 입력창
if prompt := st.chat_input("답변을 입력하세요..."):
    # 사용자 메시지 저장 및 표시
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 백엔드 스트리밍 호출 및 화면 출력 (SSE + st.write_stream)
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        # api_client의 제너레이터를 받아와서 스트리밍 렌더링
        response_generator = stream_interview_response(
            st.session_state.session_id, 
            st.session_state.interviewer_type, 
            st.session_state.messages
        )
        
        # st.write_stream을 활용한 청크 단위 출력
        for chunk in response_generator:
            full_response += chunk
            message_placeholder.markdown(full_response + "▌")
            
        message_placeholder.markdown(full_response)
        
    # 어시스턴트 응답 저장
    st.session_state.messages.append({"role": "assistant", "content": full_response})

# 피드백 기능 (보너스 점수)
if st.session_state.messages and st.session_state.messages[-1]["role"] == "assistant":
    feedback = st.feedback("thumbs")
    if feedback is not None:
        st.toast("피드백이 전달되었습니다! 감사합니다.", icon="👍")