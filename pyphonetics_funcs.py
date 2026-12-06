"""مولّد تلقائياً — مكتبة pyphonetics لـ APL.

مكتبة pyphonetics للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyphonetics، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYPHONETICS_FUNCS = {
    "بيفونيتيكس_ديستانك_ميتريكس_ليفينشتين_ليفينشتين_ديستانك": "pyphonetics.distance_metrics.levenshtein.levenshtein_distance",
    "بيفونيتيكس_ديستانك_ميتريكس_هامينج_هامينج_ديستانك": "pyphonetics.distance_metrics.hamming.hamming_distance",
    "بيفونيتيكس_فونيتيكس_ريفينيد_ساونديكس_ريفينيد_ساونديكس": "pyphonetics.phonetics.refined_soundex.RefinedSoundex",
    "بيفونيتيكس_فونيتيكس_ريفينيد_ساونديكس_ريفينيد_ساونديكس_فونيتيكس": "pyphonetics.phonetics.refined_soundex.RefinedSoundex.phonetics",
    "بيفونيتيكس_فونيتيكس_ساونديكس_ساونديكس": "pyphonetics.phonetics.soundex.Soundex",
    "بيفونيتيكس_فونيتيكس_ساونديكس_ساونديكس_فونيتيكس": "pyphonetics.phonetics.soundex.Soundex.phonetics",
    "بيفونيتيكس_فونيتيكس_فوزي_ساونديكس_فوزي_ساونديكس": "pyphonetics.phonetics.fuzzy_soundex.FuzzySoundex",
    "بيفونيتيكس_فونيتيكس_فوزي_ساونديكس_فوزي_ساونديكس_فونيتيكس": "pyphonetics.phonetics.fuzzy_soundex.FuzzySoundex.phonetics",
    "بيفونيتيكس_فونيتيكس_فونيتيك_الجوريثم_فونيتيك_الجوريثم": "pyphonetics.phonetics.phonetic_algorithm.PhoneticAlgorithm",
    "بيفونيتيكس_فونيتيكس_فونيتيك_الجوريثم_فونيتيك_الجوريثم_ديستانك": "pyphonetics.phonetics.phonetic_algorithm.PhoneticAlgorithm.distance",
    "بيفونيتيكس_فونيتيكس_فونيتيك_الجوريثم_فونيتيك_الجوريثم_ساوندس_ليك": "pyphonetics.phonetics.phonetic_algorithm.PhoneticAlgorithm.sounds_like",
    "بيفونيتيكس_فونيتيكس_فونيتيك_الجوريثم_فونيتيك_الجوريثم_فونيتيكس": "pyphonetics.phonetics.phonetic_algorithm.PhoneticAlgorithm.phonetics",
    "بيفونيتيكس_فونيتيكس_لين_لين": "pyphonetics.phonetics.lein.Lein",
    "بيفونيتيكس_فونيتيكس_لين_لين_فونيتيكس": "pyphonetics.phonetics.lein.Lein.phonetics",
    "بيفونيتيكس_فونيتيكس_مرا_ماتشينج_راتينج_ابروتش": "pyphonetics.phonetics.mra.MatchingRatingApproach",
    "بيفونيتيكس_فونيتيكس_مرا_ماتشينج_راتينج_ابروتش_فونيتيكس": "pyphonetics.phonetics.mra.MatchingRatingApproach.phonetics",
    "بيفونيتيكس_فونيتيكس_ميتافون_ميتافون": "pyphonetics.phonetics.metaphone.Metaphone",
    "بيفونيتيكس_فونيتيكس_ميتافون_ميتافون_فونيتيكس": "pyphonetics.phonetics.metaphone.Metaphone.phonetics",
    "بيفونيتيكس_وتيلس_ترجمة": "pyphonetics.utils.translation",
    "بيفونيتيكس_وتيلس_تشيك_نص": "pyphonetics.utils.check_str",
    "بيفونيتيكس_وتيلس_تشيك_يمبتي": "pyphonetics.utils.check_empty",
    "بيفونيتيكس_وتيلس_سكويز": "pyphonetics.utils.squeeze",
    "بيفونيتيكس_يكسيبتيونس_ديستانك_متري_خطأ": "pyphonetics.exceptions.DistanceMetricError",
    "بيفونيتيكس_يكسيبتيونس_ورونج_طول_استثناء": "pyphonetics.exceptions.WrongLengthException",
    "بيفونيتيكس_يكسيبتيونس_ونيكود_استثناء": "pyphonetics.exceptions.UnicodeException",
    "بيفونيتيكس_يكسيبتيونس_يمبتي_نص_خطأ": "pyphonetics.exceptions.EmptyStringError",
}

PYPHONETICS_CONSTS = {
}

IMPORT_MODULES = ['pyphonetics', 'pyphonetics.distance_metrics.hamming', 'pyphonetics.distance_metrics.levenshtein', 'pyphonetics.exceptions', 'pyphonetics.phonetics.fuzzy_soundex', 'pyphonetics.phonetics.lein', 'pyphonetics.phonetics.metaphone', 'pyphonetics.phonetics.mra', 'pyphonetics.phonetics.phonetic_algorithm', 'pyphonetics.phonetics.refined_soundex', 'pyphonetics.phonetics.soundex', 'pyphonetics.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyphonetics)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYPHONETICS_HELP = [
    "# pyphonetics - مكتبة pyphonetics للغة APL",
]

_PYPHONETICS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyphonetics_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYPHONETICS_CONSTS:
        return PYPHONETICS_CONSTS[word]
    if word in PYPHONETICS_FUNCS:
        return PYPHONETICS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYPHONETICS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYPHONETICS_TOKEN.sub(_pyphonetics_replace, text)
