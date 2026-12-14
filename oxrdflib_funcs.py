"""مولّد تلقائياً — مكتبة oxrdflib لـ APL.

مكتبة oxrdflib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oxrdflib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OXRDFLIB_FUNCS = {
    "وكسردفليب_بارسير_وكسيجراف_N_3_بارسير": "oxrdflib.parser.OxigraphN3Parser",
    "وكسردفليب_بارسير_وكسيجراف_N_تريبليس_بارسير": "oxrdflib.parser.OxigraphNTriplesParser",
    "وكسردفليب_بارسير_وكسيجراف_N_كوادس_بارسير": "oxrdflib.parser.OxigraphNQuadsParser",
    "وكسردفليب_بارسير_وكسيجراف_تري_G_بارسير": "oxrdflib.parser.OxigraphTriGParser",
    "وكسردفليب_بارسير_وكسيجراف_تورتل_بارسير": "oxrdflib.parser.OxigraphTurtleParser",
    "وكسردفليب_بارسير_وكسيجراف_جسون_لد_بارسير": "oxrdflib.parser.OxigraphJsonLdParser",
    "وكسردفليب_بارسير_وكسيجراف_ردف_كسمل_بارسير": "oxrdflib.parser.OxigraphRdfXmlParser",
    "وكسردفليب_بارسير_وكسيجراف_ستريمينج_جسون_لد_بارسير": "oxrdflib.parser.OxigraphStreamingJsonLdParser",
    "وكسردفليب_ستور_وكسيجراف_ستور": "oxrdflib.store.OxigraphStore",
    "وكسردفليب_ستور_وكسيجراف_ستور_أضف": "oxrdflib.store.OxigraphStore.add",
    "وكسردفليب_ستور_وكسيجراف_ستور_أضف_N": "oxrdflib.store.OxigraphStore.addN",
    "وكسردفليب_ستور_وكسيجراف_ستور_أضف_جراف": "oxrdflib.store.OxigraphStore.add_graph",
    "وكسردفليب_ستور_وكسيجراف_ستور_أغلق": "oxrdflib.store.OxigraphStore.close",
    "وكسردفليب_ستور_وكسيجراف_ستور_احذف": "oxrdflib.store.OxigraphStore.remove",
    "وكسردفليب_ستور_وكسيجراف_ستور_احذف_جراف": "oxrdflib.store.OxigraphStore.remove_graph",
    "وكسردفليب_ستور_وكسيجراف_ستور_افتح": "oxrdflib.store.OxigraphStore.open",
    "وكسردفليب_ستور_وكسيجراف_ستور_بريفيكس": "oxrdflib.store.OxigraphStore.prefix",
    "وكسردفليب_ستور_وكسيجراف_ستور_بيند": "oxrdflib.store.OxigraphStore.bind",
    "وكسردفليب_ستور_وكسيجراف_ستور_تريبليس": "oxrdflib.store.OxigraphStore.triples",
    "وكسردفليب_ستور_وكسيجراف_ستور_جك": "oxrdflib.store.OxigraphStore.gc",
    "وكسردفليب_ستور_وكسيجراف_ستور_حدّث": "oxrdflib.store.OxigraphStore.update",
    "وكسردفليب_ستور_وكسيجراف_ستور_ديستروي": "oxrdflib.store.OxigraphStore.destroy",
    "وكسردفليب_ستور_وكسيجراف_ستور_رولباك": "oxrdflib.store.OxigraphStore.rollback",
    "وكسردفليب_ستور_وكسيجراف_ستور_كوميت": "oxrdflib.store.OxigraphStore.commit",
    "وكسردفليب_ستور_وكسيجراف_ستور_كونتيكستس": "oxrdflib.store.OxigraphStore.contexts",
    "وكسردفليب_ستور_وكسيجراف_ستور_كويري": "oxrdflib.store.OxigraphStore.query",
    "وكسردفليب_ستور_وكسيجراف_ستور_ناميسباسيس": "oxrdflib.store.OxigraphStore.namespaces",
    "وكسردفليب_ستور_وكسيجراف_ستور_ناميسباك": "oxrdflib.store.OxigraphStore.namespace",
    "وكسردفليب_سيرياليزير_وكسيجراف_N_3_سيرياليزير": "oxrdflib.serializer.OxigraphN3Serializer",
    "وكسردفليب_سيرياليزير_وكسيجراف_N_تريبليس_سيرياليزير": "oxrdflib.serializer.OxigraphNTriplesSerializer",
    "وكسردفليب_سيرياليزير_وكسيجراف_N_كوادس_سيرياليزير": "oxrdflib.serializer.OxigraphNQuadsSerializer",
    "وكسردفليب_سيرياليزير_وكسيجراف_تري_G_سيرياليزير": "oxrdflib.serializer.OxigraphTriGSerializer",
    "وكسردفليب_سيرياليزير_وكسيجراف_تورتل_سيرياليزير": "oxrdflib.serializer.OxigraphTurtleSerializer",
    "وكسردفليب_سيرياليزير_وكسيجراف_جسون_لد_سيرياليزير": "oxrdflib.serializer.OxigraphJsonLdSerializer",
    "وكسردفليب_سيرياليزير_وكسيجراف_ردف_كسمل_سيرياليزير": "oxrdflib.serializer.OxigraphRdfXmlSerializer",
}

OXRDFLIB_CONSTS = {
    "وكسردفليب_ستور_VALID_STORE": "oxrdflib.store.VALID_STORE",
    "وكسردفليب_ستور_داتاسيت_افتراضي_GRAPH_ID": "oxrdflib.store.DATASET_DEFAULT_GRAPH_ID",
}

IMPORT_MODULES = ['oxrdflib', 'oxrdflib.parser', 'oxrdflib.serializer', 'oxrdflib.store']
IMPORT_CHECK = r"(?<![\w.])(?:oxrdflib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OXRDFLIB_HELP = [
    "# oxrdflib - مكتبة oxrdflib للغة APL",
]

_OXRDFLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oxrdflib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OXRDFLIB_CONSTS:
        return OXRDFLIB_CONSTS[word]
    if word in OXRDFLIB_FUNCS:
        return OXRDFLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OXRDFLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OXRDFLIB_TOKEN.sub(_oxrdflib_replace, text)
