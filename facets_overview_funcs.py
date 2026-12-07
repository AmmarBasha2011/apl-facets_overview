"""مولّد تلقائياً — مكتبة facets_overview لـ APL.

مكتبة facets_overview للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية facets_overview، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FACETS_OVERVIEW_FUNCS = {
    "فاسيتس_وفيرفيو_أساس_جينيريك_فيتور_إحصاءات_جينيراتور_أساس_جينيريك_فيتور_إحصاءات_جينيراتور": "facets_overview.base_generic_feature_statistics_generator.BaseGenericFeatureStatisticsGenerator",
    "فاسيتس_وفيرفيو_أساس_جينيريك_فيتور_إحصاءات_جينيراتور_أساس_جينيريك_فيتور_إحصاءات_جينيراتور_بروتو_فروم_بيانات_فراميس": "facets_overview.base_generic_feature_statistics_generator.BaseGenericFeatureStatisticsGenerator.ProtoFromDataFrames",
    "فاسيتس_وفيرفيو_أساس_جينيريك_فيتور_إحصاءات_جينيراتور_أساس_جينيريك_فيتور_إحصاءات_جينيراتور_جلب_داتاسيتس_بروتو": "facets_overview.base_generic_feature_statistics_generator.BaseGenericFeatureStatisticsGenerator.GetDatasetsProto",
    "فاسيتس_وفيرفيو_أساس_جينيريك_فيتور_إحصاءات_جينيراتور_أساس_جينيريك_فيتور_إحصاءات_جينيراتور_دتيب_إلى_رقم_كونفيرتير": "facets_overview.base_generic_feature_statistics_generator.BaseGenericFeatureStatisticsGenerator.DtypeToNumberConverter",
    "فاسيتس_وفيرفيو_أساس_جينيريك_فيتور_إحصاءات_جينيراتور_أساس_جينيريك_فيتور_إحصاءات_جينيراتور_دتيب_إلى_نوع": "facets_overview.base_generic_feature_statistics_generator.BaseGenericFeatureStatisticsGenerator.DtypeToType",
    "فاسيتس_وفيرفيو_أساس_جينيريك_فيتور_إحصاءات_جينيراتور_أساس_جينيريك_فيتور_إحصاءات_جينيراتور_نداري_إلى_ينتري": "facets_overview.base_generic_feature_statistics_generator.BaseGenericFeatureStatisticsGenerator.NdarrayToEntry",
    "فاسيتس_وفيرفيو_جينيريك_فيتور_إحصاءات_جينيراتور_جينيريك_فيتور_إحصاءات_جينيراتور": "facets_overview.generic_feature_statistics_generator.GenericFeatureStatisticsGenerator",
}

FACETS_OVERVIEW_CONSTS = {
}

IMPORT_MODULES = ['facets_overview', 'facets_overview.base_generic_feature_statistics_generator', 'facets_overview.generic_feature_statistics_generator']
IMPORT_CHECK = r"(?<![\w.])(?:facets_overview)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FACETS_OVERVIEW_HELP = [
    "# facets_overview - مكتبة facets_overview للغة APL",
]

_FACETS_OVERVIEW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _facets_overview_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FACETS_OVERVIEW_CONSTS:
        return FACETS_OVERVIEW_CONSTS[word]
    if word in FACETS_OVERVIEW_FUNCS:
        return FACETS_OVERVIEW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FACETS_OVERVIEW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FACETS_OVERVIEW_TOKEN.sub(_facets_overview_replace, text)
