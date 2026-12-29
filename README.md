Last updated: 2026-12-04

# مكتبة rangehttpserver للغة APL

مكتبة RangeHTTPServer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `RangeHTTPServer`.

## التثبيت

```
عمار مكتبة تحميل rangehttpserver
```

أو من داخل مشروعك:

```apl
استورد RangeHTTPServer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `RangeHTTPServer`، فلازم تكون متسطبة:

```
pip install rangehttpserver
```

## الكلمات اللي بتضيفها

**6 عنصراً عربياً** (الدوال: 6، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مدى_HTTP_سيرفير_انسخ_بيت_مدى` | `RangeHTTPServer.copy_byte_range` | دالة |
| `مدى_HTTP_سيرفير_بارس_بيت_مدى` | `RangeHTTPServer.parse_byte_range` | دالة |
| `مدى_HTTP_سيرفير_مدى_ريكويست_هاندلير` | `RangeHTTPServer.RangeRequestHandler` | دالة |
| `مدى_HTTP_سيرفير_مدى_ريكويست_هاندلير_سيند_رأس` | `RangeHTTPServer.RangeRequestHandler.send_head` | دالة |
| `مدى_HTTP_سيرفير_مدى_ريكويست_هاندلير_كوبيفيل` | `RangeHTTPServer.RangeRequestHandler.copyfile` | دالة |
| `مدى_HTTP_سيرفير_مدى_ريكويست_هاندلير_نهاية_هيديرس` | `RangeHTTPServer.RangeRequestHandler.end_headers` | دالة |
