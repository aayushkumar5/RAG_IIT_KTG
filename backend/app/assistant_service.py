from app.agents.action_planner import ActionPlanner
from app.agents.intent_router import IntentRouter
from app.nlp.rag_service import answer_document_question


router = IntentRouter()
action_planner = ActionPlanner()


def process_message(message, mode="auto", model_type="ollama", model_name=None):
    message = message.strip()
    decision = router.route(message, mode)

    if decision["route"] == "action":
        plan = action_planner.plan(decision["intent"], message)
        if plan["status"] == "unsupported":
            answer = "That action is not supported. I can draft tickets, meetings, and leave requests."
        elif plan["missing_fields"]:
            answer = "I need: " + ", ".join(plan["missing_fields"]) + "."
        else:
            answer = f"Prepared a {plan['action'].replace('_', ' ')} draft for your review."
        return {
            "response_type": "action",
            "intent": decision["intent"],
            "answer": answer,
            "sources": [],
            "generation_mode": "action",
            "action": plan,
        }

    if decision["route"] == "conversation":
        return {
            "response_type": "conversation",
            "intent": "conversation",
            "answer": (
                "I can answer questions grounded in the annual report and prepare draft "
                "tickets, meetings, or leave requests."
            ),
            "sources": [],
            "generation_mode": "conversation",
        }

    return answer_document_question(message, model_type, model_name)
