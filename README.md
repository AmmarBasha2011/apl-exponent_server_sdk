# مكتبة exponent_server_sdk للغة APL

مكتبة exponent_server_sdk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `exponent_server_sdk`.

## التثبيت

```
عمار مكتبة تحميل exponent_server_sdk
```

أو من داخل مشروعك:

```apl
استورد exponent_server_sdk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `exponent_server_sdk`، فلازم تكون متسطبة:

```
pip install exponent_server_sdk
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 21، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكسبونينت_سيرفير_سدك_بوش_تيكيت` | `exponent_server_sdk.PushTicket` | دالة |
| `يكسبونينت_سيرفير_سدك_بوش_تيكيت_خطأ` | `exponent_server_sdk.PushTicketError` | دالة |
| `يكسبونينت_سيرفير_سدك_بوش_تيكيت_فاليدات_ريسبونس` | `exponent_server_sdk.PushTicket.validate_response` | دالة |
| `يكسبونينت_سيرفير_سدك_بوش_تيكيت_هل_سوكسيس` | `exponent_server_sdk.PushTicket.is_success` | دالة |
| `يكسبونينت_سيرفير_سدك_بوش_ريسيبت` | `exponent_server_sdk.PushReceipt` | دالة |
| `يكسبونينت_سيرفير_سدك_بوش_ريسيبت_فاليدات_ريسبونس` | `exponent_server_sdk.PushReceipt.validate_response` | دالة |
| `يكسبونينت_سيرفير_سدك_بوش_ريسيبت_هل_سوكسيس` | `exponent_server_sdk.PushReceipt.is_success` | دالة |
| `يكسبونينت_سيرفير_سدك_بوش_سيرفير_خطأ` | `exponent_server_sdk.PushServerError` | دالة |
| `يكسبونينت_سيرفير_سدك_بوش_كلينت` | `exponent_server_sdk.PushClient` | دالة |
| `يكسبونينت_سيرفير_سدك_بوش_كلينت_بوبليش` | `exponent_server_sdk.PushClient.publish` | دالة |
| `يكسبونينت_سيرفير_سدك_بوش_كلينت_بوبليش_مولتيبل` | `exponent_server_sdk.PushClient.publish_multiple` | دالة |
| `يكسبونينت_سيرفير_سدك_بوش_كلينت_تشيك_ريسيبتس` | `exponent_server_sdk.PushClient.check_receipts` | دالة |
| `يكسبونينت_سيرفير_سدك_بوش_كلينت_تشيك_ريسيبتس_مولتيبل` | `exponent_server_sdk.PushClient.check_receipts_multiple` | دالة |
| `يكسبونينت_سيرفير_سدك_بوش_كلينت_فاليدات_اند_جلب_ريسيبتس` | `exponent_server_sdk.PushClient.validate_and_get_receipts` | دالة |
| `يكسبونينت_سيرفير_سدك_بوش_كلينت_هل_يكسبونينت_بوش_توكين` | `exponent_server_sdk.PushClient.is_exponent_push_token` | دالة |
| `يكسبونينت_سيرفير_سدك_بوش_ميساج` | `exponent_server_sdk.PushMessage` | دالة |
| `يكسبونينت_سيرفير_سدك_بوش_ميساج_جلب_بيلود` | `exponent_server_sdk.PushMessage.get_payload` | دالة |
| `يكسبونينت_سيرفير_سدك_ديفيك_نوت_ريجيستيريد_خطأ` | `exponent_server_sdk.DeviceNotRegisteredError` | دالة |
| `يكسبونينت_سيرفير_سدك_ميساج_تو_بيج_خطأ` | `exponent_server_sdk.MessageTooBigError` | دالة |
| `يكسبونينت_سيرفير_سدك_ميساج_معدل_يكسيديد_خطأ` | `exponent_server_sdk.MessageRateExceededError` | دالة |
| `يكسبونينت_سيرفير_سدك_ينفاليد_كريدينتيالس_خطأ` | `exponent_server_sdk.InvalidCredentialsError` | دالة |
| `يكسبونينت_سيرفير_سدك_بوش_تيكيت_ERROR_ديفيك_NOT_ريجيستيريد` | `exponent_server_sdk.PushTicket.ERROR_DEVICE_NOT_REGISTERED` | ثابت |
| `يكسبونينت_سيرفير_سدك_بوش_تيكيت_ERROR_ستاتوس` | `exponent_server_sdk.PushTicket.ERROR_STATUS` | ثابت |
| `يكسبونينت_سيرفير_سدك_بوش_تيكيت_ERROR_ميساج_RATE_يكسيديد` | `exponent_server_sdk.PushTicket.ERROR_MESSAGE_RATE_EXCEEDED` | ثابت |
| `يكسبونينت_سيرفير_سدك_بوش_تيكيت_ERROR_ميساج_TOO_BIG` | `exponent_server_sdk.PushTicket.ERROR_MESSAGE_TOO_BIG` | ثابت |
| `يكسبونينت_سيرفير_سدك_بوش_تيكيت_سوكسيس_ستاتوس` | `exponent_server_sdk.PushTicket.SUCCESS_STATUS` | ثابت |
| `يكسبونينت_سيرفير_سدك_بوش_ريسيبت_ERROR_ديفيك_NOT_ريجيستيريد` | `exponent_server_sdk.PushReceipt.ERROR_DEVICE_NOT_REGISTERED` | ثابت |
| `يكسبونينت_سيرفير_سدك_بوش_ريسيبت_ERROR_ستاتوس` | `exponent_server_sdk.PushReceipt.ERROR_STATUS` | ثابت |
| `يكسبونينت_سيرفير_سدك_بوش_ريسيبت_ERROR_ميساج_RATE_يكسيديد` | `exponent_server_sdk.PushReceipt.ERROR_MESSAGE_RATE_EXCEEDED` | ثابت |
| `يكسبونينت_سيرفير_سدك_بوش_ريسيبت_ERROR_ميساج_TOO_BIG` | `exponent_server_sdk.PushReceipt.ERROR_MESSAGE_TOO_BIG` | ثابت |
| `يكسبونينت_سيرفير_سدك_بوش_ريسيبت_سوكسيس_ستاتوس` | `exponent_server_sdk.PushReceipt.SUCCESS_STATUS` | ثابت |
| `يكسبونينت_سيرفير_سدك_بوش_ريسيبت_ينفاليد_كريدينتيالس` | `exponent_server_sdk.PushReceipt.INVALID_CREDENTIALS` | ثابت |
| `يكسبونينت_سيرفير_سدك_بوش_كلينت_افتراضي_BASE_API_URL` | `exponent_server_sdk.PushClient.DEFAULT_BASE_API_URL` | ثابت |
| `يكسبونينت_سيرفير_سدك_بوش_كلينت_افتراضي_HOST` | `exponent_server_sdk.PushClient.DEFAULT_HOST` | ثابت |
| `يكسبونينت_سيرفير_سدك_بوش_كلينت_افتراضي_MAX_ريسيبت_COUNT` | `exponent_server_sdk.PushClient.DEFAULT_MAX_RECEIPT_COUNT` | ثابت |
| `يكسبونينت_سيرفير_سدك_بوش_كلينت_افتراضي_MAX_ميساج_COUNT` | `exponent_server_sdk.PushClient.DEFAULT_MAX_MESSAGE_COUNT` | ثابت |
