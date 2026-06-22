import re


class ActionPlanner:
    REQUIRED_FIELDS = {
        "create_ticket": ["description"],
        "schedule_meeting": ["subject", "date_or_time"],
        "apply_leave": ["date_or_range"],
    }

    def plan(self, action_name, message):
        if action_name not in self.REQUIRED_FIELDS:
            return {
                "action": "unsupported_action",
                "status": "unsupported",
                "parameters": {},
                "missing_fields": [],
            }

        parameters = self._extract_parameters(action_name, message)
        missing_fields = [
            field
            for field in self.REQUIRED_FIELDS[action_name]
            if not parameters.get(field)
        ]
        return {
            "action": action_name,
            "status": "needs_input" if missing_fields else "draft",
            "parameters": parameters,
            "missing_fields": missing_fields,
        }

    def _extract_parameters(self, action_name, message):
        cleaned = " ".join(message.strip().split())
        date_match = re.search(
            r"\b(today|tomorrow|next \w+|\d{4}-\d{2}-\d{2}|\d{1,2}[/-]\d{1,2}[/-]\d{2,4})\b",
            cleaned,
            re.IGNORECASE,
        )
        time_match = re.search(r"\b\d{1,2}(?::\d{2})?\s*(?:am|pm)\b", cleaned, re.IGNORECASE)

        if action_name == "create_ticket":
            description = re.sub(
                r"\b(create|raise|open)\s+(?:a\s+)?ticket\b|\breport\s+(?:an\s+)?issue\b",
                "",
                cleaned,
                flags=re.IGNORECASE,
            ).strip(" :-")
            priority_match = re.search(r"\b(low|medium|high|urgent)\s+priority\b", cleaned, re.IGNORECASE)
            return {
                key: value
                for key, value in {
                    "description": description,
                    "priority": priority_match.group(1).lower() if priority_match else None,
                }.items()
                if value
            }

        if action_name == "schedule_meeting":
            subject = re.sub(
                r"\b(schedule|book|set up)\s+(?:a\s+)?meeting\b",
                "",
                cleaned,
                flags=re.IGNORECASE,
            ).strip(" :-")
            date_or_time = " ".join(
                match.group(0) for match in (date_match, time_match) if match
            )
            return {
                key: value
                for key, value in {"subject": subject, "date_or_time": date_or_time}.items()
                if value
            }

        return {"date_or_range": date_match.group(0)} if date_match else {}
