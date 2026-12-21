"""Offline MathJax resources and restricted answer markup."""
from html import escape
from agent_0001_data import application_directory
import re

MATHJAX_DIR = application_directory() / 'data' / 'mathjax'
# No attributes, links, images or executable markup from the knowledge base.
_TAG = re.compile(r'&lt;(/?(?:b|strong|i|em|u|s|sub|sup|code)|br\s*/?|hr\s*/?)&gt;', re.I)


def answer_html(text):
    return _TAG.sub(lambda m: '<' + m.group(1).lower() + '>', escape(text))


def mathjax_head():
    if not (MATHJAX_DIR / 'tex-svg-full.js').is_file():
        return ''
    return ("<meta http-equiv='Content-Security-Policy' content=\"default-src 'none'; "
            "script-src 'self' file:; style-src 'unsafe-inline'; img-src data:; font-src data:;\">"
            "<script src='config.js'></script><script defer src='tex-svg-full.js'></script>")
