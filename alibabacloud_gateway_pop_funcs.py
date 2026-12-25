"""مولّد تلقائياً — مكتبة alibabacloud_gateway_pop لـ APL.

مكتبة alibabacloud_gateway_pop للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية alibabacloud_gateway_pop، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALIBABACLOUD_GATEWAY_POP_FUNCS = {
    "علي_بابا_جات_واي_پوپ_كلينت_كلينت": "alibabacloud_gateway_pop.client.Client",
    "علي_بابا_جات_واي_پوپ_كلينت_كلينت_افتراضي_أي": "alibabacloud_gateway_pop.client.Client.default_any",
    "علي_بابا_جات_واي_پوپ_كلينت_كلينت_بويلد_كانونيكاليزيد_ريساورك": "alibabacloud_gateway_pop.client.Client.build_canonicalized_resource",
    "علي_بابا_جات_واي_پوپ_كلينت_كلينت_بويلد_كانونيكاليزيد_هيديرس": "alibabacloud_gateway_pop.client.Client.build_canonicalized_headers",
    "علي_بابا_جات_واي_پوپ_كلينت_كلينت_جلب_اوثوريزاتيون": "alibabacloud_gateway_pop.client.Client.get_authorization",
    "علي_بابا_جات_واي_پوپ_كلينت_كلينت_جلب_ريجيون": "alibabacloud_gateway_pop.client.Client.get_region",
    "علي_بابا_جات_واي_پوپ_كلينت_كلينت_جلب_سيجناتور": "alibabacloud_gateway_pop.client.Client.get_signature",
    "علي_بابا_جات_واي_پوپ_كلينت_كلينت_جلب_سيجنيد_هيديرس": "alibabacloud_gateway_pop.client.Client.get_signed_headers",
    "علي_بابا_جات_واي_پوپ_كلينت_كلينت_جلب_سيجنينجكي": "alibabacloud_gateway_pop.client.Client.get_signingkey",
    "علي_بابا_جات_واي_پوپ_كلينت_كلينت_جلب_يندبوينت": "alibabacloud_gateway_pop.client.Client.get_endpoint",
    "علي_بابا_جات_واي_پوپ_كلينت_كلينت_فاليدات_سيجنيد_هيديرس": "alibabacloud_gateway_pop.client.Client.validate_signed_headers",
    "علي_بابا_جات_واي_پوپ_كلينت_كلينت_موديفي_ريسبونس": "alibabacloud_gateway_pop.client.Client.modify_response",
    "علي_بابا_جات_واي_پوپ_كلينت_كلينت_موديفي_ريسبونس_اسينك": "alibabacloud_gateway_pop.client.Client.modify_response_async",
    "علي_بابا_جات_واي_پوپ_كلينت_كلينت_موديفي_ريكويست": "alibabacloud_gateway_pop.client.Client.modify_request",
    "علي_بابا_جات_واي_پوپ_كلينت_كلينت_موديفي_ريكويست_اسينك": "alibabacloud_gateway_pop.client.Client.modify_request_async",
    "علي_بابا_جات_واي_پوپ_كلينت_كلينت_موديفي_كونفيجوراتيون": "alibabacloud_gateway_pop.client.Client.modify_configuration",
    "علي_بابا_جات_واي_پوپ_كلينت_كلينت_موديفي_كونفيجوراتيون_اسينك": "alibabacloud_gateway_pop.client.Client.modify_configuration_async",
}

ALIBABACLOUD_GATEWAY_POP_CONSTS = {
}

IMPORT_MODULES = ['alibabacloud_gateway_pop', 'alibabacloud_gateway_pop.client']
IMPORT_CHECK = r"(?<![\w.])(?:alibabacloud_gateway_pop)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALIBABACLOUD_GATEWAY_POP_HELP = [
    "# alibabacloud_gateway_pop - مكتبة alibabacloud_gateway_pop للغة APL",
]

_ALIBABACLOUD_GATEWAY_POP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _alibabacloud_gateway_pop_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALIBABACLOUD_GATEWAY_POP_CONSTS:
        return ALIBABACLOUD_GATEWAY_POP_CONSTS[word]
    if word in ALIBABACLOUD_GATEWAY_POP_FUNCS:
        return ALIBABACLOUD_GATEWAY_POP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALIBABACLOUD_GATEWAY_POP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALIBABACLOUD_GATEWAY_POP_TOKEN.sub(_alibabacloud_gateway_pop_replace, text)
