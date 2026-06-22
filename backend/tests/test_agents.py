import unittest

from app.agents.action_planner import ActionPlanner
from app.agents.intent_router import IntentRouter


class IntentRouterTests(unittest.TestCase):
    def setUp(self):
        self.router = IntentRouter()

    def test_routes_document_question_to_rag(self):
        self.assertEqual(self.router.route("What was annual revenue?")["route"], "rag")

    def test_detects_supported_action(self):
        result = self.router.route("Create a ticket for the network outage")
        self.assertEqual(result, {"route": "action", "intent": "create_ticket"})

    def test_explicit_action_mode_rejects_unknown_action(self):
        result = self.router.route("send an email", "action")
        self.assertEqual(result["intent"], "unsupported_action")


class ActionPlannerTests(unittest.TestCase):
    def test_creates_reviewable_ticket_draft(self):
        plan = ActionPlanner().plan("create_ticket", "Create a ticket for network outage")
        self.assertEqual(plan["status"], "draft")
        self.assertEqual(plan["parameters"]["description"], "for network outage")

    def test_reports_missing_meeting_time(self):
        plan = ActionPlanner().plan("schedule_meeting", "Schedule a meeting about budget")
        self.assertEqual(plan["status"], "needs_input")
        self.assertIn("date_or_time", plan["missing_fields"])


if __name__ == "__main__":
    unittest.main()
