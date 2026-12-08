"""مولّد تلقائياً — مكتبة aegislog لـ APL.

مكتبة aegislog للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aegislog، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AEGISLOG_FUNCS = {
    "ايجيسلوج_اوتو_لوجير_اسينك_لوجير": "aegislog.auto_logger.AsyncLogger",
    "ايجيسلوج_اوتو_لوجير_اسينك_لوجير_سجل": "aegislog.auto_logger.AsyncLogger.log",
    "ايجيسلوج_اوتو_لوجير_اسينك_لوجير_سجل_تزامن": "aegislog.auto_logger.AsyncLogger.log_sync",
    "ايجيسلوج_اوتو_لوجير_اسينك_لوجير_شوتدون": "aegislog.auto_logger.AsyncLogger.shutdown",
    "ايجيسلوج_اوتو_لوجير_اوتو_سجل": "aegislog.auto_logger.auto_log",
    "ايجيسلوج_اوتو_لوجير_ايجيس_سجل_إعداد": "aegislog.auto_logger.AegisLogConfig",
    "ايجيسلوج_اوتو_لوجير_تسجيل_كونتيكست": "aegislog.auto_logger.LoggingContext",
    "ايجيسلوج_اوتو_لوجير_وراب_انثروبيك": "aegislog.auto_logger.wrap_anthropic",
    "ايجيسلوج_اوتو_لوجير_وراب_وبيني": "aegislog.auto_logger.wrap_openai",
    "ايجيسلوج_كلينت_ايجيس_سجل": "aegislog.client.AegisLog",
    "ايجيسلوج_كلينت_ايجيس_سجل_أغلق": "aegislog.client.AegisLog.close",
    "ايجيسلوج_كلينت_ايجيس_سجل_اسينك": "aegislog.client.AegisLogAsync",
    "ايجيسلوج_كلينت_ايجيس_سجل_اسينك_ريكورد": "aegislog.client.AegisLogAsync.record",
    "ايجيسلوج_كلينت_ايجيس_سجل_اسينك_فيريفي": "aegislog.client.AegisLogAsync.verify",
    "ايجيسلوج_كلينت_ايجيس_سجل_ريكورد": "aegislog.client.AegisLog.record",
    "ايجيسلوج_كلينت_ايجيس_سجل_ريكورد_تزامن": "aegislog.client.AegisLog.record_sync",
    "ايجيسلوج_كلينت_ايجيس_سجل_فلوش": "aegislog.client.AegisLog.flush",
    "ايجيسلوج_كلينت_ايجيس_سجل_فيريفي": "aegislog.client.AegisLog.verify",
    "ايجيسلوج_كلينت_بوليسي_كونتيكست": "aegislog.client.PolicyContext",
    "ايجيسلوج_كلينت_بوليسي_كونتيكست_إلى_قاموس": "aegislog.client.PolicyContext.to_dict",
    "ايجيسلوج_كلينت_بيانات_بروفينانك": "aegislog.client.DataProvenance",
    "ايجيسلوج_كلينت_بيانات_بروفينانك_إلى_قاموس": "aegislog.client.DataProvenance.to_dict",
    "ايجيسلوج_كلينت_بيرفورمانك_ميتريكس": "aegislog.client.PerformanceMetrics",
    "ايجيسلوج_كلينت_بيرفورمانك_ميتريكس_إلى_قاموس": "aegislog.client.PerformanceMetrics.to_dict",
    "ايجيسلوج_كلينت_ريسيبت": "aegislog.client.Receipt",
    "ايجيسلوج_كلينت_ريسيبت_فروم_ريسبونس": "aegislog.client.Receipt.from_response",
    "ايجيسلوج_كلينت_سيسيون_كونتيكست": "aegislog.client.SessionContext",
    "ايجيسلوج_كلينت_سيسيون_كونتيكست_إلى_قاموس": "aegislog.client.SessionContext.to_dict",
    "ايجيسلوج_كلينت_فيريفيكاتيون_نتيجة": "aegislog.client.VerificationResult",
    "ايجيسلوج_كلينت_فيريفيكاتيون_نتيجة_فروم_ريسبونس": "aegislog.client.VerificationResult.from_response",
    "ايجيسلوج_كلينت_موديل_كونتيكست": "aegislog.client.ModelContext",
    "ايجيسلوج_كلينت_موديل_كونتيكست_إلى_قاموس": "aegislog.client.ModelContext.to_dict",
    "ايجيسلوج_كلينت_هومان_ينتيرفينتيون": "aegislog.client.HumanIntervention",
    "ايجيسلوج_كلينت_هومان_ينتيرفينتيون_إلى_قاموس": "aegislog.client.HumanIntervention.to_dict",
    "ايجيسلوج_يكسيبتيونس_ايجيس_سجل_API_خطأ": "aegislog.exceptions.AegisLogAPIError",
    "ايجيسلوج_يكسيبتيونس_ايجيس_سجل_خطأ": "aegislog.exceptions.AegisLogError",
    "ايجيسلوج_يكسيبتيونس_ايجيس_سجل_فاليداتيون_خطأ": "aegislog.exceptions.AegisLogValidationError",
}

AEGISLOG_CONSTS = {
}

IMPORT_MODULES = ['aegislog', 'aegislog.auto_logger', 'aegislog.client', 'aegislog.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:aegislog)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AEGISLOG_HELP = [
    "# aegislog - مكتبة aegislog للغة APL",
]

_AEGISLOG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aegislog_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AEGISLOG_CONSTS:
        return AEGISLOG_CONSTS[word]
    if word in AEGISLOG_FUNCS:
        return AEGISLOG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AEGISLOG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AEGISLOG_TOKEN.sub(_aegislog_replace, text)
