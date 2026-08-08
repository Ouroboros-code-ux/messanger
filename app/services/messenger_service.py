from typing import Any, Dict, List


class MessengerService:
    """Lightweight placeholder service layer for the conversation backend.

    The actual storage and delivery integration will be added when the database
    schema becomes concrete. This keeps the API contract stable.
    """

    @staticmethod
    def decide_thumbnail_policy(payload: Dict[str, Any]) -> Dict[str, Any]:
        body = payload.get("body", "") or ""
        media_url = payload.get("media_url") or ""
        attachment_type = payload.get("attachment_type") or ""

        suspicious_markers = ["http://", "https://", "click", "verify", "secure", "update"]
        risky_url = any(marker in body.lower() for marker in suspicious_markers) or any(
            marker in media_url.lower() for marker in suspicious_markers
        )

        if not risky_url and not media_url and attachment_type != "thumbnail":
            return {
                "allow_thumbnail": True,
                "auto_download_enabled": True,
                "reason": None,
                "risk_level": "low",
            }

        if risky_url:
            return {
                "allow_thumbnail": False,
                "auto_download_enabled": False,
                "reason": "Preview download disabled because message contains a risky external content signal.",
                "risk_level": "high",
            }

        if media_url:
            return {
                "allow_thumbnail": False,
                "auto_download_enabled": False,
                "reason": "Preview download disabled because media content cannot be trusted automatically.",
                "risk_level": "medium",
            }

        return {
            "allow_thumbnail": False,
            "auto_download_enabled": False,
            "reason": "Preview disabled by security policy.",
            "risk_level": "medium",
        }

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
        policy = self.decide_thumbnail_policy(payload)
        return {
            "id": "message-local-002",
            "conversation_id": conversation_id,
            "sender_id": payload.get("sender_id"),
            "body": payload.get("body"),
            "sent_at": "2026-01-01T00:00:00Z",
            "preview_policy": policy,
        }
