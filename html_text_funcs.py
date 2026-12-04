"""مولّد تلقائياً — مكتبة html_text لـ APL.

مكتبة html_text للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية html_text، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTML_TEXT_FUNCS = {
    "هتمل_نص_هتمل_نص_بارس_هتمل": "html_text.html_text.parse_html",
    "هتمل_نص_هتمل_نص_سيليكتور_إلى_نص": "html_text.html_text.selector_to_text",
    "هتمل_نص_هتمل_نص_كلينيد_سيليكتور": "html_text.html_text.cleaned_selector",
    "هتمل_نص_هتمل_نص_يتري_إلى_نص": "html_text.html_text.etree_to_text",
    "هتمل_نص_هتمل_نص_يكستراكت_نص": "html_text.html_text.extract_text",
}

HTML_TEXT_CONSTS = {
    "هتمل_نص_هتمل_نص_TYPE_تشيكينج": "html_text.html_text.TYPE_CHECKING",
}

IMPORT_MODULES = ['html_text', 'html_text.html_text']
IMPORT_CHECK = r"(?<![\w.])(?:html_text)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTML_TEXT_HELP = [
    "# html_text - مكتبة html_text للغة APL",
]

_HTML_TEXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _html_text_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTML_TEXT_CONSTS:
        return HTML_TEXT_CONSTS[word]
    if word in HTML_TEXT_FUNCS:
        return HTML_TEXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTML_TEXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTML_TEXT_TOKEN.sub(_html_text_replace, text)
