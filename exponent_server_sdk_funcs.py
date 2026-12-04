"""مولّد تلقائياً — مكتبة exponent_server_sdk لـ APL.

مكتبة exponent_server_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية exponent_server_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EXPONENT_SERVER_SDK_FUNCS = {
    "يكسبونينت_سيرفير_سدك_بوش_تيكيت": "exponent_server_sdk.PushTicket",
    "يكسبونينت_سيرفير_سدك_بوش_تيكيت_خطأ": "exponent_server_sdk.PushTicketError",
    "يكسبونينت_سيرفير_سدك_بوش_تيكيت_فاليدات_ريسبونس": "exponent_server_sdk.PushTicket.validate_response",
    "يكسبونينت_سيرفير_سدك_بوش_تيكيت_هل_سوكسيس": "exponent_server_sdk.PushTicket.is_success",
    "يكسبونينت_سيرفير_سدك_بوش_ريسيبت": "exponent_server_sdk.PushReceipt",
    "يكسبونينت_سيرفير_سدك_بوش_ريسيبت_فاليدات_ريسبونس": "exponent_server_sdk.PushReceipt.validate_response",
    "يكسبونينت_سيرفير_سدك_بوش_ريسيبت_هل_سوكسيس": "exponent_server_sdk.PushReceipt.is_success",
    "يكسبونينت_سيرفير_سدك_بوش_سيرفير_خطأ": "exponent_server_sdk.PushServerError",
    "يكسبونينت_سيرفير_سدك_بوش_كلينت": "exponent_server_sdk.PushClient",
    "يكسبونينت_سيرفير_سدك_بوش_كلينت_بوبليش": "exponent_server_sdk.PushClient.publish",
    "يكسبونينت_سيرفير_سدك_بوش_كلينت_بوبليش_مولتيبل": "exponent_server_sdk.PushClient.publish_multiple",
    "يكسبونينت_سيرفير_سدك_بوش_كلينت_تشيك_ريسيبتس": "exponent_server_sdk.PushClient.check_receipts",
    "يكسبونينت_سيرفير_سدك_بوش_كلينت_تشيك_ريسيبتس_مولتيبل": "exponent_server_sdk.PushClient.check_receipts_multiple",
    "يكسبونينت_سيرفير_سدك_بوش_كلينت_فاليدات_اند_جلب_ريسيبتس": "exponent_server_sdk.PushClient.validate_and_get_receipts",
    "يكسبونينت_سيرفير_سدك_بوش_كلينت_هل_يكسبونينت_بوش_توكين": "exponent_server_sdk.PushClient.is_exponent_push_token",
    "يكسبونينت_سيرفير_سدك_بوش_ميساج": "exponent_server_sdk.PushMessage",
    "يكسبونينت_سيرفير_سدك_بوش_ميساج_جلب_بيلود": "exponent_server_sdk.PushMessage.get_payload",
    "يكسبونينت_سيرفير_سدك_ديفيك_نوت_ريجيستيريد_خطأ": "exponent_server_sdk.DeviceNotRegisteredError",
    "يكسبونينت_سيرفير_سدك_ميساج_تو_بيج_خطأ": "exponent_server_sdk.MessageTooBigError",
    "يكسبونينت_سيرفير_سدك_ميساج_معدل_يكسيديد_خطأ": "exponent_server_sdk.MessageRateExceededError",
    "يكسبونينت_سيرفير_سدك_ينفاليد_كريدينتيالس_خطأ": "exponent_server_sdk.InvalidCredentialsError",
}

EXPONENT_SERVER_SDK_CONSTS = {
    "يكسبونينت_سيرفير_سدك_بوش_تيكيت_ERROR_ديفيك_NOT_ريجيستيريد": "exponent_server_sdk.PushTicket.ERROR_DEVICE_NOT_REGISTERED",
    "يكسبونينت_سيرفير_سدك_بوش_تيكيت_ERROR_ستاتوس": "exponent_server_sdk.PushTicket.ERROR_STATUS",
    "يكسبونينت_سيرفير_سدك_بوش_تيكيت_ERROR_ميساج_RATE_يكسيديد": "exponent_server_sdk.PushTicket.ERROR_MESSAGE_RATE_EXCEEDED",
    "يكسبونينت_سيرفير_سدك_بوش_تيكيت_ERROR_ميساج_TOO_BIG": "exponent_server_sdk.PushTicket.ERROR_MESSAGE_TOO_BIG",
    "يكسبونينت_سيرفير_سدك_بوش_تيكيت_سوكسيس_ستاتوس": "exponent_server_sdk.PushTicket.SUCCESS_STATUS",
    "يكسبونينت_سيرفير_سدك_بوش_ريسيبت_ERROR_ديفيك_NOT_ريجيستيريد": "exponent_server_sdk.PushReceipt.ERROR_DEVICE_NOT_REGISTERED",
    "يكسبونينت_سيرفير_سدك_بوش_ريسيبت_ERROR_ستاتوس": "exponent_server_sdk.PushReceipt.ERROR_STATUS",
    "يكسبونينت_سيرفير_سدك_بوش_ريسيبت_ERROR_ميساج_RATE_يكسيديد": "exponent_server_sdk.PushReceipt.ERROR_MESSAGE_RATE_EXCEEDED",
    "يكسبونينت_سيرفير_سدك_بوش_ريسيبت_ERROR_ميساج_TOO_BIG": "exponent_server_sdk.PushReceipt.ERROR_MESSAGE_TOO_BIG",
    "يكسبونينت_سيرفير_سدك_بوش_ريسيبت_سوكسيس_ستاتوس": "exponent_server_sdk.PushReceipt.SUCCESS_STATUS",
    "يكسبونينت_سيرفير_سدك_بوش_ريسيبت_ينفاليد_كريدينتيالس": "exponent_server_sdk.PushReceipt.INVALID_CREDENTIALS",
    "يكسبونينت_سيرفير_سدك_بوش_كلينت_افتراضي_BASE_API_URL": "exponent_server_sdk.PushClient.DEFAULT_BASE_API_URL",
    "يكسبونينت_سيرفير_سدك_بوش_كلينت_افتراضي_HOST": "exponent_server_sdk.PushClient.DEFAULT_HOST",
    "يكسبونينت_سيرفير_سدك_بوش_كلينت_افتراضي_MAX_ريسيبت_COUNT": "exponent_server_sdk.PushClient.DEFAULT_MAX_RECEIPT_COUNT",
    "يكسبونينت_سيرفير_سدك_بوش_كلينت_افتراضي_MAX_ميساج_COUNT": "exponent_server_sdk.PushClient.DEFAULT_MAX_MESSAGE_COUNT",
}

IMPORT_MODULES = ['exponent_server_sdk']
IMPORT_CHECK = r"(?<![\w.])(?:exponent_server_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EXPONENT_SERVER_SDK_HELP = [
    "# exponent_server_sdk - مكتبة exponent_server_sdk للغة APL",
]

_EXPONENT_SERVER_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _exponent_server_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EXPONENT_SERVER_SDK_CONSTS:
        return EXPONENT_SERVER_SDK_CONSTS[word]
    if word in EXPONENT_SERVER_SDK_FUNCS:
        return EXPONENT_SERVER_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EXPONENT_SERVER_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EXPONENT_SERVER_SDK_TOKEN.sub(_exponent_server_sdk_replace, text)
