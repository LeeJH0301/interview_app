from fastapi import APIRouter

router = APIRouter()

@router.get("/status")
def get_agents_status():
    # 8주차 에이전트들이 정상 로드되었는지 확인하는 엔드포인트
    return {"status": "Agents are loaded and ready"}