# مكتبة valgebra للغة APL

مكتبة valgebra للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `valgebra`.

## التثبيت

```
عمار مكتبة تحميل valgebra
```

أو من داخل مشروعك:

```apl
استورد valgebra
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `valgebra`، فلازم تكون متسطبة:

```
pip install valgebra
```

## الكلمات اللي بتضيفها

**17 عنصراً عربياً** (الدوال: 14، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فالجيبرا_فاليداتور` | `valgebra.Validator` | دالة |
| `فالجيبرا_فاليداتور_أغلق` | `valgebra.Validator.close` | دالة |
| `فالجيبرا_فاليداتور_افتح` | `valgebra.Validator.open` | دالة |
| `فالجيبرا_فاليداتور_حمّل` | `valgebra.Validator.load` | دالة |
| `فالجيبرا_فاليداتور_ريلاتيون_إلى` | `valgebra.Validator.relation_to` | دالة |
| `فالجيبرا_فاليداتور_فاليدات` | `valgebra.Validator.validate` | دالة |
| `فالجيبرا_فاليداتور_فاليدات_جسون` | `valgebra.Validator.validate_json` | دالة |
| `فالجيبرا_فاليداتور_هل_سوبتيب_من` | `valgebra.Validator.is_subtype_of` | دالة |
| `فالجيبرا_فاليداتور_هل_فاليد` | `valgebra.Validator.is_valid` | دالة |
| `فالجيبرا_فاليداتور_هل_فاليد_جسون` | `valgebra.Validator.is_valid_json` | دالة |
| `فالجيبرا_فاليداتور_هل_يكويفالينت` | `valgebra.Validator.is_equivalent` | دالة |
| `فالجيبرا_فاليداتور_هل_يمبتي` | `valgebra.Validator.is_empty` | دالة |
| `فالجيبرا_فاليداتور_ينسور` | `valgebra.Validator.ensure` | دالة |
| `فالجيبرا_فاليداتيون_خطأ` | `valgebra.ValidationError` | دالة |
| `فالجيبرا_MAX_ديفينيتيونس` | `valgebra.MAX_DEFINITIONS` | ثابت |
| `فالجيبرا_MAX_ستشيما_DEPTH` | `valgebra.MAX_SCHEMA_DEPTH` | ثابت |
| `فالجيبرا_MAX_ستشيما_NODES` | `valgebra.MAX_SCHEMA_NODES` | ثابت |
