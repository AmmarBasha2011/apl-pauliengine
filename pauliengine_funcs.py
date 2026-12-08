"""مولّد تلقائياً — مكتبة pauliengine لـ APL.

مكتبة pauliengine للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pauliengine، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PAULIENGINE_FUNCS = {
    "باولينجين_باولي_دورة_باولي_دورة_فاكتوري": "pauliengine.pauli_cycle.PauliCycleFactory",
    "باولينجين_باولي_دورة_باولي_دورة_فاكتوري_فروم_هاش": "pauliengine.pauli_cycle.PauliCycleFactory.from_hash",
    "باولينجين_باولي_دورة_باولي_دورة_مجموع_فاكتوري": "pauliengine.pauli_cycle.PauliCycleSumFactory",
    "باولينجين_باولي_نص_باولي_نص_فاكتوري": "pauliengine.pauli_string.PauliStringFactory",
    "باولينجين_باولي_نص_باولي_نص_فاكتوري_إلى_كومبليكس": "pauliengine.pauli_string.PauliStringFactory.to_complex",
    "باولينجين_باولي_نص_باولي_نص_فاكتوري_فروم_هاش": "pauliengine.pauli_string.PauliStringFactory.from_hash",
    "باولينجين_باولي_نص_مجموع_باولي_نص_مجموع_فاكتوري": "pauliengine.pauli_string_sum.PauliStringSumFactory",
    "باولينجين_باولي_نص_مجموع_باولي_نص_مجموع_فاكتوري_إلى_وبينفيرميون": "pauliengine.pauli_string_sum.PauliStringSumFactory.to_openfermion",
    "باولينجين_باولي_نص_مجموع_باولي_نص_مجموع_فاكتوري_زيرو": "pauliengine.pauli_string_sum.PauliStringSumFactory.zero",
    "باولينجين_باولي_نص_مجموع_باولي_نص_مجموع_فاكتوري_فروم_ماتريكس": "pauliengine.pauli_string_sum.PauliStringSumFactory.from_matrix",
    "باولينجين_باولي_نص_مجموع_باولي_نص_مجموع_فاكتوري_فروم_وبينفيرميون": "pauliengine.pauli_string_sum.PauliStringSumFactory.from_openfermion",
    "باولينجين_باولي_نص_مجموع_باولي_نص_مجموع_فاكتوري_ونيت": "pauliengine.pauli_string_sum.PauliStringSumFactory.unit",
    "باولينجين_باولي_نص_مجموع_فروم_وبينفيرميون": "pauliengine.pauli_string_sum.from_openfermion",
    "باولينجين_باولي_وربيت_باولي_وربيت_مجموع_فاكتوري": "pauliengine.pauli_orbit.PauliOrbitSumFactory",
    "باولينجين_سبارس_جلب_سبارس_ثريشولد": "pauliengine.sparse.get_sparse_threshold",
    "باولينجين_سبارس_سبان_اند_ويغت": "pauliengine.sparse.span_and_weight",
    "باولينجين_سبارس_ضبط_سبارس_ثريشولد": "pauliengine.sparse.set_sparse_threshold",
    "باولينجين_سبارس_وس_سبارس": "pauliengine.sparse.use_sparse",
    "باولينجين_ينير_ضرب": "pauliengine.inner_product",
}

PAULIENGINE_CONSTS = {
    "باولينجين_باولي_نص_مجموع_TYPE_تشيكينج": "pauliengine.pauli_string_sum.TYPE_CHECKING",
}

IMPORT_MODULES = ['pauliengine', 'pauliengine.pauli_cycle', 'pauliengine.pauli_orbit', 'pauliengine.pauli_string', 'pauliengine.pauli_string_sum', 'pauliengine.sparse']
IMPORT_CHECK = r"(?<![\w.])(?:pauliengine)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PAULIENGINE_HELP = [
    "# pauliengine - مكتبة pauliengine للغة APL",
]

_PAULIENGINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pauliengine_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PAULIENGINE_CONSTS:
        return PAULIENGINE_CONSTS[word]
    if word in PAULIENGINE_FUNCS:
        return PAULIENGINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PAULIENGINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PAULIENGINE_TOKEN.sub(_pauliengine_replace, text)
