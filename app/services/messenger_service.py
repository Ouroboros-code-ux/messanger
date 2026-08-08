from typing import Any, Dict, List


class MessengerService:
    """Lightweight placeholder service layer for the conversation backend.

    The actual storage and delivery integration will be added when the database
    schema becomes concrete. This keeps the API contract stable.
    """

    def register_user(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "id": "user-local-001",
            "user_name": payload.get("user_name"),
            "phone_number": payload.get("phone_number"),
            "created_at": "2026-01-01T00:00:00Z",
        }

    def login_user(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "access_token": "demo-token",
            "token_type": "bearer",
            "expires_in": 3600,
            "user": {
                "id": "user-local-001",
                "user_name": payload.get("user_name", "demo_user"),
            },
        }

    def create_conversation(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "id": "conversation-local-001",
            "title": payload.get("title") or "Direct chat",
            "participants": payload.get("participants", []),
            "created_at": "2026-01-01T00:00:00Z",
        }

    def list_conversations(self) -> List[Dict[str, Any]]:
        return [
            {
                "id": "conversation-local-001",
                "title": "Design team",
                "participants": ["user-local-001"],
                "last_message": "Morning sync",
            }
        ]

    def get_messages(self, conversation_id: str) -> List[Dict[str, Any]]:
        return [
            {
                "id": "message-local-001",
                "conversation_id": conversation_id,
                "sender_id": "user-local-001",
                "body": "Welcome to the conversation",
                "sent_at": "2026-01-01T00:00:00Z",
            }
        ]

    def send_message(self, conversation_id: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "id": "message-local-002",
            "conversation_id": conversation_id,
            "sender_id": payload.get("sender_id"),
            "body": payload.get("body"),
            "sent_at": "2026-01-01T00:00:00Z",
        }
