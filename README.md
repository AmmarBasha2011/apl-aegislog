# مكتبة aegislog للغة APL

مكتبة aegislog للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aegislog`.

## التثبيت

```
عمار مكتبة تحميل aegislog
```

أو من داخل مشروعك:

```apl
استورد aegislog
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aegislog`، فلازم تكون متسطبة:

```
pip install aegislog
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 37، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ايجيسلوج_اوتو_لوجير_اسينك_لوجير` | `aegislog.auto_logger.AsyncLogger` | دالة |
| `ايجيسلوج_اوتو_لوجير_اسينك_لوجير_سجل` | `aegislog.auto_logger.AsyncLogger.log` | دالة |
| `ايجيسلوج_اوتو_لوجير_اسينك_لوجير_سجل_تزامن` | `aegislog.auto_logger.AsyncLogger.log_sync` | دالة |
| `ايجيسلوج_اوتو_لوجير_اسينك_لوجير_شوتدون` | `aegislog.auto_logger.AsyncLogger.shutdown` | دالة |
| `ايجيسلوج_اوتو_لوجير_اوتو_سجل` | `aegislog.auto_logger.auto_log` | دالة |
| `ايجيسلوج_اوتو_لوجير_ايجيس_سجل_إعداد` | `aegislog.auto_logger.AegisLogConfig` | دالة |
| `ايجيسلوج_اوتو_لوجير_تسجيل_كونتيكست` | `aegislog.auto_logger.LoggingContext` | دالة |
| `ايجيسلوج_اوتو_لوجير_وراب_انثروبيك` | `aegislog.auto_logger.wrap_anthropic` | دالة |
| `ايجيسلوج_اوتو_لوجير_وراب_وبيني` | `aegislog.auto_logger.wrap_openai` | دالة |
| `ايجيسلوج_كلينت_ايجيس_سجل` | `aegislog.client.AegisLog` | دالة |
| `ايجيسلوج_كلينت_ايجيس_سجل_أغلق` | `aegislog.client.AegisLog.close` | دالة |
| `ايجيسلوج_كلينت_ايجيس_سجل_اسينك` | `aegislog.client.AegisLogAsync` | دالة |
| `ايجيسلوج_كلينت_ايجيس_سجل_اسينك_ريكورد` | `aegislog.client.AegisLogAsync.record` | دالة |
| `ايجيسلوج_كلينت_ايجيس_سجل_اسينك_فيريفي` | `aegislog.client.AegisLogAsync.verify` | دالة |
| `ايجيسلوج_كلينت_ايجيس_سجل_ريكورد` | `aegislog.client.AegisLog.record` | دالة |
| `ايجيسلوج_كلينت_ايجيس_سجل_ريكورد_تزامن` | `aegislog.client.AegisLog.record_sync` | دالة |
| `ايجيسلوج_كلينت_ايجيس_سجل_فلوش` | `aegislog.client.AegisLog.flush` | دالة |
| `ايجيسلوج_كلينت_ايجيس_سجل_فيريفي` | `aegislog.client.AegisLog.verify` | دالة |
| `ايجيسلوج_كلينت_بوليسي_كونتيكست` | `aegislog.client.PolicyContext` | دالة |
| `ايجيسلوج_كلينت_بوليسي_كونتيكست_إلى_قاموس` | `aegislog.client.PolicyContext.to_dict` | دالة |
| `ايجيسلوج_كلينت_بيانات_بروفينانك` | `aegislog.client.DataProvenance` | دالة |
| `ايجيسلوج_كلينت_بيانات_بروفينانك_إلى_قاموس` | `aegislog.client.DataProvenance.to_dict` | دالة |
| `ايجيسلوج_كلينت_بيرفورمانك_ميتريكس` | `aegislog.client.PerformanceMetrics` | دالة |
| `ايجيسلوج_كلينت_بيرفورمانك_ميتريكس_إلى_قاموس` | `aegislog.client.PerformanceMetrics.to_dict` | دالة |
| `ايجيسلوج_كلينت_ريسيبت` | `aegislog.client.Receipt` | دالة |
| `ايجيسلوج_كلينت_ريسيبت_فروم_ريسبونس` | `aegislog.client.Receipt.from_response` | دالة |
| `ايجيسلوج_كلينت_سيسيون_كونتيكست` | `aegislog.client.SessionContext` | دالة |
| `ايجيسلوج_كلينت_سيسيون_كونتيكست_إلى_قاموس` | `aegislog.client.SessionContext.to_dict` | دالة |
| `ايجيسلوج_كلينت_فيريفيكاتيون_نتيجة` | `aegislog.client.VerificationResult` | دالة |
| `ايجيسلوج_كلينت_فيريفيكاتيون_نتيجة_فروم_ريسبونس` | `aegislog.client.VerificationResult.from_response` | دالة |
| `ايجيسلوج_كلينت_موديل_كونتيكست` | `aegislog.client.ModelContext` | دالة |
| `ايجيسلوج_كلينت_موديل_كونتيكست_إلى_قاموس` | `aegislog.client.ModelContext.to_dict` | دالة |
| `ايجيسلوج_كلينت_هومان_ينتيرفينتيون` | `aegislog.client.HumanIntervention` | دالة |
| `ايجيسلوج_كلينت_هومان_ينتيرفينتيون_إلى_قاموس` | `aegislog.client.HumanIntervention.to_dict` | دالة |
| `ايجيسلوج_يكسيبتيونس_ايجيس_سجل_API_خطأ` | `aegislog.exceptions.AegisLogAPIError` | دالة |
| `ايجيسلوج_يكسيبتيونس_ايجيس_سجل_خطأ` | `aegislog.exceptions.AegisLogError` | دالة |
| `ايجيسلوج_يكسيبتيونس_ايجيس_سجل_فاليداتيون_خطأ` | `aegislog.exceptions.AegisLogValidationError` | دالة |
