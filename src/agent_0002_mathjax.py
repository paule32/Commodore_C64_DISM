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
            "script-src 'self' file:; style-src 'unsafe-inline'; img-src data: file:; font-src data:;\">"
            "<style>html.mathjax-loading body{visibility:hidden!important;}"
            "html.mathjax-loading::after{content:'';position:fixed;inset:0;"
            "z-index:2147483647;pointer-events:none;visibility:visible;"
            "background:url('../loader.gif') center center / auto no-repeat;}"
            "</style><script src='config.js'></script>"
            "<script defer src='tex-svg-full.js'></script>")


# Gemeinsame Web-Scrollbalken für Agent 0002 und das Mathematik-Dock.
WEB_SCROLLBAR_CSS = '::-webkit-scrollbar{width:14px;height:14px;background:#000080;}\n::-webkit-scrollbar-track{background:#000080;}\n::-webkit-scrollbar-thumb{background:#244a9b;border:1px solid #5878ba;border-radius:2px;min-height:24px;min-width:24px;}\n::-webkit-scrollbar-thumb:hover{background:#315bb0;}\n::-webkit-scrollbar-corner{background:#000080;}\n::-webkit-scrollbar-button{display:none;}\n::-webkit-scrollbar-button:single-button:vertical:decrement{display:block;width:14px;height:14px;background:#10185f url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20width%3D%2214%22%20height%3D%2214%22%3E%3Cpolygon%20fill%3D%22%23ffe600%22%20points%3D%227%2C3%203%2C10%2011%2C10%22%2F%3E%3C%2Fsvg%3E") center no-repeat;border:1px solid #33458d;}\n::-webkit-scrollbar-button:single-button:vertical:increment{display:block;width:14px;height:14px;background:#10185f url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20width%3D%2214%22%20height%3D%2214%22%3E%3Cpolygon%20fill%3D%22%23ffe600%22%20points%3D%223%2C4%2011%2C4%207%2C11%22%2F%3E%3C%2Fsvg%3E") center no-repeat;border:1px solid #33458d;}\n::-webkit-scrollbar-button:single-button:horizontal:decrement{display:block;width:14px;height:14px;background:#10185f url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20width%3D%2214%22%20height%3D%2214%22%3E%3Cpolygon%20fill%3D%22%23ffe600%22%20points%3D%223%2C7%2010%2C3%2010%2C11%22%2F%3E%3C%2Fsvg%3E") center no-repeat;border:1px solid #33458d;}\n::-webkit-scrollbar-button:single-button:horizontal:increment{display:block;width:14px;height:14px;background:#10185f url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20width%3D%2214%22%20height%3D%2214%22%3E%3Cpolygon%20fill%3D%22%23ffe600%22%20points%3D%224%2C3%2011%2C7%204%2C11%22%2F%3E%3C%2Fsvg%3E") center no-repeat;border:1px solid #33458d;}\n'
