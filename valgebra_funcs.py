"""مولّد تلقائياً — مكتبة valgebra لـ APL.

مكتبة valgebra للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية valgebra، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VALGEBRA_FUNCS = {
    "فالجيبرا_فاليداتور": "valgebra.Validator",
    "فالجيبرا_فاليداتور_أغلق": "valgebra.Validator.close",
    "فالجيبرا_فاليداتور_افتح": "valgebra.Validator.open",
    "فالجيبرا_فاليداتور_حمّل": "valgebra.Validator.load",
    "فالجيبرا_فاليداتور_ريلاتيون_إلى": "valgebra.Validator.relation_to",
    "فالجيبرا_فاليداتور_فاليدات": "valgebra.Validator.validate",
    "فالجيبرا_فاليداتور_فاليدات_جسون": "valgebra.Validator.validate_json",
    "فالجيبرا_فاليداتور_هل_سوبتيب_من": "valgebra.Validator.is_subtype_of",
    "فالجيبرا_فاليداتور_هل_فاليد": "valgebra.Validator.is_valid",
    "فالجيبرا_فاليداتور_هل_فاليد_جسون": "valgebra.Validator.is_valid_json",
    "فالجيبرا_فاليداتور_هل_يكويفالينت": "valgebra.Validator.is_equivalent",
    "فالجيبرا_فاليداتور_هل_يمبتي": "valgebra.Validator.is_empty",
    "فالجيبرا_فاليداتور_ينسور": "valgebra.Validator.ensure",
    "فالجيبرا_فاليداتيون_خطأ": "valgebra.ValidationError",
}

VALGEBRA_CONSTS = {
    "فالجيبرا_MAX_ديفينيتيونس": "valgebra.MAX_DEFINITIONS",
    "فالجيبرا_MAX_ستشيما_DEPTH": "valgebra.MAX_SCHEMA_DEPTH",
    "فالجيبرا_MAX_ستشيما_NODES": "valgebra.MAX_SCHEMA_NODES",
}

IMPORT_MODULES = ['valgebra']
IMPORT_CHECK = r"(?<![\w.])(?:valgebra)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VALGEBRA_HELP = [
    "# valgebra - مكتبة valgebra للغة APL",
]

_VALGEBRA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _valgebra_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VALGEBRA_CONSTS:
        return VALGEBRA_CONSTS[word]
    if word in VALGEBRA_FUNCS:
        return VALGEBRA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VALGEBRA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VALGEBRA_TOKEN.sub(_valgebra_replace, text)
