"""مولّد تلقائياً — مكتبة rangehttpserver لـ APL.

مكتبة RangeHTTPServer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية RangeHTTPServer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RANGEHTTPSERVER_FUNCS = {
    "مدى_HTTP_سيرفير_انسخ_بيت_مدى": "RangeHTTPServer.copy_byte_range",
    "مدى_HTTP_سيرفير_بارس_بيت_مدى": "RangeHTTPServer.parse_byte_range",
    "مدى_HTTP_سيرفير_مدى_ريكويست_هاندلير": "RangeHTTPServer.RangeRequestHandler",
    "مدى_HTTP_سيرفير_مدى_ريكويست_هاندلير_سيند_رأس": "RangeHTTPServer.RangeRequestHandler.send_head",
    "مدى_HTTP_سيرفير_مدى_ريكويست_هاندلير_كوبيفيل": "RangeHTTPServer.RangeRequestHandler.copyfile",
    "مدى_HTTP_سيرفير_مدى_ريكويست_هاندلير_نهاية_هيديرس": "RangeHTTPServer.RangeRequestHandler.end_headers",
}

RANGEHTTPSERVER_CONSTS = {
}

IMPORT_MODULES = ['RangeHTTPServer']
IMPORT_CHECK = r"(?<![\w.])(?:RangeHTTPServer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RANGEHTTPSERVER_HELP = [
    "# rangehttpserver - مكتبة RangeHTTPServer للغة APL",
]

_RANGEHTTPSERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rangehttpserver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RANGEHTTPSERVER_CONSTS:
        return RANGEHTTPSERVER_CONSTS[word]
    if word in RANGEHTTPSERVER_FUNCS:
        return RANGEHTTPSERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RANGEHTTPSERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RANGEHTTPSERVER_TOKEN.sub(_rangehttpserver_replace, text)
