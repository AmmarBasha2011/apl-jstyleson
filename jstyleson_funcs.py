"""مولّد تلقائياً — مكتبة jstyleson لـ APL.

مكتبة jstyleson للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jstyleson، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSTYLESON_FUNCS = {
    "جستيليسون_حمّل": "jstyleson.load",
    "جستيليسون_دومبس": "jstyleson.dumps",
    "جستيليسون_ديسبوس": "jstyleson.dispose",
    "جستيليسون_فرّغ": "jstyleson.dump",
    "جستيليسون_لودس": "jstyleson.loads",
}

JSTYLESON_CONSTS = {
}

IMPORT_MODULES = ['jstyleson']
IMPORT_CHECK = r"(?<![\w.])(?:jstyleson)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSTYLESON_HELP = [
    "# jstyleson - مكتبة jstyleson للغة APL",
]

_JSTYLESON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jstyleson_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSTYLESON_CONSTS:
        return JSTYLESON_CONSTS[word]
    if word in JSTYLESON_FUNCS:
        return JSTYLESON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSTYLESON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSTYLESON_TOKEN.sub(_jstyleson_replace, text)
