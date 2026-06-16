import asyncio
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from backend.schemas import InterviewRequest

router = APIRouter()

async def mock_llm_stream(user_message: str, interviewer_type: str):
    """
    8주차 에이전트의 스트리밍 출력을 대체하는 Mock 함수입니다.
    실제 적용 시 이 부분을 8주차 LangChain/OpenAI 스트리밍 로직으로 교체하세요.
    """
    response_text = f"[{interviewer_type} 면접관] '{user_message}'에 대한 답변 잘 들었습니다. 그렇다면 다음 질문 드리겠습니다..."
    
    # 한 글자씩 SSE 스트리밍 (yield)
    for char in response_text:
        await asyncio.sleep(0.05) # 네트워크 지연 시뮬레이션
        yield char

@router.post("/stream")
async def stream_interview(request: InterviewRequest):
    user_msg = request.messages[-1].content if request.messages else ""
    
    # StreamingResponse로 SSE 응답 반환 (media_type="text/event-stream")
    return StreamingResponse(
        mock_llm_stream(user_msg, request.interviewer_type), 
        media_type="text/event-stream"
    )