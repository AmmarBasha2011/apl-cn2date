"""مولّد تلقائياً — مكتبة cn2date لـ APL.

مكتبة cn2date للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cn2date، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CN2DATE_FUNCS = {
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_بيتوين": "cn2date.datetime.DateBetween",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت": "cn2date.datetime.DateTime",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_آخر_أسبوع": "cn2date.datetime.DateTime.last_week",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_آخر_سنة": "cn2date.datetime.DateTime.last_year",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_آخر_شهر": "cn2date.datetime.DateTime.last_month",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_آخر_كوارتير": "cn2date.datetime.DateTime.last_quarter",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_التالي_أسبوع": "cn2date.datetime.DateTime.next_week",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_التالي_سنة": "cn2date.datetime.DateTime.next_year",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_التالي_شهر": "cn2date.datetime.DateTime.next_month",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_التالي_كوارتير": "cn2date.datetime.DateTime.next_quarter",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_بداية_من_أسبوع": "cn2date.datetime.DateTime.begin_of_week",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_بداية_من_سنة": "cn2date.datetime.DateTime.begin_of_year",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_بداية_من_شهر": "cn2date.datetime.DateTime.begin_of_month",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_بداية_من_كوارتير": "cn2date.datetime.DateTime.begin_of_quarter",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_بداية_من_يوم": "cn2date.datetime.DateTime.begin_of_day",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_تاريخ_ووقت": "cn2date.datetime.DateTime.datetime",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_تومورو": "cn2date.datetime.DateTime.tomorrow",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_من": "cn2date.datetime.DateTime.of",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_نهاية_من_أسبوع": "cn2date.datetime.DateTime.end_of_week",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_نهاية_من_سنة": "cn2date.datetime.DateTime.end_of_year",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_نهاية_من_شهر": "cn2date.datetime.DateTime.end_of_month",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_نهاية_من_كوارتير": "cn2date.datetime.DateTime.end_of_quarter",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_نهاية_من_يوم": "cn2date.datetime.DateTime.end_of_day",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_نو": "cn2date.datetime.DateTime.now",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_وفسيت_أسبوع": "cn2date.datetime.DateTime.offset_week",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_وفسيت_سنة": "cn2date.datetime.DateTime.offset_year",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_وفسيت_شهر": "cn2date.datetime.DateTime.offset_month",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_وفسيت_كوارتير": "cn2date.datetime.DateTime.offset_quarter",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_وفسيت_يوم": "cn2date.datetime.DateTime.offset_day",
    "كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_يستيردي": "cn2date.datetime.DateTime.yesterday",
    "كن_2_تاريخ_ترانسفورم_ترانسفورم": "cn2date.transform.transform",
    "كن_2_تاريخ_ترانسفورم_ترانسفورم_خيارات": "cn2date.transform.TransformOptions",
    "كن_2_تاريخ_ترانسفورم_تشين_تاريخ_ترانسفورمير": "cn2date.transform.ChineDateTransformer",
    "كن_2_تاريخ_ترانسفورم_تشين_تاريخ_ترانسفورمير_أيام": "cn2date.transform.ChineDateTransformer.days",
    "كن_2_تاريخ_ترانسفورم_تشين_تاريخ_ترانسفورمير_ترانسفورم": "cn2date.transform.ChineDateTransformer.transform",
    "كن_2_تاريخ_ترانسفورم_تشين_تاريخ_ترانسفورمير_كوارتيرس": "cn2date.transform.ChineDateTransformer.quarters",
    "كن_2_تاريخ_ترانسفورم_تشين_تاريخ_ترانسفورمير_لونج_وقت": "cn2date.transform.ChineDateTransformer.long_time",
    "كن_2_تاريخ_ترانسفورم_تشين_تاريخ_ترانسفورمير_مونثس": "cn2date.transform.ChineDateTransformer.months",
    "كن_2_تاريخ_ترانسفورم_تشين_تاريخ_ترانسفورمير_ويكس": "cn2date.transform.ChineDateTransformer.weeks",
    "كن_2_تاريخ_ترانسفورم_تشين_تاريخ_ترانسفورمير_يرس": "cn2date.transform.ChineDateTransformer.years",
    "كن_2_تاريخ_ترانسفورم_نورم_تاريخ_ترانسفورمير": "cn2date.transform.NormDateTransformer",
    "كن_2_تاريخ_ترانسفورم_نورم_تاريخ_ترانسفورمير_أيام": "cn2date.transform.NormDateTransformer.days",
    "كن_2_تاريخ_ترانسفورم_نورم_تاريخ_ترانسفورمير_ترانسفورم": "cn2date.transform.NormDateTransformer.transform",
    "كن_2_تاريخ_ترانسفورم_نورم_تاريخ_ترانسفورمير_مونثس": "cn2date.transform.NormDateTransformer.months",
    "كن_2_تاريخ_ترانسفورم_نورم_تاريخ_ترانسفورمير_يرس": "cn2date.transform.NormDateTransformer.years",
    "كن_2_تاريخ_كن_2_تاريخ_بارس": "cn2date.cn2date.parse",
}

CN2DATE_CONSTS = {
    "كن_2_تاريخ_كن_2_تاريخ_CHINE_DATE_جرامار_FILE": "cn2date.cn2date.CHINE_DATE_GRAMMAR_FILE",
    "كن_2_تاريخ_كن_2_تاريخ_NORM_DATE_جرامار_FILE": "cn2date.cn2date.NORM_DATE_GRAMMAR_FILE",
}

IMPORT_MODULES = ['cn2date', 'cn2date.cn2date', 'cn2date.datetime', 'cn2date.transform']
IMPORT_CHECK = r"(?<![\w.])(?:cn2date)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CN2DATE_HELP = [
    "# cn2date - مكتبة cn2date للغة APL",
]

_CN2DATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cn2date_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CN2DATE_CONSTS:
        return CN2DATE_CONSTS[word]
    if word in CN2DATE_FUNCS:
        return CN2DATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CN2DATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CN2DATE_TOKEN.sub(_cn2date_replace, text)
