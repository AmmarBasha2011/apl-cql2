"""مولّد تلقائياً — مكتبة cql2 لـ APL.

مكتبة cql2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cql2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CQL2_FUNCS = {
    "كقل_2_بارس_خطأ": "cql2.ParseError",
    "كقل_2_فاليداتيون_خطأ": "cql2.ValidationError",
    "كقل_2_كقل_2_بارس_جسون": "cql2.cql2.parse_json",
    "كقل_2_كقل_2_بارس_ملف": "cql2.cql2.parse_file",
    "كقل_2_كقل_2_بارس_نص": "cql2.cql2.parse_text",
    "كقل_2_كقل_2_مين": "cql2.cql2.main",
}

CQL2_CONSTS = {
}

IMPORT_MODULES = ['cql2', 'cql2.cql2']
IMPORT_CHECK = r"(?<![\w.])(?:cql2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CQL2_HELP = [
    "# cql2 - مكتبة cql2 للغة APL",
]

_CQL2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cql2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CQL2_CONSTS:
        return CQL2_CONSTS[word]
    if word in CQL2_FUNCS:
        return CQL2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CQL2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CQL2_TOKEN.sub(_cql2_replace, text)
