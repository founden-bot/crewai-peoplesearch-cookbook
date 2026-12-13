import json
import unittest
from unittest.mock import patch

from tools import peoplesearch_tools as pt


class TestCrewAITools(unittest.TestCase):
    def test_all_seven_tools_registered(self):
        tools = pt.all_peoplesearch_tools()
        self.assertEqual(len(tools), 7)
        names = {t.name for t in tools}
        self.assertIn("peoplesearch_preview", names)
        self.assertIn("peoplesearch_deliver", names)
        self.assertIn("peoplesearch_verify_email", names)
        self.assertIn("peoplesearch_reverse_email", names)

    @patch("tools.peoplesearch_tools._ps_request")
    def test_tool_payloads(self, mock_req):
        mock_req.return_value = {"ok": True, "total": 15}
        out = json.loads(pt.PeopleSearchPreviewTool()._run("CTOs in Berlin", limit=3))
        self.assertEqual(out["total"], 15)
        mock_req.assert_called_with("POST", "/api/v1/search", {"entity": "people", "query": "CTOs in Berlin", "limit": 3})

        pt.WorkEmailFinderTool()._run("Ada", "Lovelace", "stripe.com")
        mock_req.assert_called_with(
            "POST",
            "/api/v1/tools",
            {"tool": "work-email-finder", "input": {"firstname": "Ada", "lastname": "Lovelace", "companyOrDomain": "stripe.com"}},
        )

        pt.ReverseEmailLookupTool()._run("ada@stripe.com")
        mock_req.assert_called_with("POST", "/api/v1/tools", {"tool": "reverse-email-lookup", "input": {"email": "ada@stripe.com"}})


if __name__ == "__main__":
    unittest.main()
