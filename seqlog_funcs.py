"""مولّد تلقائياً — مكتبة seqlog لـ APL.

مكتبة seqlog للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية seqlog، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEQLOG_FUNCS = {
    "سيقلوج_امسح_جلوبال_سجل_بروبيرتيس": "seqlog.clear_global_log_properties",
    "سيقلوج_جلب_جلوبال_سجل_بروبيرتيس": "seqlog.get_global_log_properties",
    "سيقلوج_ريسيت_جلوبال_سجل_بروبيرتيس": "seqlog.reset_global_log_properties",
    "سيقلوج_ستروكتوريد_تسجيل_امسح_جلوبال_سجل_بروبيرتيس": "seqlog.structured_logging.clear_global_log_properties",
    "سيقلوج_ستروكتوريد_تسجيل_بيست_يفورت_جسون_ينكود": "seqlog.structured_logging.best_effort_json_encode",
    "سيقلوج_ستروكتوريد_تسجيل_تسلسل_سجل_هاندلير": "seqlog.structured_logging.SeqLogHandler",
    "سيقلوج_ستروكتوريد_تسجيل_تسلسل_سجل_هاندلير_أغلق": "seqlog.structured_logging.SeqLogHandler.close",
    "سيقلوج_ستروكتوريد_تسجيل_تسلسل_سجل_هاندلير_بوبليش_سجل_باتش": "seqlog.structured_logging.SeqLogHandler.publish_log_batch",
    "سيقلوج_ستروكتوريد_تسجيل_تسلسل_سجل_هاندلير_فلوش": "seqlog.structured_logging.SeqLogHandler.flush",
    "سيقلوج_ستروكتوريد_تسجيل_تسلسل_سجل_هاندلير_هاندل_خطأ": "seqlog.structured_logging.SeqLogHandler.handleError",
    "سيقلوج_ستروكتوريد_تسجيل_تسلسل_سجل_هاندلير_يميت": "seqlog.structured_logging.SeqLogHandler.emit",
    "سيقلوج_ستروكتوريد_تسجيل_جلب_جلوبال_سجل_بروبيرتيس": "seqlog.structured_logging.get_global_log_properties",
    "سيقلوج_ستروكتوريد_تسجيل_ريسيت_جلوبال_سجل_بروبيرتيس": "seqlog.structured_logging.reset_global_log_properties",
    "سيقلوج_ستروكتوريد_تسجيل_ستروكتوريد_روت_لوجير": "seqlog.structured_logging.StructuredRootLogger",
    "سيقلوج_ستروكتوريد_تسجيل_ستروكتوريد_روت_لوجير_ماك_ريكورد": "seqlog.structured_logging.StructuredRootLogger.makeRecord",
    "سيقلوج_ستروكتوريد_تسجيل_ستروكتوريد_سجل_ريكورد": "seqlog.structured_logging.StructuredLogRecord",
    "سيقلوج_ستروكتوريد_تسجيل_ستروكتوريد_سجل_ريكورد_جلب_ميساج": "seqlog.structured_logging.StructuredLogRecord.getMessage",
    "سيقلوج_ستروكتوريد_تسجيل_ستروكتوريد_سجل_ريكورد_جلب_ميساج_تيمبلات": "seqlog.structured_logging.StructuredLogRecord.getMessageTemplate",
    "سيقلوج_ستروكتوريد_تسجيل_ستروكتوريد_لوجير": "seqlog.structured_logging.StructuredLogger",
    "سيقلوج_ستروكتوريد_تسجيل_ستروكتوريد_لوجير_ماك_ريكورد": "seqlog.structured_logging.StructuredLogger.makeRecord",
    "سيقلوج_ستروكتوريد_تسجيل_ضبط_جلوبال_سجل_بروبيرتيس": "seqlog.structured_logging.set_global_log_properties",
    "سيقلوج_ستروكتوريد_تسجيل_ضبط_رد_نداء_عند_فيلور": "seqlog.structured_logging.set_callback_on_failure",
    "سيقلوج_ستروكتوريد_تسجيل_كونسول_ستروكتوريد_سجل_هاندلير": "seqlog.structured_logging.ConsoleStructuredLogHandler",
    "سيقلوج_ستروكتوريد_تسجيل_كونسول_ستروكتوريد_سجل_هاندلير_يميت": "seqlog.structured_logging.ConsoleStructuredLogHandler.emit",
    "سيقلوج_سجل_إلى_تسلسل": "seqlog.log_to_seq",
    "سيقلوج_سجل_إلى_كونسول": "seqlog.log_to_console",
    "سيقلوج_ضبط_جلوبال_سجل_بروبيرتيس": "seqlog.set_global_log_properties",
    "سيقلوج_ضبط_رد_نداء_عند_فيلور": "seqlog.set_callback_on_failure",
    "سيقلوج_فيتور_أعلام_ديسابل_فيتور": "seqlog.feature_flags.disable_feature",
    "سيقلوج_فيتور_أعلام_فيتور_علم": "seqlog.feature_flags.FeatureFlag",
    "سيقلوج_فيتور_أعلام_كونفيجور_فيتور": "seqlog.feature_flags.configure_feature",
    "سيقلوج_فيتور_أعلام_هل_فيتور_ينابليد": "seqlog.feature_flags.is_feature_enabled",
    "سيقلوج_فيتور_أعلام_ينابل_فيتور": "seqlog.feature_flags.enable_feature",
    "سيقلوج_كونسومير_كويوي_كونسومير": "seqlog.consumer.QueueConsumer",
    "سيقلوج_كونسومير_كويوي_كونسومير_إيقاف": "seqlog.consumer.QueueConsumer.stop",
    "سيقلوج_كونسومير_كويوي_كونسومير_بدء": "seqlog.consumer.QueueConsumer.start",
    "سيقلوج_كونسومير_كويوي_كونسومير_فلوش": "seqlog.consumer.QueueConsumer.flush",
    "سيقلوج_كونفيجور_فروم_قاموس": "seqlog.configure_from_dict",
    "سيقلوج_كونفيجور_فروم_ملف": "seqlog.configure_from_file",
}

SEQLOG_CONSTS = {
}

IMPORT_MODULES = ['seqlog', 'seqlog.consumer', 'seqlog.feature_flags', 'seqlog.structured_logging']
IMPORT_CHECK = r"(?<![\w.])(?:seqlog)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEQLOG_HELP = [
    "# seqlog - مكتبة seqlog للغة APL",
]

_SEQLOG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _seqlog_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEQLOG_CONSTS:
        return SEQLOG_CONSTS[word]
    if word in SEQLOG_FUNCS:
        return SEQLOG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEQLOG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEQLOG_TOKEN.sub(_seqlog_replace, text)
