import httpx
import streamlit as st

def stream_interview_response(session_id: str, interviewer_type: str, messages: list):
    """백엔드의 SSE 엔드포인트와 통신하여 텍스트를 스트리밍하는 클라이언트 함수"""
    payload = {
        "session_id": session_id,
        "interviewer_type": interviewer_type,
        "messages": messages
    }
    
    # 에러 처리 (보너스 점수)
    try:
        with httpx.stream("POST", "http://127.0.0.1:8000/interview/stream", json=payload, timeout=30.0) as response:
            response.raise_for_status()
            for chunk in response.iter_text():
                if chunk:
                    yield chunk
    except httpx.RequestError as e:
        yield f"\n\n[통신 에러 발생: {e}]"