from fastapi import APIRouter
import uuid

router = APIRouter()

# 메모리 기반 간단한 세션 저장소 (DB 대체)
sessions_db = {}

@router.post("/create")
def create_session():
    session_id = str(uuid.uuid4())
    sessions_db[session_id] = {"history": []}
    return {"session_id": session_id}