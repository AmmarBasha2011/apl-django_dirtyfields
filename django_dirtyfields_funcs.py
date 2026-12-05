"""مولّد تلقائياً — مكتبة django_dirtyfields لـ APL.

مكتبة dirtyfields للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dirtyfields، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_DIRTYFIELDS_FUNCS = {
    "ديرتيفيلدس_ديرتيفيلدس_جلب_م_2_م_ويث_موديل": "dirtyfields.dirtyfields.get_m2m_with_model",
    "ديرتيفيلدس_ديرتيفيلدس_ديرتي_فيلدس_ميكسين": "dirtyfields.dirtyfields.DirtyFieldsMixin",
    "ديرتيفيلدس_ديرتيفيلدس_ديرتي_فيلدس_ميكسين_جلب_ديرتي_فيلدس": "dirtyfields.dirtyfields.DirtyFieldsMixin.get_dirty_fields",
    "ديرتيفيلدس_ديرتيفيلدس_ديرتي_فيلدس_ميكسين_ريفريش_فروم_دب": "dirtyfields.dirtyfields.DirtyFieldsMixin.refresh_from_db",
    "ديرتيفيلدس_ديرتيفيلدس_ديرتي_فيلدس_ميكسين_ساف_ديرتي_فيلدس": "dirtyfields.dirtyfields.DirtyFieldsMixin.save_dirty_fields",
    "ديرتيفيلدس_ديرتيفيلدس_ديرتي_فيلدس_ميكسين_هل_ديرتي": "dirtyfields.dirtyfields.DirtyFieldsMixin.is_dirty",
    "ديرتيفيلدس_ديرتيفيلدس_ريسيت_حالة": "dirtyfields.dirtyfields.reset_state",
    "ديرتيفيلدس_كومبار_تيميزون_سوبورت_كومبار": "dirtyfields.compare.timezone_support_compare",
    "ديرتيفيلدس_كومبار_راو_كومبار": "dirtyfields.compare.raw_compare",
    "ديرتيفيلدس_كومبار_كومبار_ستاتيس": "dirtyfields.compare.compare_states",
    "ديرتيفيلدس_كومبار_نورماليس_قيمة": "dirtyfields.compare.normalise_value",
}

DJANGO_DIRTYFIELDS_CONSTS = {
    "ديرتيفيلدس_ديرتيفيلدس_ديرتي_فيلدس_ميكسين_ينابل_M2M_CHECK": "dirtyfields.dirtyfields.DirtyFieldsMixin.ENABLE_M2M_CHECK",
}

IMPORT_MODULES = ['dirtyfields', 'dirtyfields.compare', 'dirtyfields.dirtyfields']
IMPORT_CHECK = r"(?<![\w.])(?:dirtyfields)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_DIRTYFIELDS_HELP = [
    "# django_dirtyfields - مكتبة dirtyfields للغة APL",
]

_DJANGO_DIRTYFIELDS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_dirtyfields_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_DIRTYFIELDS_CONSTS:
        return DJANGO_DIRTYFIELDS_CONSTS[word]
    if word in DJANGO_DIRTYFIELDS_FUNCS:
        return DJANGO_DIRTYFIELDS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_DIRTYFIELDS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_DIRTYFIELDS_TOKEN.sub(_django_dirtyfields_replace, text)
