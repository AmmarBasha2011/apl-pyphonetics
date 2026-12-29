Last updated: 2026-12-06

# مكتبة pyphonetics للغة APL

مكتبة pyphonetics للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyphonetics`.

## التثبيت

```
عمار مكتبة تحميل pyphonetics
```

أو من داخل مشروعك:

```apl
استورد pyphonetics
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyphonetics`، فلازم تكون متسطبة:

```
pip install pyphonetics
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 26، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيفونيتيكس_ديستانك_ميتريكس_ليفينشتين_ليفينشتين_ديستانك` | `pyphonetics.distance_metrics.levenshtein.levenshtein_distance` | دالة |
| `بيفونيتيكس_ديستانك_ميتريكس_هامينج_هامينج_ديستانك` | `pyphonetics.distance_metrics.hamming.hamming_distance` | دالة |
| `بيفونيتيكس_فونيتيكس_ريفينيد_ساونديكس_ريفينيد_ساونديكس` | `pyphonetics.phonetics.refined_soundex.RefinedSoundex` | دالة |
| `بيفونيتيكس_فونيتيكس_ريفينيد_ساونديكس_ريفينيد_ساونديكس_فونيتيكس` | `pyphonetics.phonetics.refined_soundex.RefinedSoundex.phonetics` | دالة |
| `بيفونيتيكس_فونيتيكس_ساونديكس_ساونديكس` | `pyphonetics.phonetics.soundex.Soundex` | دالة |
| `بيفونيتيكس_فونيتيكس_ساونديكس_ساونديكس_فونيتيكس` | `pyphonetics.phonetics.soundex.Soundex.phonetics` | دالة |
| `بيفونيتيكس_فونيتيكس_فوزي_ساونديكس_فوزي_ساونديكس` | `pyphonetics.phonetics.fuzzy_soundex.FuzzySoundex` | دالة |
| `بيفونيتيكس_فونيتيكس_فوزي_ساونديكس_فوزي_ساونديكس_فونيتيكس` | `pyphonetics.phonetics.fuzzy_soundex.FuzzySoundex.phonetics` | دالة |
| `بيفونيتيكس_فونيتيكس_فونيتيك_الجوريثم_فونيتيك_الجوريثم` | `pyphonetics.phonetics.phonetic_algorithm.PhoneticAlgorithm` | دالة |
| `بيفونيتيكس_فونيتيكس_فونيتيك_الجوريثم_فونيتيك_الجوريثم_ديستانك` | `pyphonetics.phonetics.phonetic_algorithm.PhoneticAlgorithm.distance` | دالة |
| `بيفونيتيكس_فونيتيكس_فونيتيك_الجوريثم_فونيتيك_الجوريثم_ساوندس_ليك` | `pyphonetics.phonetics.phonetic_algorithm.PhoneticAlgorithm.sounds_like` | دالة |
| `بيفونيتيكس_فونيتيكس_فونيتيك_الجوريثم_فونيتيك_الجوريثم_فونيتيكس` | `pyphonetics.phonetics.phonetic_algorithm.PhoneticAlgorithm.phonetics` | دالة |
| `بيفونيتيكس_فونيتيكس_لين_لين` | `pyphonetics.phonetics.lein.Lein` | دالة |
| `بيفونيتيكس_فونيتيكس_لين_لين_فونيتيكس` | `pyphonetics.phonetics.lein.Lein.phonetics` | دالة |
| `بيفونيتيكس_فونيتيكس_مرا_ماتشينج_راتينج_ابروتش` | `pyphonetics.phonetics.mra.MatchingRatingApproach` | دالة |
| `بيفونيتيكس_فونيتيكس_مرا_ماتشينج_راتينج_ابروتش_فونيتيكس` | `pyphonetics.phonetics.mra.MatchingRatingApproach.phonetics` | دالة |
| `بيفونيتيكس_فونيتيكس_ميتافون_ميتافون` | `pyphonetics.phonetics.metaphone.Metaphone` | دالة |
| `بيفونيتيكس_فونيتيكس_ميتافون_ميتافون_فونيتيكس` | `pyphonetics.phonetics.metaphone.Metaphone.phonetics` | دالة |
| `بيفونيتيكس_وتيلس_ترجمة` | `pyphonetics.utils.translation` | دالة |
| `بيفونيتيكس_وتيلس_تشيك_نص` | `pyphonetics.utils.check_str` | دالة |
| `بيفونيتيكس_وتيلس_تشيك_يمبتي` | `pyphonetics.utils.check_empty` | دالة |
| `بيفونيتيكس_وتيلس_سكويز` | `pyphonetics.utils.squeeze` | دالة |
| `بيفونيتيكس_يكسيبتيونس_ديستانك_متري_خطأ` | `pyphonetics.exceptions.DistanceMetricError` | دالة |
| `بيفونيتيكس_يكسيبتيونس_ورونج_طول_استثناء` | `pyphonetics.exceptions.WrongLengthException` | دالة |
| `بيفونيتيكس_يكسيبتيونس_ونيكود_استثناء` | `pyphonetics.exceptions.UnicodeException` | دالة |
| `بيفونيتيكس_يكسيبتيونس_يمبتي_نص_خطأ` | `pyphonetics.exceptions.EmptyStringError` | دالة |
