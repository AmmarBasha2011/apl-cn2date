Last updated: 2026-12-08

# مكتبة cn2date للغة APL

مكتبة cn2date للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cn2date`.

## التثبيت

```
عمار مكتبة تحميل cn2date
```

أو من داخل مشروعك:

```apl
استورد cn2date
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cn2date`، فلازم تكون متسطبة:

```
pip install cn2date
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 46، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_بيتوين` | `cn2date.datetime.DateBetween` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت` | `cn2date.datetime.DateTime` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_آخر_أسبوع` | `cn2date.datetime.DateTime.last_week` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_آخر_سنة` | `cn2date.datetime.DateTime.last_year` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_آخر_شهر` | `cn2date.datetime.DateTime.last_month` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_آخر_كوارتير` | `cn2date.datetime.DateTime.last_quarter` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_التالي_أسبوع` | `cn2date.datetime.DateTime.next_week` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_التالي_سنة` | `cn2date.datetime.DateTime.next_year` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_التالي_شهر` | `cn2date.datetime.DateTime.next_month` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_التالي_كوارتير` | `cn2date.datetime.DateTime.next_quarter` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_بداية_من_أسبوع` | `cn2date.datetime.DateTime.begin_of_week` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_بداية_من_سنة` | `cn2date.datetime.DateTime.begin_of_year` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_بداية_من_شهر` | `cn2date.datetime.DateTime.begin_of_month` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_بداية_من_كوارتير` | `cn2date.datetime.DateTime.begin_of_quarter` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_بداية_من_يوم` | `cn2date.datetime.DateTime.begin_of_day` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_تاريخ_ووقت` | `cn2date.datetime.DateTime.datetime` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_تومورو` | `cn2date.datetime.DateTime.tomorrow` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_من` | `cn2date.datetime.DateTime.of` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_نهاية_من_أسبوع` | `cn2date.datetime.DateTime.end_of_week` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_نهاية_من_سنة` | `cn2date.datetime.DateTime.end_of_year` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_نهاية_من_شهر` | `cn2date.datetime.DateTime.end_of_month` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_نهاية_من_كوارتير` | `cn2date.datetime.DateTime.end_of_quarter` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_نهاية_من_يوم` | `cn2date.datetime.DateTime.end_of_day` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_نو` | `cn2date.datetime.DateTime.now` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_وفسيت_أسبوع` | `cn2date.datetime.DateTime.offset_week` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_وفسيت_سنة` | `cn2date.datetime.DateTime.offset_year` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_وفسيت_شهر` | `cn2date.datetime.DateTime.offset_month` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_وفسيت_كوارتير` | `cn2date.datetime.DateTime.offset_quarter` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_وفسيت_يوم` | `cn2date.datetime.DateTime.offset_day` | دالة |
| `كن_2_تاريخ_تاريخ_ووقت_تاريخ_ووقت_يستيردي` | `cn2date.datetime.DateTime.yesterday` | دالة |
| `كن_2_تاريخ_ترانسفورم_ترانسفورم` | `cn2date.transform.transform` | دالة |
| `كن_2_تاريخ_ترانسفورم_ترانسفورم_خيارات` | `cn2date.transform.TransformOptions` | دالة |
| `كن_2_تاريخ_ترانسفورم_تشين_تاريخ_ترانسفورمير` | `cn2date.transform.ChineDateTransformer` | دالة |
| `كن_2_تاريخ_ترانسفورم_تشين_تاريخ_ترانسفورمير_أيام` | `cn2date.transform.ChineDateTransformer.days` | دالة |
| `كن_2_تاريخ_ترانسفورم_تشين_تاريخ_ترانسفورمير_ترانسفورم` | `cn2date.transform.ChineDateTransformer.transform` | دالة |
| `كن_2_تاريخ_ترانسفورم_تشين_تاريخ_ترانسفورمير_كوارتيرس` | `cn2date.transform.ChineDateTransformer.quarters` | دالة |
| `كن_2_تاريخ_ترانسفورم_تشين_تاريخ_ترانسفورمير_لونج_وقت` | `cn2date.transform.ChineDateTransformer.long_time` | دالة |
| `كن_2_تاريخ_ترانسفورم_تشين_تاريخ_ترانسفورمير_مونثس` | `cn2date.transform.ChineDateTransformer.months` | دالة |
| `كن_2_تاريخ_ترانسفورم_تشين_تاريخ_ترانسفورمير_ويكس` | `cn2date.transform.ChineDateTransformer.weeks` | دالة |
| `كن_2_تاريخ_ترانسفورم_تشين_تاريخ_ترانسفورمير_يرس` | `cn2date.transform.ChineDateTransformer.years` | دالة |
| `كن_2_تاريخ_ترانسفورم_نورم_تاريخ_ترانسفورمير` | `cn2date.transform.NormDateTransformer` | دالة |
| `كن_2_تاريخ_ترانسفورم_نورم_تاريخ_ترانسفورمير_أيام` | `cn2date.transform.NormDateTransformer.days` | دالة |
| `كن_2_تاريخ_ترانسفورم_نورم_تاريخ_ترانسفورمير_ترانسفورم` | `cn2date.transform.NormDateTransformer.transform` | دالة |
| `كن_2_تاريخ_ترانسفورم_نورم_تاريخ_ترانسفورمير_مونثس` | `cn2date.transform.NormDateTransformer.months` | دالة |
| `كن_2_تاريخ_ترانسفورم_نورم_تاريخ_ترانسفورمير_يرس` | `cn2date.transform.NormDateTransformer.years` | دالة |
| `كن_2_تاريخ_كن_2_تاريخ_بارس` | `cn2date.cn2date.parse` | دالة |
| `كن_2_تاريخ_كن_2_تاريخ_CHINE_DATE_جرامار_FILE` | `cn2date.cn2date.CHINE_DATE_GRAMMAR_FILE` | ثابت |
| `كن_2_تاريخ_كن_2_تاريخ_NORM_DATE_جرامار_FILE` | `cn2date.cn2date.NORM_DATE_GRAMMAR_FILE` | ثابت |
