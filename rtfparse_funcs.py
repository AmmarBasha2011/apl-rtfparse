"""مولّد تلقائياً — مكتبة rtfparse لـ APL.

مكتبة rtfparse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rtfparse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RTFPARSE_FUNCS = {
    "رتفبارس_بارسير_رتف_بارسير": "rtfparse.parser.Rtf_Parser",
    "رتفبارس_بارسير_رتف_بارسير_اقرأ_ينكودينج": "rtfparse.parser.Rtf_Parser.read_encoding",
    "رتفبارس_بارسير_رتف_بارسير_بارس_ملف": "rtfparse.parser.Rtf_Parser.parse_file",
    "رتفبارس_تسجيل_كونف_إنشاء_قاموس_إعداد": "rtfparse.logging_conf.create_dict_config",
    "رتفبارس_ري_باتيرنس_بايتات_ريجيكس": "rtfparse.re_patterns.Bytes_Regex",
    "رتفبارس_ري_باتيرنس_بايتات_ريجيكس_ريجيكس_101": "rtfparse.re_patterns.Bytes_Regex.regex101",
    "رتفبارس_ري_باتيرنس_جمّع": "rtfparse.re_patterns.group",
    "رتفبارس_ري_باتيرنس_ناميد_ريجيكس_جمّع": "rtfparse.re_patterns.named_regex_group",
    "رتفبارس_ري_باتيرنس_نو_كابتور": "rtfparse.re_patterns.no_capture",
    "رتفبارس_ري_باتيرنس_نوت_بريسيديد_حسب": "rtfparse.re_patterns.not_preceded_by",
    "رتفبارس_ري_باتيرنس_نوت_فولويد_حسب": "rtfparse.re_patterns.not_followed_by",
    "رتفبارس_رينديريرس_رينديرير": "rtfparse.renderers.Renderer",
    "رتفبارس_رينديريرس_هتمل_ديكابسولاتور_HTML_ديكابسولاتور": "rtfparse.renderers.html_decapsulator.HTML_Decapsulator",
    "رتفبارس_رينديريرس_هتمل_ديكابسولاتور_HTML_ديكابسولاتور_تاب": "rtfparse.renderers.html_decapsulator.HTML_Decapsulator.tab",
    "رتفبارس_رينديريرس_هتمل_ديكابسولاتور_HTML_ديكابسولاتور_تشيك_فرومهتمل": "rtfparse.renderers.html_decapsulator.HTML_Decapsulator.check_fromhtml",
    "رتفبارس_رينديريرس_هتمل_ديكابسولاتور_HTML_ديكابسولاتور_ريندير": "rtfparse.renderers.html_decapsulator.HTML_Decapsulator.render",
    "رتفبارس_رينديريرس_هتمل_ديكابسولاتور_HTML_ديكابسولاتور_ريندير_سيمبول": "rtfparse.renderers.html_decapsulator.HTML_Decapsulator.render_symbol",
    "رتفبارس_رينديريرس_هتمل_ديكابسولاتور_HTML_ديكابسولاتور_نيولين": "rtfparse.renderers.html_decapsulator.HTML_Decapsulator.newline",
    "رتفبارس_رينديريرس_هتمل_ديكابسولاتور_HTML_ديكابسولاتور_يجنور_رتف_توجل": "rtfparse.renderers.html_decapsulator.HTML_Decapsulator.ignore_rtf_toggle",
    "رتفبارس_كلي_ارجومينت_بارسير": "rtfparse.cli.argument_parser",
    "رتفبارس_كلي_ديكابسولات": "rtfparse.cli.decapsulate",
    "رتفبارس_كلي_سيتوب_لوجير": "rtfparse.cli.setup_logger",
    "رتفبارس_كلي_شغّل": "rtfparse.cli.run",
    "رتفبارس_كلي_مين": "rtfparse.cli.main",
    "رتفبارس_وتيلس_بروفيد_دير": "rtfparse.utils.provide_dir",
    "رتفبارس_وتيلس_توس_كومبليمينت": "rtfparse.utils.twos_complement",
    "رتفبارس_وتيلس_وارن": "rtfparse.utils.warn",
    "رتفبارس_وتيلس_وهات_هل_بينج_بارسيد": "rtfparse.utils.what_is_being_parsed",
    "رتفبارس_ينتيتيس_بلين_نص": "rtfparse.entities.Plain_Text",
    "رتفبارس_ينتيتيس_جمّع": "rtfparse.entities.Group",
    "رتفبارس_ينتيتيس_كونترول_سيمبول": "rtfparse.entities.Control_Symbol",
    "رتفبارس_ينتيتيس_كونترول_كلمة": "rtfparse.entities.Control_Word",
    "رتفبارس_ينتيتيس_ينتيتي": "rtfparse.entities.Entity",
    "رتفبارس_ينتيتيس_ينتيتي_بروب": "rtfparse.entities.Entity.probe",
    "رتفبارس_ينومس_بيتيسترينج_نوع": "rtfparse.enums.Bytestring_Type",
}

RTFPARSE_CONSTS = {
    "رتفبارس_ينتيتيس_GROUP_END": "rtfparse.entities.GROUP_END",
    "رتفبارس_ينتيتيس_GROUP_START": "rtfparse.entities.GROUP_START",
    "رتفبارس_ينتيتيس_MAX_CW_ليتيرس": "rtfparse.entities.MAX_CW_LETTERS",
    "رتفبارس_ينتيتيس_MINUS": "rtfparse.entities.MINUS",
    "رتفبارس_ينتيتيس_PLAIN_TEXT": "rtfparse.entities.PLAIN_TEXT",
    "رتفبارس_ينتيتيس_باكسلاش": "rtfparse.entities.BACKSLASH",
    "رتفبارس_ينتيتيس_تشاراكتير": "rtfparse.entities.CHARACTER",
    "رتفبارس_ينتيتيس_ديليميتير": "rtfparse.entities.DELIMITER",
    "رتفبارس_ينتيتيس_سيمبول": "rtfparse.entities.SYMBOL",
    "رتفبارس_ينتيتيس_كونترول_WORD": "rtfparse.entities.CONTROL_WORD",
    "رتفبارس_ينتيتيس_يجنورابل": "rtfparse.entities.IGNORABLE",
    "رتفبارس_ينتيتيس_ينتيجير_ماجنيتود": "rtfparse.entities.INTEGER_MAGNITUDE",
}

IMPORT_MODULES = ['rtfparse', 'rtfparse.cli', 'rtfparse.entities', 'rtfparse.enums', 'rtfparse.logging_conf', 'rtfparse.parser', 'rtfparse.re_patterns', 'rtfparse.renderers', 'rtfparse.renderers.html_decapsulator', 'rtfparse.utils']
IMPORT_CHECK = r"(?<![\w.])(?:rtfparse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RTFPARSE_HELP = [
    "# rtfparse - مكتبة rtfparse للغة APL",
]

_RTFPARSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rtfparse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RTFPARSE_CONSTS:
        return RTFPARSE_CONSTS[word]
    if word in RTFPARSE_FUNCS:
        return RTFPARSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RTFPARSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RTFPARSE_TOKEN.sub(_rtfparse_replace, text)
