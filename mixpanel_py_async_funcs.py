"""مولّد تلقائياً — مكتبة mixpanel_py_async لـ APL.

مكتبة mixpanel_async للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mixpanel_async، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MIXPANEL_PY_ASYNC_FUNCS = {
    "ميكسبانيل_اسينك_اسينك_بوفيريد_كونسومير_اسينك_بوفيريد_كونسومير": "mixpanel_async.async_buffered_consumer.AsyncBufferedConsumer",
    "ميكسبانيل_اسينك_اسينك_بوفيريد_كونسومير_اسينك_بوفيريد_كونسومير_ترانسفير_بوفيرس": "mixpanel_async.async_buffered_consumer.AsyncBufferedConsumer.transfer_buffers",
    "ميكسبانيل_اسينك_اسينك_بوفيريد_كونسومير_اسينك_بوفيريد_كونسومير_سيند": "mixpanel_async.async_buffered_consumer.AsyncBufferedConsumer.send",
    "ميكسبانيل_اسينك_اسينك_بوفيريد_كونسومير_اسينك_بوفيريد_كونسومير_فلوش": "mixpanel_async.async_buffered_consumer.AsyncBufferedConsumer.flush",
    "ميكسبانيل_اسينك_اسينك_بوفيريد_كونسومير_فلوش_ثريد": "mixpanel_async.async_buffered_consumer.FlushThread",
    "ميكسبانيل_اسينك_اسينك_بوفيريد_كونسومير_فلوش_ثريد_شغّل": "mixpanel_async.async_buffered_consumer.FlushThread.run",
}

MIXPANEL_PY_ASYNC_CONSTS = {
    "ميكسبانيل_اسينك_اسينك_بوفيريد_كونسومير_اسينك_بوفيريد_كونسومير_ALL": "mixpanel_async.async_buffered_consumer.AsyncBufferedConsumer.ALL",
    "ميكسبانيل_اسينك_اسينك_بوفيريد_كونسومير_اسينك_بوفيريد_كونسومير_يندبوينت": "mixpanel_async.async_buffered_consumer.AsyncBufferedConsumer.ENDPOINT",
}

IMPORT_MODULES = ['mixpanel_async', 'mixpanel_async.async_buffered_consumer']
IMPORT_CHECK = r"(?<![\w.])(?:mixpanel_async)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MIXPANEL_PY_ASYNC_HELP = [
    "# mixpanel_py_async - مكتبة mixpanel_async للغة APL",
]

_MIXPANEL_PY_ASYNC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mixpanel_py_async_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MIXPANEL_PY_ASYNC_CONSTS:
        return MIXPANEL_PY_ASYNC_CONSTS[word]
    if word in MIXPANEL_PY_ASYNC_FUNCS:
        return MIXPANEL_PY_ASYNC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MIXPANEL_PY_ASYNC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MIXPANEL_PY_ASYNC_TOKEN.sub(_mixpanel_py_async_replace, text)
