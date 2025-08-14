from pydantic import BaseModel

# 메시지 요청 모델
class ChatRequest(BaseModel):
    messages: list

# 메시지 응답 모델
class ChatResponse(BaseModel):
    messages: list