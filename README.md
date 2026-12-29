Last updated: 2026-12-08

# مكتبة synology_mcp للغة APL

مكتبة synology_mcp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `synology_mcp`.

## التثبيت

```
عمار مكتبة تحميل synology_mcp
```

أو من داخل مشروعك:

```apl
استورد synology_mcp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `synology_mcp`، فلازم تكون متسطبة:

```
pip install synology-mcp
```

## الكلمات اللي بتضيفها

**85 عنصراً عربياً** (الدوال: 74، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سينولوجي_مكب_كور_إعداد_اب_إعداد` | `synology_mcp.core.config.AppConfig` | دالة |
| `سينولوجي_مكب_كور_إعداد_اوث_إعداد` | `synology_mcp.core.config.AuthConfig` | دالة |
| `سينولوجي_مكب_كور_إعداد_تسجيل_إعداد` | `synology_mcp.core.config.LoggingConfig` | دالة |
| `سينولوجي_مكب_كور_إعداد_حمّل_إعداد` | `synology_mcp.core.config.load_config` | دالة |
| `سينولوجي_مكب_كور_إعداد_ديسكوفير_إعداد_مسار` | `synology_mcp.core.config.discover_config_path` | دالة |
| `سينولوجي_مكب_كور_إعداد_كونيكتيون_إعداد` | `synology_mcp.core.config.ConnectionConfig` | دالة |
| `سينولوجي_مكب_كور_إعداد_مودول_إعداد` | `synology_mcp.core.config.ModuleConfig` | دالة |
| `سينولوجي_مكب_كور_اوث_اوث_ماناجير` | `synology_mcp.core.auth.AuthManager` | دالة |
| `سينولوجي_مكب_كور_اوث_اوث_ماناجير_جلب_سيسيون` | `synology_mcp.core.auth.AuthManager.get_session` | دالة |
| `سينولوجي_مكب_كور_اوث_اوث_ماناجير_لوجاوت` | `synology_mcp.core.auth.AuthManager.logout` | دالة |
| `سينولوجي_مكب_كور_اوث_اوث_ماناجير_لوجين` | `synology_mcp.core.auth.AuthManager.login` | دالة |
| `سينولوجي_مكب_كور_حالة_ابي_معلومات_ينتري` | `synology_mcp.core.state.ApiInfoEntry` | دالة |
| `سينولوجي_مكب_كور_حالة_حمّل_حالة` | `synology_mcp.core.state.load_state` | دالة |
| `سينولوجي_مكب_كور_حالة_ساف_حالة` | `synology_mcp.core.state.save_state` | دالة |
| `سينولوجي_مكب_كور_حالة_سيرفير_حالة` | `synology_mcp.core.state.ServerState` | دالة |
| `سينولوجي_مكب_كور_فورماتينج_تري_نود` | `synology_mcp.core.formatting.TreeNode` | دالة |
| `سينولوجي_مكب_كور_فورماتينج_فورمات_تابل` | `synology_mcp.core.formatting.format_table` | دالة |
| `سينولوجي_مكب_كور_فورماتينج_فورمات_تري` | `synology_mcp.core.formatting.format_tree` | دالة |
| `سينولوجي_مكب_كور_فورماتينج_فورمات_تيميستامب` | `synology_mcp.core.formatting.format_timestamp` | دالة |
| `سينولوجي_مكب_كور_فورماتينج_فورمات_حجم` | `synology_mcp.core.formatting.format_size` | دالة |
| `سينولوجي_مكب_كور_فورماتينج_فورمات_خطأ` | `synology_mcp.core.formatting.format_error` | دالة |
| `سينولوجي_مكب_كور_فورماتينج_فورمات_ستاتوس` | `synology_mcp.core.formatting.format_status` | دالة |
| `سينولوجي_مكب_كور_فورماتينج_فورمات_مفتاح_قيمة` | `synology_mcp.core.formatting.format_key_value` | دالة |
| `سينولوجي_مكب_كور_كلينت_دسم_كلينت` | `synology_mcp.core.client.DsmClient` | دالة |
| `سينولوجي_مكب_كور_كلينت_دسم_كلينت_ريكويست` | `synology_mcp.core.client.DsmClient.request` | دالة |
| `سينولوجي_مكب_كور_كلينت_دسم_كلينت_ضبط_ري_اوث_رد_نداء` | `synology_mcp.core.client.DsmClient.set_re_auth_callback` | دالة |
| `سينولوجي_مكب_كور_كلينت_دسم_كلينت_فيتش_دسم_معلومات` | `synology_mcp.core.client.DsmClient.fetch_dsm_info` | دالة |
| `سينولوجي_مكب_كور_كلينت_دسم_كلينت_كويري_ابي_معلومات` | `synology_mcp.core.client.DsmClient.query_api_info` | دالة |
| `سينولوجي_مكب_كور_كلينت_دسم_كلينت_نيجوتيات_فيرسيون` | `synology_mcp.core.client.DsmClient.negotiate_version` | دالة |
| `سينولوجي_مكب_كور_كلينت_دسم_كلينت_يسكاب_مسار_بارام` | `synology_mcp.core.client.DsmClient.escape_path_param` | دالة |
| `سينولوجي_مكب_كور_يرورس_ابي_نوت_فاوند_خطأ` | `synology_mcp.core.errors.ApiNotFoundError` | دالة |
| `سينولوجي_مكب_كور_يرورس_اوثينتيكاتيون_خطأ` | `synology_mcp.core.errors.AuthenticationError` | دالة |
| `سينولوجي_مكب_كور_يرورس_خطأ_فروم_كود` | `synology_mcp.core.errors.error_from_code` | دالة |
| `سينولوجي_مكب_كور_يرورس_ديسك_فول_خطأ` | `synology_mcp.core.errors.DiskFullError` | دالة |
| `سينولوجي_مكب_كور_يرورس_سيسيون_منتهي_خطأ` | `synology_mcp.core.errors.SessionExpiredError` | دالة |
| `سينولوجي_مكب_كور_يرورس_سينولوجي_بيرميسيون_خطأ` | `synology_mcp.core.errors.SynologyPermissionError` | دالة |
| `سينولوجي_مكب_كور_يرورس_سينولوجي_خطأ` | `synology_mcp.core.errors.SynologyError` | دالة |
| `سينولوجي_مكب_كور_يرورس_سينولوجي_ملف_يكسيستس_خطأ` | `synology_mcp.core.errors.SynologyFileExistsError` | دالة |
| `سينولوجي_مكب_كور_يرورس_مسار_نوت_فاوند_خطأ` | `synology_mcp.core.errors.PathNotFoundError` | دالة |
| `سينولوجي_مكب_كور_يرورس_ملف_ستاتيون_خطأ` | `synology_mcp.core.errors.FileStationError` | دالة |
| `سينولوجي_مكب_كور_يرورس_يليجال_اسم_خطأ` | `synology_mcp.core.errors.IllegalNameError` | دالة |
| `سينولوجي_مكب_مودوليس_ابي_ريكويريمينت` | `synology_mcp.modules.ApiRequirement` | دالة |
| `سينولوجي_مكب_مودوليس_افتراضي_انوتاتيونس` | `synology_mcp.modules.default_annotations` | دالة |
| `سينولوجي_مكب_مودوليس_بيرميسيون_تير` | `synology_mcp.modules.PermissionTier` | دالة |
| `سينولوجي_مكب_مودوليس_تول_معلومات` | `synology_mcp.modules.ToolInfo` | دالة |
| `سينولوجي_مكب_مودوليس_ريجيستير_كونتيكست` | `synology_mcp.modules.RegisterContext` | دالة |
| `سينولوجي_مكب_مودوليس_سيستيم_ريجيستير` | `synology_mcp.modules.system.register` | دالة |
| `سينولوجي_مكب_مودوليس_سيستيم_معلومات_جلب_سيستيم_معلومات` | `synology_mcp.modules.system.info.get_system_info` | دالة |
| `سينولوجي_مكب_مودوليس_سيستيم_وتيليزاتيون_جلب_ريساورك_وساج` | `synology_mcp.modules.system.utilization.get_resource_usage` | دالة |
| `سينولوجي_مكب_مودوليس_صفّي_تولس_حسب_بيرميسيون` | `synology_mcp.modules.filter_tools_by_permission` | دالة |
| `سينولوجي_مكب_مودوليس_فاليدات_ابي_ريكويريمينتس` | `synology_mcp.modules.validate_api_requirements` | دالة |
| `سينولوجي_مكب_مودوليس_فيرسيونيد_هاندلير` | `synology_mcp.modules.VersionedHandler` | دالة |
| `سينولوجي_مكب_مودوليس_فيرسيونيد_هاندلير_فيرسيون` | `synology_mcp.modules.VersionedHandler.version` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_ريجيستير` | `synology_mcp.modules.filestation.register` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_سيرتش_سيرتش_فيليس` | `synology_mcp.modules.filestation.search.search_files` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_ليستينج_قائمة_ريسيكل_بين` | `synology_mcp.modules.filestation.listing.list_recycle_bin` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_ليستينج_قائمة_شاريس` | `synology_mcp.modules.filestation.listing.list_shares` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_ليستينج_قائمة_فيليس` | `synology_mcp.modules.filestation.listing.list_files` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_ملف_ستاتيون_سيتينجس` | `synology_mcp.modules.filestation.FileStationSettings` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_ميتاداتا_جلب_دير_حجم` | `synology_mcp.modules.filestation.metadata.get_dir_size` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_ميتاداتا_جلب_ملف_معلومات` | `synology_mcp.modules.filestation.metadata.get_file_info` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_هيلبيرس_بارس_هومان_حجم` | `synology_mcp.modules.filestation.helpers.parse_human_size` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_هيلبيرس_فاليدات_شار_مسار` | `synology_mcp.modules.filestation.helpers.validate_share_path` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_هيلبيرس_مطابقات_باتيرن` | `synology_mcp.modules.filestation.helpers.matches_pattern` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_هيلبيرس_ملف_نوع_يكون` | `synology_mcp.modules.filestation.helpers.file_type_icon` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_هيلبيرس_نورماليز_مسار` | `synology_mcp.modules.filestation.helpers.normalize_path` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_هيلبيرس_يسكاب_مولتي_مسار` | `synology_mcp.modules.filestation.helpers.escape_multi_path` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_وبيراتيونس_إنشاء_فولدير` | `synology_mcp.modules.filestation.operations.create_folder` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_وبيراتيونس_احذف_فيليس` | `synology_mcp.modules.filestation.operations.delete_files` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_وبيراتيونس_انسخ_فيليس` | `synology_mcp.modules.filestation.operations.copy_files` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_وبيراتيونس_ريستور_فروم_ريسيكل_بين` | `synology_mcp.modules.filestation.operations.restore_from_recycle_bin` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_وبيراتيونس_رينام` | `synology_mcp.modules.filestation.operations.rename` | دالة |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_وبيراتيونس_موف_فيليس` | `synology_mcp.modules.filestation.operations.move_files` | دالة |
| `سينولوجي_مكب_مودوليس_مودول_معلومات` | `synology_mcp.modules.ModuleInfo` | دالة |
| `سينولوجي_مكب_كور_إعداد_كورينت_ستشيما_فيرسيون` | `synology_mcp.core.config.CURRENT_SCHEMA_VERSION` | ثابت |
| `سينولوجي_مكب_كور_اوث_TYPE_تشيكينج` | `synology_mcp.core.auth.TYPE_CHECKING` | ثابت |
| `سينولوجي_مكب_مودوليس_TYPE_تشيكينج` | `synology_mcp.modules.TYPE_CHECKING` | ثابت |
| `سينولوجي_مكب_مودوليس_سيستيم_TYPE_تشيكينج` | `synology_mcp.modules.system.TYPE_CHECKING` | ثابت |
| `سينولوجي_مكب_مودوليس_سيستيم_معلومات_TYPE_تشيكينج` | `synology_mcp.modules.system.info.TYPE_CHECKING` | ثابت |
| `سينولوجي_مكب_مودوليس_سيستيم_وتيليزاتيون_TYPE_تشيكينج` | `synology_mcp.modules.system.utilization.TYPE_CHECKING` | ثابت |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_TYPE_تشيكينج` | `synology_mcp.modules.filestation.TYPE_CHECKING` | ثابت |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_سيرتش_TYPE_تشيكينج` | `synology_mcp.modules.filestation.search.TYPE_CHECKING` | ثابت |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_ليستينج_TYPE_تشيكينج` | `synology_mcp.modules.filestation.listing.TYPE_CHECKING` | ثابت |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_ميتاداتا_TYPE_تشيكينج` | `synology_mcp.modules.filestation.metadata.TYPE_CHECKING` | ثابت |
| `سينولوجي_مكب_مودوليس_فيليستاتيون_وبيراتيونس_TYPE_تشيكينج` | `synology_mcp.modules.filestation.operations.TYPE_CHECKING` | ثابت |
