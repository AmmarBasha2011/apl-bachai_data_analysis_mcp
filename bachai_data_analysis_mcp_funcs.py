"""Generated APL wrapper for the bachai_data_analysis_mcp distribution."""
import re
BACHAI_DATA_ANALYSIS_MCP_FUNCS = {"مين_فحص_الصحة": "main.health_check"}
BACHAI_DATA_ANALYSIS_MCP_CONSTS = {}
IMPORT_MODULES = ['main']
IMPORT_CHECK = r"(?<![\w.])(?:main)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)
BACHAI_DATA_ANALYSIS_MCP_HELP = ["# bachai_data_analysis_mcp"]
_BACHAI_DATA_ANALYSIS_MCP_TOKEN = re.compile(r"(?P<dot>\.)?(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)(?P<open>\s*\()?")
USER_NAMES = set()
def _bachai_data_analysis_mcp_replace(match):
    dot=match.group('dot'); word=match.group('word'); open_paren=match.group('open')
    if word in USER_NAMES or dot: return match.group(0)
    if word in BACHAI_DATA_ANALYSIS_MCP_CONSTS: return BACHAI_DATA_ANALYSIS_MCP_CONSTS[word]
    if word in BACHAI_DATA_ANALYSIS_MCP_FUNCS: return BACHAI_DATA_ANALYSIS_MCP_FUNCS[word]+(open_paren or '')
    return match.group(0)
def BACHAI_DATA_ANALYSIS_MCP_SUBSTITUTE(text):
    if not text: return text
    return _BACHAI_DATA_ANALYSIS_MCP_TOKEN.sub(_bachai_data_analysis_mcp_replace,text)
