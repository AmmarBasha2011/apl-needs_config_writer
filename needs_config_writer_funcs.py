"""مولّد تلقائياً — مكتبة needs_config_writer لـ APL.

مكتبة needs_config_writer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية needs_config_writer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NEEDS_CONFIG_WRITER_FUNCS = {
    "نيدس_إعداد_وريتير_بويلدير_اكتب_نيدسكفج_ملف": "needs_config_writer.builder.write_needscfg_file",
    "نيدس_إعداد_وريتير_بويلدير_نيدسكفج_بويلدير": "needs_config_writer.builder.NeedscfgBuilder",
    "نيدس_إعداد_وريتير_بويلدير_نيدسكفج_بويلدير_اكتب_دوك": "needs_config_writer.builder.NeedscfgBuilder.write_doc",
    "نيدس_إعداد_وريتير_بويلدير_نيدسكفج_بويلدير_بريبار_وريتينج": "needs_config_writer.builder.NeedscfgBuilder.prepare_writing",
    "نيدس_إعداد_وريتير_بويلدير_نيدسكفج_بويلدير_جلب_اوتداتيد_دوكس": "needs_config_writer.builder.NeedscfgBuilder.get_outdated_docs",
    "نيدس_إعداد_وريتير_بويلدير_نيدسكفج_بويلدير_جلب_تارجيت_وري": "needs_config_writer.builder.NeedscfgBuilder.get_target_uri",
    "نيدس_إعداد_وريتير_بويلدير_نيدسكفج_بويلدير_فينيش": "needs_config_writer.builder.NeedscfgBuilder.finish",
    "نيدس_إعداد_وريتير_بويلدير_نيدسكفج_بويلدير_ينيت": "needs_config_writer.builder.NeedscfgBuilder.init",
    "نيدس_إعداد_وريتير_تسجيل_جلب_لوجير": "needs_config_writer.logging.get_logger",
    "نيدس_إعداد_وريتير_تسجيل_سجل_وارنينج": "needs_config_writer.logging.log_warning",
    "نيدس_إعداد_وريتير_سيتوب": "needs_config_writer.setup",
    "نيدس_إعداد_وريتير_مين_اكتب": "needs_config_writer.main.write",
    "نيدس_إعداد_وريتير_مين_سيتوب": "needs_config_writer.main.setup",
    "نيدس_إعداد_وريتير_وتيلس_ريسولف_مسار_تيمبلات": "needs_config_writer.utils.resolve_path_template",
    "نيدس_إعداد_وريتير_وتيلس_ريلاتيفيز_مسار": "needs_config_writer.utils.relativize_path",
    "نيدس_إعداد_وريتير_وتيلس_مطابقات_مسار_باتيرن": "needs_config_writer.utils.matches_path_pattern",
}

NEEDS_CONFIG_WRITER_CONSTS = {
}

IMPORT_MODULES = ['needs_config_writer', 'needs_config_writer.builder', 'needs_config_writer.logging', 'needs_config_writer.main', 'needs_config_writer.utils']
IMPORT_CHECK = r"(?<![\w.])(?:needs_config_writer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NEEDS_CONFIG_WRITER_HELP = [
    "# needs_config_writer - مكتبة needs_config_writer للغة APL",
]

_NEEDS_CONFIG_WRITER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _needs_config_writer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NEEDS_CONFIG_WRITER_CONSTS:
        return NEEDS_CONFIG_WRITER_CONSTS[word]
    if word in NEEDS_CONFIG_WRITER_FUNCS:
        return NEEDS_CONFIG_WRITER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NEEDS_CONFIG_WRITER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NEEDS_CONFIG_WRITER_TOKEN.sub(_needs_config_writer_replace, text)
