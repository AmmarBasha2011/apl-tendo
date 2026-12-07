"""مولّد تلقائياً — مكتبة tendo لـ APL.

مكتبة tendo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tendo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TENDO_FUNCS = {
    "تيندو_تي_تيست_تي": "tendo.tee.testTee",
    "تيندو_تي_تيست_تي_تيست_1": "tendo.tee.testTee.test_1",
    "تيندو_تي_تيست_تي_تيست_2": "tendo.tee.testTee.test_2",
    "تيندو_تي_تيست_تي_تيست_3": "tendo.tee.testTee.test_3",
    "تيندو_تي_تيست_تي_تيست_4": "tendo.tee.testTee.test_4",
    "تيندو_تي_سيستيم": "tendo.tee.system",
    "تيندو_تي_سيستيم_2": "tendo.tee.system2",
    "تيندو_تي_كوت_كوماند": "tendo.tee.quote_command",
    "تيندو_سينجليتون_سينجل_ينستانك": "tendo.singleton.SingleInstance",
    "تيندو_سينجليتون_سينجل_ينستانك_استثناء": "tendo.singleton.SingleInstanceException",
    "تيندو_ونيكود_افتح": "tendo.unicode.open",
    "تيندو_يكسيكفيل_2_يكسيكفيل": "tendo.execfile2.execfile",
    "تيندو_يكسيكفيل_2_يكسيكفيل_2": "tendo.execfile2.execfile2",
}

TENDO_CONSTS = {
}

IMPORT_MODULES = ['tendo', 'tendo.execfile2', 'tendo.singleton', 'tendo.tee', 'tendo.unicode']
IMPORT_CHECK = r"(?<![\w.])(?:tendo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TENDO_HELP = [
    "# tendo - مكتبة tendo للغة APL",
]

_TENDO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tendo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TENDO_CONSTS:
        return TENDO_CONSTS[word]
    if word in TENDO_FUNCS:
        return TENDO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TENDO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TENDO_TOKEN.sub(_tendo_replace, text)
