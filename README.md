# مكتبة seqlog للغة APL

مكتبة seqlog للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `seqlog`.

## التثبيت

```
عمار مكتبة تحميل seqlog
```

أو من داخل مشروعك:

```apl
استورد seqlog
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `seqlog`، فلازم تكون متسطبة:

```
pip install seqlog
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 39، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيقلوج_امسح_جلوبال_سجل_بروبيرتيس` | `seqlog.clear_global_log_properties` | دالة |
| `سيقلوج_جلب_جلوبال_سجل_بروبيرتيس` | `seqlog.get_global_log_properties` | دالة |
| `سيقلوج_ريسيت_جلوبال_سجل_بروبيرتيس` | `seqlog.reset_global_log_properties` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_امسح_جلوبال_سجل_بروبيرتيس` | `seqlog.structured_logging.clear_global_log_properties` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_بيست_يفورت_جسون_ينكود` | `seqlog.structured_logging.best_effort_json_encode` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_تسلسل_سجل_هاندلير` | `seqlog.structured_logging.SeqLogHandler` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_تسلسل_سجل_هاندلير_أغلق` | `seqlog.structured_logging.SeqLogHandler.close` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_تسلسل_سجل_هاندلير_بوبليش_سجل_باتش` | `seqlog.structured_logging.SeqLogHandler.publish_log_batch` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_تسلسل_سجل_هاندلير_فلوش` | `seqlog.structured_logging.SeqLogHandler.flush` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_تسلسل_سجل_هاندلير_هاندل_خطأ` | `seqlog.structured_logging.SeqLogHandler.handleError` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_تسلسل_سجل_هاندلير_يميت` | `seqlog.structured_logging.SeqLogHandler.emit` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_جلب_جلوبال_سجل_بروبيرتيس` | `seqlog.structured_logging.get_global_log_properties` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_ريسيت_جلوبال_سجل_بروبيرتيس` | `seqlog.structured_logging.reset_global_log_properties` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_ستروكتوريد_روت_لوجير` | `seqlog.structured_logging.StructuredRootLogger` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_ستروكتوريد_روت_لوجير_ماك_ريكورد` | `seqlog.structured_logging.StructuredRootLogger.makeRecord` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_ستروكتوريد_سجل_ريكورد` | `seqlog.structured_logging.StructuredLogRecord` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_ستروكتوريد_سجل_ريكورد_جلب_ميساج` | `seqlog.structured_logging.StructuredLogRecord.getMessage` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_ستروكتوريد_سجل_ريكورد_جلب_ميساج_تيمبلات` | `seqlog.structured_logging.StructuredLogRecord.getMessageTemplate` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_ستروكتوريد_لوجير` | `seqlog.structured_logging.StructuredLogger` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_ستروكتوريد_لوجير_ماك_ريكورد` | `seqlog.structured_logging.StructuredLogger.makeRecord` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_ضبط_جلوبال_سجل_بروبيرتيس` | `seqlog.structured_logging.set_global_log_properties` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_ضبط_رد_نداء_عند_فيلور` | `seqlog.structured_logging.set_callback_on_failure` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_كونسول_ستروكتوريد_سجل_هاندلير` | `seqlog.structured_logging.ConsoleStructuredLogHandler` | دالة |
| `سيقلوج_ستروكتوريد_تسجيل_كونسول_ستروكتوريد_سجل_هاندلير_يميت` | `seqlog.structured_logging.ConsoleStructuredLogHandler.emit` | دالة |
| `سيقلوج_سجل_إلى_تسلسل` | `seqlog.log_to_seq` | دالة |
| `سيقلوج_سجل_إلى_كونسول` | `seqlog.log_to_console` | دالة |
| `سيقلوج_ضبط_جلوبال_سجل_بروبيرتيس` | `seqlog.set_global_log_properties` | دالة |
| `سيقلوج_ضبط_رد_نداء_عند_فيلور` | `seqlog.set_callback_on_failure` | دالة |
| `سيقلوج_فيتور_أعلام_ديسابل_فيتور` | `seqlog.feature_flags.disable_feature` | دالة |
| `سيقلوج_فيتور_أعلام_فيتور_علم` | `seqlog.feature_flags.FeatureFlag` | دالة |
| `سيقلوج_فيتور_أعلام_كونفيجور_فيتور` | `seqlog.feature_flags.configure_feature` | دالة |
| `سيقلوج_فيتور_أعلام_هل_فيتور_ينابليد` | `seqlog.feature_flags.is_feature_enabled` | دالة |
| `سيقلوج_فيتور_أعلام_ينابل_فيتور` | `seqlog.feature_flags.enable_feature` | دالة |
| `سيقلوج_كونسومير_كويوي_كونسومير` | `seqlog.consumer.QueueConsumer` | دالة |
| `سيقلوج_كونسومير_كويوي_كونسومير_إيقاف` | `seqlog.consumer.QueueConsumer.stop` | دالة |
| `سيقلوج_كونسومير_كويوي_كونسومير_بدء` | `seqlog.consumer.QueueConsumer.start` | دالة |
| `سيقلوج_كونسومير_كويوي_كونسومير_فلوش` | `seqlog.consumer.QueueConsumer.flush` | دالة |
| `سيقلوج_كونفيجور_فروم_قاموس` | `seqlog.configure_from_dict` | دالة |
| `سيقلوج_كونفيجور_فروم_ملف` | `seqlog.configure_from_file` | دالة |
