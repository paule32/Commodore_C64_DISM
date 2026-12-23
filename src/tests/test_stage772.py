"""Rendering of the Agent 0002 answer and its search details."""
import unittest
from types import SimpleNamespace
from unittest.mock import Mock
from agent_0002 import _KnowledgeView, _ANSWER_TITLE


class AnswerPage(unittest.TestCase):
    def html(self, heading, detail, fallback=False):
        view=SimpleNamespace(web_view=Mock(),web_engine_error=True if fallback else None)
        _KnowledgeView.show_text(view, heading, "Antwort <test> & Text", detail)
        return view.web_view.setHtml.call_args.args[0]

    def test_answer(self):
        html=self.html(_ANSWER_TITLE,"Suchmodus: Exakter Treffer\nFrage <test>\nEnde")
        self.assertIn("<h1 class='answer-title'>Antwort aus der Prolog-Wissensbasis:</h1>",html)
        self.assertIn("font-style:italic",html)
        self.assertIn("text-decoration:underline",html)
        self.assertIn("p.search-details{color:#aaaaaa",html)
        self.assertIn("Antwort &lt;test&gt; &amp; Text</p><hr><p class='search-details'>Suchmodus: Exakter Treffer\nFrage &lt;test&gt;\nEnde</p>",html)
        self.assertEqual(html.count("<hr>"),1)

    def test_other_messages(self):
        for heading,detail in (("Prolog-Fehler",""),("Prolog-Wissensbasis","Keine Antwort"),(_ANSWER_TITLE,"")):
            html=self.html(heading,detail)
            self.assertNotIn("<hr>",html)
            self.assertNotIn("class='search-details'",html)
            if heading!=_ANSWER_TITLE:
                self.assertNotIn("class='answer-title'",html)

    def test_qt_fallback(self):
        html=self.html(_ANSWER_TITLE,"Suchmodus: Prolog-Berechnung",True)
        self.assertIn("<p class='answer-title'>",html)
        self.assertIn("bgcolor='#777777'",html)
        self.assertIn("</table><p class='search-details'>Suchmodus:",html)


if __name__=="__main__":
    unittest.main()
