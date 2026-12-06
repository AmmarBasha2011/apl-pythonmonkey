"""مولّد تلقائياً — مكتبة pythonmonkey لـ APL.

مكتبة pythonmonkey للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pythonmonkey، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHONMONKEY_FUNCS = {
    "بيثونمونكي_JS_فونكتيون_بروكسي": "pythonmonkey.JSFunctionProxy",
    "بيثونمونكي_JS_ميثود_بروكسي": "pythonmonkey.JSMethodProxy",
    "بيثونمونكي_بيثونمونكي_إيقاف": "pythonmonkey.pythonmonkey.stop",
    "بيثونمونكي_بيثونمونكي_انتظار": "pythonmonkey.pythonmonkey.wait",
    "بيثونمونكي_بيثونمونكي_كوليكت": "pythonmonkey.pythonmonkey.collect",
    "بيثونمونكي_بيثونمونكي_هل_كومبيلابل_ونيت": "pythonmonkey.pythonmonkey.isCompilableUnit",
    "بيثونمونكي_بيثونمونكي_يفال": "pythonmonkey.pythonmonkey.eval",
    "بيثونمونكي_سبيدير_مونكي_خطأ": "pythonmonkey.SpiderMonkeyError",
    "بيثونمونكي_كلي_بمجس_ريبل": "pythonmonkey.cli.pmjs.repl",
    "بيثونمونكي_كلي_بمجس_مين": "pythonmonkey.cli.pmjs.main",
    "بيثونمونكي_كلي_بمجس_وساج": "pythonmonkey.cli.pmjs.usage",
    "بيثونمونكي_كلي_بمجس_ينيت_جلوبال_ثيس": "pythonmonkey.cli.pmjs.initGlobalThis",
    "بيثونمونكي_نول": "pythonmonkey.null",
    "بيثونمونكي_هيلبيرس_تيبيوف": "pythonmonkey.helpers.typeof",
    "بيثونمونكي_هيلبيرس_جديد": "pythonmonkey.helpers.new",
    "بيثونمونكي_هيلبيرس_سيمبل_ونكاوغت_استثناء_هاندلير": "pythonmonkey.helpers.simpleUncaughtExceptionHandler",
}

PYTHONMONKEY_CONSTS = {
}

IMPORT_MODULES = ['pythonmonkey', 'pythonmonkey.cli.pmjs', 'pythonmonkey.helpers', 'pythonmonkey.pythonmonkey', 'pythonmonkey.require']
IMPORT_CHECK = r"(?<![\w.])(?:pythonmonkey)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHONMONKEY_HELP = [
    "# pythonmonkey - مكتبة pythonmonkey للغة APL",
]

_PYTHONMONKEY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pythonmonkey_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHONMONKEY_CONSTS:
        return PYTHONMONKEY_CONSTS[word]
    if word in PYTHONMONKEY_FUNCS:
        return PYTHONMONKEY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHONMONKEY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHONMONKEY_TOKEN.sub(_pythonmonkey_replace, text)
