"""مولّد تلقائياً — مكتبة frozen_flask لـ APL.

مكتبة flask_frozen للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_frozen، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FROZEN_FLASK_FUNCS = {
    "فلاسك_فروزين_باتش_ورل_فور": "flask_frozen.patch_url_for",
    "فلاسك_فروزين_باج": "flask_frozen.Page",
    "فلاسك_فروزين_ريديريكت_وارنينج": "flask_frozen.RedirectWarning",
    "فلاسك_فروزين_ريلاتيف_ورل_فور": "flask_frozen.relative_url_for",
    "فلاسك_فروزين_سكريبت_اسم_ميدليوار": "flask_frozen.script_name_middleware",
    "فلاسك_فروزين_فروزين_فلاسك_وارنينج": "flask_frozen.FrozenFlaskWarning",
    "فلاسك_فروزين_فريزير": "flask_frozen.Freezer",
    "فلاسك_فروزين_فريزير_ريجيستير_جينيراتور": "flask_frozen.Freezer.register_generator",
    "فلاسك_فروزين_فريزير_ستاتيك_فيليس_ورلس": "flask_frozen.Freezer.static_files_urls",
    "فلاسك_فروزين_فريزير_سيرف": "flask_frozen.Freezer.serve",
    "فلاسك_فروزين_فريزير_شغّل": "flask_frozen.Freezer.run",
    "فلاسك_فروزين_فريزير_فريز": "flask_frozen.Freezer.freeze",
    "فلاسك_فروزين_فريزير_فريز_يلد": "flask_frozen.Freezer.freeze_yield",
    "فلاسك_فروزين_فريزير_كل_ورلس": "flask_frozen.Freezer.all_urls",
    "فلاسك_فروزين_فريزير_ماك_ستاتيك_اب": "flask_frozen.Freezer.make_static_app",
    "فلاسك_فروزين_فريزير_نو_ارجومينت_روليس_ورلس": "flask_frozen.Freezer.no_argument_rules_urls",
    "فلاسك_فروزين_فريزير_ورلباث_إلى_فيليباث": "flask_frozen.Freezer.urlpath_to_filepath",
    "فلاسك_فروزين_فريزير_ينيت_اب": "flask_frozen.Freezer.init_app",
    "فلاسك_فروزين_كونديتيونال_كونتيكست": "flask_frozen.conditional_context",
    "فلاسك_فروزين_ميثود_سيلف": "flask_frozen.method_self",
    "فلاسك_فروزين_ميسينج_URL_جينيراتور_وارنينج": "flask_frozen.MissingURLGeneratorWarning",
    "فلاسك_فروزين_ميميتيب_ميسماتش_وارنينج": "flask_frozen.MimetypeMismatchWarning",
    "فلاسك_فروزين_نوت_فاوند_وارنينج": "flask_frozen.NotFoundWarning",
    "فلاسك_فروزين_والك_ديريكتوري": "flask_frozen.walk_directory",
    "فلاسك_فروزين_ورل_فور_لوجير": "flask_frozen.UrlForLogger",
    "فلاسك_فروزين_ورل_فور_لوجير_تكرار_كالس": "flask_frozen.UrlForLogger.iter_calls",
    "فلاسك_فروزين_ونوراب_ميثود": "flask_frozen.unwrap_method",
}

FROZEN_FLASK_CONSTS = {
    "فلاسك_فروزين_فيرسيون": "flask_frozen.VERSION",
}

IMPORT_MODULES = ['flask_frozen']
IMPORT_CHECK = r"(?<![\w.])(?:flask_frozen)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FROZEN_FLASK_HELP = [
    "# frozen_flask - مكتبة flask_frozen للغة APL",
]

_FROZEN_FLASK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _frozen_flask_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FROZEN_FLASK_CONSTS:
        return FROZEN_FLASK_CONSTS[word]
    if word in FROZEN_FLASK_FUNCS:
        return FROZEN_FLASK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FROZEN_FLASK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FROZEN_FLASK_TOKEN.sub(_frozen_flask_replace, text)
