from fastapi import APIRouter, HTTPException

from app.models.schemas import (
    AuthLoginRequest,
    AuthRegisterRequest,
    ConversationCreateRequest,
    ConversationResponse,
    MessageCreateRequest,
    MessageResponse,
    MessageListResponse,
    UserResponse,
)
from app.services.messenger_service import MessengerService

router = APIRouter(tags=["messenger"])
service = MessengerService()


@router.post("/auth/register", response_model=UserResponse)
async def register_user(payload: AuthRegisterRequest):
    try:
        result = service.register_user(payload.model_dump())
        return UserResponse(**result)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Registration failed: {str(exc)}") from exc


@router.post("/auth/login")
async def login_user(payload: AuthLoginRequest):
    try:
        return service.login_user(payload.model_dump())
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Login failed: {str(exc)}") from exc


@router.post("/conversations", response_model=ConversationResponse)
async def create_conversation(payload: ConversationCreateRequest):
    try:
        result = service.create_conversation(payload.model_dump())
        return ConversationResponse(**result)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Conversation creation failed: {str(exc)}") from exc


@router.get("/conversations", response_model=list[ConversationResponse])
async def list_conversations():
    try:
        data = service.list_conversations()
        return [ConversationResponse(**item) for item in data]
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Conversation list failed: {str(exc)}") from exc


@router.get("/conversations/{conversation_id}/messages", response_model=MessageListResponse)
async def get_messages(conversation_id: str):
    try:
        data = service.get_messages(conversation_id)
        return MessageListResponse(messages=[MessageResponse(**item) for item in data])
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Message fetch failed: {str(exc)}") from exc


@router.post("/conversations/{conversation_id}/messages", response_model=MessageResponse)
async def send_message(conversation_id: str, payload: MessageCreateRequest):
    try:
        result = service.send_message(conversation_id, payload.model_dump())
        return MessageResponse(**result)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Message send failed: {str(exc)}") from exc


@router.post("/messages/security/preview-policy")
async def preview_policy(payload: MessageCreateRequest):
    try:
        policy = service.decide_thumbnail_policy(payload.model_dump())
        return {
            "preview_policy": policy,
            "auto_download_allowed": policy.get("auto_download_enabled", False),
            "thumbnail_enabled": policy.get("allow_thumbnail", False),
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Security policy evaluation failed: {str(exc)}") from exc
