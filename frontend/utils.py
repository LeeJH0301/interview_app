import streamlit as st
import httpx

def format_error_message(error: Exception) -> str:
    """에러 메시지 포맷팅 유틸리티"""
    return f"⚠️ **서버 통신 오류가 발생했습니다:** {str(error)}"

def check_backend_health():
    """백엔드 상태 점검"""
    try:
        response = httpx.get("http://127.0.0.1:8000/")
        return response.status_code == 200
    except:
        return False