"""مولّد تلقائياً — مكتبة diffcp لـ APL.

مكتبة diffcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية diffcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DIFFCP_FUNCS = {
    "ديف_سي_بي_كون_بروجرام_بي": "diffcp.cone_program.pi",
    "ديف_سي_بي_كون_بروجرام_بيرموت_بسد_روس": "diffcp.cone_program.permute_psd_rows",
    "ديف_سي_بي_كون_بروجرام_سولف_اند_ديريفاتيف": "diffcp.cone_program.solve_and_derivative",
    "ديف_سي_بي_كون_بروجرام_سولف_اند_ديريفاتيف_باتش": "diffcp.cone_program.solve_and_derivative_batch",
    "ديف_سي_بي_كون_بروجرام_سولف_اند_ديريفاتيف_غلاف": "diffcp.cone_program.solve_and_derivative_wrapper",
    "ديف_سي_بي_كون_بروجرام_سولف_اند_ديريفاتيف_ينتيرنال": "diffcp.cone_program.solve_and_derivative_internal",
    "ديف_سي_بي_كون_بروجرام_سولف_فقط": "diffcp.cone_program.solve_only",
    "ديف_سي_بي_كون_بروجرام_سولف_فقط_باتش": "diffcp.cone_program.solve_only_batch",
    "ديف_سي_بي_كون_بروجرام_سولف_فقط_غلاف": "diffcp.cone_program.solve_only_wrapper",
    "ديف_سي_بي_كون_بروجرام_سولف_ينتيرنال": "diffcp.cone_program.solve_internal",
    "ديف_سي_بي_كون_بروجرام_سولفير_خطأ": "diffcp.cone_program.SolverError",
    "ديف_سي_بي_كون_بروجرام_ينفيرس_بيرموت_بسد_سولوتيون": "diffcp.cone_program.inverse_permute_psd_solution",
    "ديف_سي_بي_كونيس_بارس_كون_قاموس": "diffcp.cones.parse_cone_dict",
    "ديف_سي_بي_كونيس_بارس_كون_قاموس_كب": "diffcp.cones.parse_cone_dict_cpp",
    "ديف_سي_بي_كونيس_بسد_ديم": "diffcp.cones.psd_dim",
    "ديف_سي_بي_كونيس_بي": "diffcp.cones.pi",
    "ديف_سي_بي_كونيس_فيك_بسد_ديم": "diffcp.cones.vec_psd_dim",
    "ديف_سي_بي_كونيس_فيك_سيم": "diffcp.cones.vec_symm",
    "ديف_سي_بي_كونيس_ونفيك_سيم": "diffcp.cones.unvec_symm",
    "ديف_سي_بي_وتيلس_جلب_عشوائي_ليك": "diffcp.utils.get_random_like",
    "ديف_سي_بي_وتيلس_ريجولاريز_P": "diffcp.utils.regularize_P",
    "ديف_سي_بي_وتيلس_سكس_بيانات_فروم_كفكسبي_بروبليم": "diffcp.utils.scs_data_from_cvxpy_problem",
    "ديف_سي_بي_وتيلس_كومبوت_ادجوينت_بيرتوربيد_سولوتيون": "diffcp.utils.compute_adjoint_perturbed_solution",
    "ديف_سي_بي_وتيلس_كومبوت_بيرتوربيد_سولوتيون": "diffcp.utils.compute_perturbed_solution",
    "ديف_سي_بي_وتيلس_ليست_سكواريس_يق_سكس_بيانات": "diffcp.utils.least_squares_eq_scs_data",
    "ديف_سي_بي_وتيلس_يمبيد_بروبليم": "diffcp.utils.embed_problem",
}

DIFFCP_CONSTS = {
    "ديف_سي_بي_EXP": "diffcp.EXP",
    "ديف_سي_بي_POS": "diffcp.POS",
    "ديف_سي_بي_PSD": "diffcp.PSD",
    "ديف_سي_بي_SOC": "diffcp.SOC",
    "ديف_سي_بي_ZERO": "diffcp.ZERO",
    "ديف_سي_بي_كونيس_EQ_DIM": "diffcp.cones.EQ_DIM",
    "ديف_سي_بي_كونيس_EXP": "diffcp.cones.EXP",
    "ديف_سي_بي_كونيس_EXP_DUAL": "diffcp.cones.EXP_DUAL",
    "ديف_سي_بي_كونيس_POS": "diffcp.cones.POS",
    "ديف_سي_بي_كونيس_PSD": "diffcp.cones.PSD",
    "ديف_سي_بي_كونيس_SOC": "diffcp.cones.SOC",
    "ديف_سي_بي_كونيس_ZERO": "diffcp.cones.ZERO",
}

IMPORT_MODULES = ['diffcp', 'diffcp.cone_program', 'diffcp.cones', 'diffcp.utils']
IMPORT_CHECK = r"(?<![\w.])(?:diffcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DIFFCP_HELP = [
    "# diffcp - مكتبة diffcp للغة APL",
]

_DIFFCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _diffcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DIFFCP_CONSTS:
        return DIFFCP_CONSTS[word]
    if word in DIFFCP_FUNCS:
        return DIFFCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DIFFCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DIFFCP_TOKEN.sub(_diffcp_replace, text)
