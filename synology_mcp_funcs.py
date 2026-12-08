"""مولّد تلقائياً — مكتبة synology_mcp لـ APL.

مكتبة synology_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية synology_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SYNOLOGY_MCP_FUNCS = {
    "سينولوجي_مكب_كور_إعداد_اب_إعداد": "synology_mcp.core.config.AppConfig",
    "سينولوجي_مكب_كور_إعداد_اوث_إعداد": "synology_mcp.core.config.AuthConfig",
    "سينولوجي_مكب_كور_إعداد_تسجيل_إعداد": "synology_mcp.core.config.LoggingConfig",
    "سينولوجي_مكب_كور_إعداد_حمّل_إعداد": "synology_mcp.core.config.load_config",
    "سينولوجي_مكب_كور_إعداد_ديسكوفير_إعداد_مسار": "synology_mcp.core.config.discover_config_path",
    "سينولوجي_مكب_كور_إعداد_كونيكتيون_إعداد": "synology_mcp.core.config.ConnectionConfig",
    "سينولوجي_مكب_كور_إعداد_مودول_إعداد": "synology_mcp.core.config.ModuleConfig",
    "سينولوجي_مكب_كور_اوث_اوث_ماناجير": "synology_mcp.core.auth.AuthManager",
    "سينولوجي_مكب_كور_اوث_اوث_ماناجير_جلب_سيسيون": "synology_mcp.core.auth.AuthManager.get_session",
    "سينولوجي_مكب_كور_اوث_اوث_ماناجير_لوجاوت": "synology_mcp.core.auth.AuthManager.logout",
    "سينولوجي_مكب_كور_اوث_اوث_ماناجير_لوجين": "synology_mcp.core.auth.AuthManager.login",
    "سينولوجي_مكب_كور_حالة_ابي_معلومات_ينتري": "synology_mcp.core.state.ApiInfoEntry",
    "سينولوجي_مكب_كور_حالة_حمّل_حالة": "synology_mcp.core.state.load_state",
    "سينولوجي_مكب_كور_حالة_ساف_حالة": "synology_mcp.core.state.save_state",
    "سينولوجي_مكب_كور_حالة_سيرفير_حالة": "synology_mcp.core.state.ServerState",
    "سينولوجي_مكب_كور_فورماتينج_تري_نود": "synology_mcp.core.formatting.TreeNode",
    "سينولوجي_مكب_كور_فورماتينج_فورمات_تابل": "synology_mcp.core.formatting.format_table",
    "سينولوجي_مكب_كور_فورماتينج_فورمات_تري": "synology_mcp.core.formatting.format_tree",
    "سينولوجي_مكب_كور_فورماتينج_فورمات_تيميستامب": "synology_mcp.core.formatting.format_timestamp",
    "سينولوجي_مكب_كور_فورماتينج_فورمات_حجم": "synology_mcp.core.formatting.format_size",
    "سينولوجي_مكب_كور_فورماتينج_فورمات_خطأ": "synology_mcp.core.formatting.format_error",
    "سينولوجي_مكب_كور_فورماتينج_فورمات_ستاتوس": "synology_mcp.core.formatting.format_status",
    "سينولوجي_مكب_كور_فورماتينج_فورمات_مفتاح_قيمة": "synology_mcp.core.formatting.format_key_value",
    "سينولوجي_مكب_كور_كلينت_دسم_كلينت": "synology_mcp.core.client.DsmClient",
    "سينولوجي_مكب_كور_كلينت_دسم_كلينت_ريكويست": "synology_mcp.core.client.DsmClient.request",
    "سينولوجي_مكب_كور_كلينت_دسم_كلينت_ضبط_ري_اوث_رد_نداء": "synology_mcp.core.client.DsmClient.set_re_auth_callback",
    "سينولوجي_مكب_كور_كلينت_دسم_كلينت_فيتش_دسم_معلومات": "synology_mcp.core.client.DsmClient.fetch_dsm_info",
    "سينولوجي_مكب_كور_كلينت_دسم_كلينت_كويري_ابي_معلومات": "synology_mcp.core.client.DsmClient.query_api_info",
    "سينولوجي_مكب_كور_كلينت_دسم_كلينت_نيجوتيات_فيرسيون": "synology_mcp.core.client.DsmClient.negotiate_version",
    "سينولوجي_مكب_كور_كلينت_دسم_كلينت_يسكاب_مسار_بارام": "synology_mcp.core.client.DsmClient.escape_path_param",
    "سينولوجي_مكب_كور_يرورس_ابي_نوت_فاوند_خطأ": "synology_mcp.core.errors.ApiNotFoundError",
    "سينولوجي_مكب_كور_يرورس_اوثينتيكاتيون_خطأ": "synology_mcp.core.errors.AuthenticationError",
    "سينولوجي_مكب_كور_يرورس_خطأ_فروم_كود": "synology_mcp.core.errors.error_from_code",
    "سينولوجي_مكب_كور_يرورس_ديسك_فول_خطأ": "synology_mcp.core.errors.DiskFullError",
    "سينولوجي_مكب_كور_يرورس_سيسيون_منتهي_خطأ": "synology_mcp.core.errors.SessionExpiredError",
    "سينولوجي_مكب_كور_يرورس_سينولوجي_بيرميسيون_خطأ": "synology_mcp.core.errors.SynologyPermissionError",
    "سينولوجي_مكب_كور_يرورس_سينولوجي_خطأ": "synology_mcp.core.errors.SynologyError",
    "سينولوجي_مكب_كور_يرورس_سينولوجي_ملف_يكسيستس_خطأ": "synology_mcp.core.errors.SynologyFileExistsError",
    "سينولوجي_مكب_كور_يرورس_مسار_نوت_فاوند_خطأ": "synology_mcp.core.errors.PathNotFoundError",
    "سينولوجي_مكب_كور_يرورس_ملف_ستاتيون_خطأ": "synology_mcp.core.errors.FileStationError",
    "سينولوجي_مكب_كور_يرورس_يليجال_اسم_خطأ": "synology_mcp.core.errors.IllegalNameError",
    "سينولوجي_مكب_مودوليس_ابي_ريكويريمينت": "synology_mcp.modules.ApiRequirement",
    "سينولوجي_مكب_مودوليس_افتراضي_انوتاتيونس": "synology_mcp.modules.default_annotations",
    "سينولوجي_مكب_مودوليس_بيرميسيون_تير": "synology_mcp.modules.PermissionTier",
    "سينولوجي_مكب_مودوليس_تول_معلومات": "synology_mcp.modules.ToolInfo",
    "سينولوجي_مكب_مودوليس_ريجيستير_كونتيكست": "synology_mcp.modules.RegisterContext",
    "سينولوجي_مكب_مودوليس_سيستيم_ريجيستير": "synology_mcp.modules.system.register",
    "سينولوجي_مكب_مودوليس_سيستيم_معلومات_جلب_سيستيم_معلومات": "synology_mcp.modules.system.info.get_system_info",
    "سينولوجي_مكب_مودوليس_سيستيم_وتيليزاتيون_جلب_ريساورك_وساج": "synology_mcp.modules.system.utilization.get_resource_usage",
    "سينولوجي_مكب_مودوليس_صفّي_تولس_حسب_بيرميسيون": "synology_mcp.modules.filter_tools_by_permission",
    "سينولوجي_مكب_مودوليس_فاليدات_ابي_ريكويريمينتس": "synology_mcp.modules.validate_api_requirements",
    "سينولوجي_مكب_مودوليس_فيرسيونيد_هاندلير": "synology_mcp.modules.VersionedHandler",
    "سينولوجي_مكب_مودوليس_فيرسيونيد_هاندلير_فيرسيون": "synology_mcp.modules.VersionedHandler.version",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_ريجيستير": "synology_mcp.modules.filestation.register",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_سيرتش_سيرتش_فيليس": "synology_mcp.modules.filestation.search.search_files",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_ليستينج_قائمة_ريسيكل_بين": "synology_mcp.modules.filestation.listing.list_recycle_bin",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_ليستينج_قائمة_شاريس": "synology_mcp.modules.filestation.listing.list_shares",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_ليستينج_قائمة_فيليس": "synology_mcp.modules.filestation.listing.list_files",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_ملف_ستاتيون_سيتينجس": "synology_mcp.modules.filestation.FileStationSettings",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_ميتاداتا_جلب_دير_حجم": "synology_mcp.modules.filestation.metadata.get_dir_size",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_ميتاداتا_جلب_ملف_معلومات": "synology_mcp.modules.filestation.metadata.get_file_info",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_هيلبيرس_بارس_هومان_حجم": "synology_mcp.modules.filestation.helpers.parse_human_size",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_هيلبيرس_فاليدات_شار_مسار": "synology_mcp.modules.filestation.helpers.validate_share_path",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_هيلبيرس_مطابقات_باتيرن": "synology_mcp.modules.filestation.helpers.matches_pattern",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_هيلبيرس_ملف_نوع_يكون": "synology_mcp.modules.filestation.helpers.file_type_icon",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_هيلبيرس_نورماليز_مسار": "synology_mcp.modules.filestation.helpers.normalize_path",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_هيلبيرس_يسكاب_مولتي_مسار": "synology_mcp.modules.filestation.helpers.escape_multi_path",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_وبيراتيونس_إنشاء_فولدير": "synology_mcp.modules.filestation.operations.create_folder",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_وبيراتيونس_احذف_فيليس": "synology_mcp.modules.filestation.operations.delete_files",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_وبيراتيونس_انسخ_فيليس": "synology_mcp.modules.filestation.operations.copy_files",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_وبيراتيونس_ريستور_فروم_ريسيكل_بين": "synology_mcp.modules.filestation.operations.restore_from_recycle_bin",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_وبيراتيونس_رينام": "synology_mcp.modules.filestation.operations.rename",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_وبيراتيونس_موف_فيليس": "synology_mcp.modules.filestation.operations.move_files",
    "سينولوجي_مكب_مودوليس_مودول_معلومات": "synology_mcp.modules.ModuleInfo",
}

SYNOLOGY_MCP_CONSTS = {
    "سينولوجي_مكب_كور_إعداد_كورينت_ستشيما_فيرسيون": "synology_mcp.core.config.CURRENT_SCHEMA_VERSION",
    "سينولوجي_مكب_كور_اوث_TYPE_تشيكينج": "synology_mcp.core.auth.TYPE_CHECKING",
    "سينولوجي_مكب_مودوليس_TYPE_تشيكينج": "synology_mcp.modules.TYPE_CHECKING",
    "سينولوجي_مكب_مودوليس_سيستيم_TYPE_تشيكينج": "synology_mcp.modules.system.TYPE_CHECKING",
    "سينولوجي_مكب_مودوليس_سيستيم_معلومات_TYPE_تشيكينج": "synology_mcp.modules.system.info.TYPE_CHECKING",
    "سينولوجي_مكب_مودوليس_سيستيم_وتيليزاتيون_TYPE_تشيكينج": "synology_mcp.modules.system.utilization.TYPE_CHECKING",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_TYPE_تشيكينج": "synology_mcp.modules.filestation.TYPE_CHECKING",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_سيرتش_TYPE_تشيكينج": "synology_mcp.modules.filestation.search.TYPE_CHECKING",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_ليستينج_TYPE_تشيكينج": "synology_mcp.modules.filestation.listing.TYPE_CHECKING",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_ميتاداتا_TYPE_تشيكينج": "synology_mcp.modules.filestation.metadata.TYPE_CHECKING",
    "سينولوجي_مكب_مودوليس_فيليستاتيون_وبيراتيونس_TYPE_تشيكينج": "synology_mcp.modules.filestation.operations.TYPE_CHECKING",
}

IMPORT_MODULES = ['synology_mcp', 'synology_mcp.core.auth', 'synology_mcp.core.client', 'synology_mcp.core.config', 'synology_mcp.core.errors', 'synology_mcp.core.formatting', 'synology_mcp.core.state', 'synology_mcp.modules', 'synology_mcp.modules.filestation', 'synology_mcp.modules.filestation.helpers', 'synology_mcp.modules.filestation.listing', 'synology_mcp.modules.filestation.metadata', 'synology_mcp.modules.filestation.operations', 'synology_mcp.modules.filestation.search', 'synology_mcp.modules.system', 'synology_mcp.modules.system.info', 'synology_mcp.modules.system.utilization']
IMPORT_CHECK = r"(?<![\w.])(?:synology_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SYNOLOGY_MCP_HELP = [
    "# synology_mcp - مكتبة synology_mcp للغة APL",
]

_SYNOLOGY_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _synology_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SYNOLOGY_MCP_CONSTS:
        return SYNOLOGY_MCP_CONSTS[word]
    if word in SYNOLOGY_MCP_FUNCS:
        return SYNOLOGY_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SYNOLOGY_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SYNOLOGY_MCP_TOKEN.sub(_synology_mcp_replace, text)
