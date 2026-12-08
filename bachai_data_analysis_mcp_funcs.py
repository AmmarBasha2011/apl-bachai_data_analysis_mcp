"""مولّد تلقائياً — مكتبة bachai_data_analysis_mcp لـ APL.

مكتبة bachai_data_analysis_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية main، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BACHAI_DATA_ANALYSIS_MCP_FUNCS = {
    "مين_بيانات_اناليسيس_مكب_سيرفير": "main.DataAnalysisMcpServer",
    "مين_بيانات_اناليسيس_مكب_سيرفير_اناليز_كولومن": "main.DataAnalysisMcpServer.analyze_column",
    "مين_بيانات_اناليسيس_مكب_سيرفير_حمّل_بيانات": "main.DataAnalysisMcpServer.load_data",
    "مين_بيانات_اناليسيس_مكب_سيرفير_ديسكريب_بيانات": "main.DataAnalysisMcpServer.describe_data",
    "مين_بيانات_اناليسيس_مكب_سيرفير_قائمة_داتاسيتس": "main.DataAnalysisMcpServer.list_datasets",
    "مين_بيانات_اناليسيس_مكب_سيرفير_كوريلاتيون_اناليسيس": "main.DataAnalysisMcpServer.correlation_analysis",
    "مين_بيانات_اناليسيس_مكب_سيرفير_هاندل_تول_استدعاء": "main.DataAnalysisMcpServer.handle_tool_call",
    "مين_بيانات_اناليسيس_مكب_سيرفير_هاندل_ريكويست": "main.DataAnalysisMcpServer.handle_request",
    "مين_بيانات_اناليسيس_مكب_سيرفير_هاندل_قائمة_تولس": "main.DataAnalysisMcpServer.handle_list_tools",
    "مين_بيانات_اناليسيس_مكب_سيرفير_هاندل_ينيتياليز": "main.DataAnalysisMcpServer.handle_initialize",
    "مين_مين": "main.main",
    "مين_مين_س": "main.main_sse",
    "مين_مين_ستديو": "main.main_stdio",
}

BACHAI_DATA_ANALYSIS_MCP_CONSTS = {
}

IMPORT_MODULES = ['main']
IMPORT_CHECK = r"(?<![\w.])(?:main)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BACHAI_DATA_ANALYSIS_MCP_HELP = [
    "# bachai_data_analysis_mcp - مكتبة bachai_data_analysis_mcp للغة APL",
]

_BACHAI_DATA_ANALYSIS_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bachai_data_analysis_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BACHAI_DATA_ANALYSIS_MCP_CONSTS:
        return BACHAI_DATA_ANALYSIS_MCP_CONSTS[word]
    if word in BACHAI_DATA_ANALYSIS_MCP_FUNCS:
        return BACHAI_DATA_ANALYSIS_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BACHAI_DATA_ANALYSIS_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BACHAI_DATA_ANALYSIS_MCP_TOKEN.sub(_bachai_data_analysis_mcp_replace, text)
