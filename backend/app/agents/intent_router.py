import re


class IntentRouter:
    ACTION_PATTERNS = {
        "create_ticket": r"\b(?:create|raise|open)\s+(?:a\s+)?ticket\b|\breport\s+(?:an\s+)?issue\b",
        "schedule_meeting": r"\b(?:schedule|book|set up)\s+(?:a\s+)?meeting\b",
        "apply_leave": r"\b(?:apply(?: for)?|request|book)\s+leave\b",
    }
    CONVERSATION_PATTERN = re.compile(
        r"^(hi|hello|hey|thanks|thank you|help|what can you do)[.!? ]*$",
        re.IGNORECASE,
    )

    def route(self, message, requested_mode="auto"):
        normalized = " ".join(message.lower().split())
        action_name = self._detect_action(normalized)

        if requested_mode == "rag":
            return {"route": "rag", "intent": "document_question"}
        if requested_mode == "action":
            return {"route": "action", "intent": action_name or "unsupported_action"}
        if action_name:
            return {"route": "action", "intent": action_name}
        if self.CONVERSATION_PATTERN.match(normalized):
            return {"route": "conversation", "intent": "conversation"}
        return {"route": "rag", "intent": "document_question"}

    def _detect_action(self, message):
        for action_name, pattern in self.ACTION_PATTERNS.items():
            if re.search(pattern, message, re.IGNORECASE):
                return action_name
        return None
