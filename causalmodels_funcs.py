"""مولّد تلقائياً — مكتبة causalmodels لـ APL.

مكتبة causalmodels للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية causalmodels، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CAUSALMODELS_FUNCS = {
    "كاوسالموديلس_استثناء_خطأ": "causalmodels.exception.Error",
    "كاوسالموديلس_استثناء_نوت_يت_فيت_خطأ": "causalmodels.exception.NotYetFitError",
    "كاوسالموديلس_لينجام_M_يكيرنيل": "causalmodels.lingam.MIkernel",
    "كاوسالموديلس_لينجام_SVAR_ديريكت_لي_NGAM": "causalmodels.lingam.SVARDirectLiNGAM",
    "كاوسالموديلس_لينجام_SVAR_ديريكت_لي_NGAM_سيليكت_وردير": "causalmodels.lingam.SVARDirectLiNGAM.select_order",
    "كاوسالموديلس_لينجام_SVAR_ديريكت_لي_NGAM_فيت": "causalmodels.lingam.SVARDirectLiNGAM.fit",
    "كاوسالموديلس_لينجام_SVAR_ديريكت_لي_NGAM_فيت_فار": "causalmodels.lingam.SVARDirectLiNGAM.fit_var",
    "كاوسالموديلس_لينجام_تكيرنيل": "causalmodels.lingam.Tkernel",
    "كاوسالموديلس_لينجام_جرام_ماتريكس": "causalmodels.lingam.gram_matrix",
    "كاوسالموديلس_لينجام_ديريكت_لي_NGAM": "causalmodels.lingam.DirectLiNGAM",
    "كاوسالموديلس_لينجام_ديريكت_لي_NGAM_فيت": "causalmodels.lingam.DirectLiNGAM.fit",
    "كاوسالموديلس_لينجام_ديريكت_لي_NGAM_يستيمات_كويفيسينت": "causalmodels.lingam.DirectLiNGAM.estimate_coefficient",
    "كاوسالموديلس_لينجام_ريسيدوال": "causalmodels.lingam.residual",
    "كاوسالموديلس_لينجام_سجل_ديتيرمينانت": "causalmodels.lingam.log_determinant",
    "كاوسالموديلس_لينجام_سينتيرينج_جرام_ماتريكس": "causalmodels.lingam.centering_gram_matrix",
    "كاوسالموديلس_نتيجة_كونفولوتيون_نتيجة": "causalmodels.result.ConvolutionResult",
    "كاوسالموديلس_نتيجة_كونفولوتيون_نتيجة_بلوت": "causalmodels.result.ConvolutionResult.plot",
    "كاوسالموديلس_نتيجة_نتيجة": "causalmodels.result.Result",
    "كاوسالموديلس_نتيجة_نتيجة_بلوت": "causalmodels.result.Result.plot",
    "كاوسالموديلس_ينتيرفاك_موديل_ينتيرفاك": "causalmodels.interface.ModelInterface",
    "كاوسالموديلس_ينتيرفاك_موديل_ينتيرفاك_فيت": "causalmodels.interface.ModelInterface.fit",
    "كاوسالموديلس_ينتيرفاك_نتيجة_ينتيرفاك": "causalmodels.interface.ResultInterface",
    "كاوسالموديلس_ينتيرفاك_نتيجة_ينتيرفاك_بلوت": "causalmodels.interface.ResultInterface.plot",
}

CAUSALMODELS_CONSTS = {
}

IMPORT_MODULES = ['causalmodels', 'causalmodels.exception', 'causalmodels.interface', 'causalmodels.lingam', 'causalmodels.result']
IMPORT_CHECK = r"(?<![\w.])(?:causalmodels)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CAUSALMODELS_HELP = [
    "# causalmodels - مكتبة causalmodels للغة APL",
]

_CAUSALMODELS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _causalmodels_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CAUSALMODELS_CONSTS:
        return CAUSALMODELS_CONSTS[word]
    if word in CAUSALMODELS_FUNCS:
        return CAUSALMODELS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CAUSALMODELS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CAUSALMODELS_TOKEN.sub(_causalmodels_replace, text)
