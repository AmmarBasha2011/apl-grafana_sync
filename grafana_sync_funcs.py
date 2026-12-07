"""مولّد تلقائياً — مكتبة grafana_sync لـ APL.

مكتبة grafana_sync للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية grafana_sync، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRAFANA_SYNC_FUNCS = {
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت": "grafana_sync.api.client.GrafanaClient",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_إنشاء_داتاساورك": "grafana_sync.api.client.GrafanaClient.create_datasource",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_إنشاء_ريبورت": "grafana_sync.api.client.GrafanaClient.create_report",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_إنشاء_فولدير": "grafana_sync.api.client.GrafanaClient.create_folder",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_احذف_داتاساورك": "grafana_sync.api.client.GrafanaClient.delete_datasource",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_احذف_داشبورد": "grafana_sync.api.client.GrafanaClient.delete_dashboard",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_احذف_ريبورت": "grafana_sync.api.client.GrafanaClient.delete_report",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_احذف_فولدير": "grafana_sync.api.client.GrafanaClient.delete_folder",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_احذف_كل_فولديرس_اند_داشبوردس_اند_داتاساورسيس": "grafana_sync.api.client.GrafanaClient.delete_all_folders_and_dashboards_and_datasources",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_تشيك_بريستين": "grafana_sync.api.client.GrafanaClient.check_pristine",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_جلب_داتاساورسيس": "grafana_sync.api.client.GrafanaClient.get_datasources",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_جلب_داشبورد": "grafana_sync.api.client.GrafanaClient.get_dashboard",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_جلب_ريبورت": "grafana_sync.api.client.GrafanaClient.get_report",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_جلب_ريبورتس": "grafana_sync.api.client.GrafanaClient.get_reports",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_جلب_فولدير": "grafana_sync.api.client.GrafanaClient.get_folder",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_جلب_فولديرس": "grafana_sync.api.client.GrafanaClient.get_folders",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_جينيرات_تيست_بيانات": "grafana_sync.api.client.GrafanaClient.generate_test_data",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_حدّث_داشبورد": "grafana_sync.api.client.GrafanaClient.update_dashboard",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_حدّث_فولدير": "grafana_sync.api.client.GrafanaClient.update_folder",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_سيرتش_داشبوردس": "grafana_sync.api.client.GrafanaClient.search_dashboards",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_لوجاوت_كل_وسيرس": "grafana_sync.api.client.GrafanaClient.logout_all_users",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_موف_فولدير": "grafana_sync.api.client.GrafanaClient.move_folder",
    "جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_والك": "grafana_sync.api.client.GrafanaClient.walk",
    "جرافانا_تزامن_ابي_موديلس_إنشاء_داتاساورك_ريسبونس": "grafana_sync.api.models.CreateDatasourceResponse",
    "جرافانا_تزامن_ابي_موديلس_إنشاء_ريبورت_ريسبونس": "grafana_sync.api.models.CreateReportResponse",
    "جرافانا_تزامن_ابي_موديلس_إنشاء_فولدير_ريسبونس": "grafana_sync.api.models.CreateFolderResponse",
    "جرافانا_تزامن_ابي_موديلس_جلب_داتاساورسيس_ريسبونس": "grafana_sync.api.models.GetDatasourcesResponse",
    "جرافانا_تزامن_ابي_موديلس_جلب_داشبورد_ريسبونس": "grafana_sync.api.models.GetDashboardResponse",
    "جرافانا_تزامن_ابي_موديلس_جلب_ريبورت_ريسبونس": "grafana_sync.api.models.GetReportResponse",
    "جرافانا_تزامن_ابي_موديلس_جلب_ريبورتس_ريسبونس": "grafana_sync.api.models.GetReportsResponse",
    "جرافانا_تزامن_ابي_موديلس_جلب_فولدير_ريسبونس": "grafana_sync.api.models.GetFolderResponse",
    "جرافانا_تزامن_ابي_موديلس_جلب_فولديرس_ريسبونس": "grafana_sync.api.models.GetFoldersResponse",
    "جرافانا_تزامن_ابي_موديلس_جلب_فولديرس_ريسبونس_عنصر": "grafana_sync.api.models.GetFoldersResponseItem",
    "جرافانا_تزامن_ابي_موديلس_حدّث_داشبورد_ريسبونس": "grafana_sync.api.models.UpdateDashboardResponse",
    "جرافانا_تزامن_ابي_موديلس_حدّث_داشبورد_ريكويست": "grafana_sync.api.models.UpdateDashboardRequest",
    "جرافانا_تزامن_ابي_موديلس_حدّث_فولدير_ريسبونس": "grafana_sync.api.models.UpdateFolderResponse",
    "جرافانا_تزامن_ابي_موديلس_داتاساورك_ديفينيتيون": "grafana_sync.api.models.DatasourceDefinition",
    "جرافانا_تزامن_ابي_موديلس_داشبورد_ميتا": "grafana_sync.api.models.DashboardMeta",
    "جرافانا_تزامن_ابي_موديلس_سيرتش_داشبوردس_ريسبونس": "grafana_sync.api.models.SearchDashboardsResponse",
    "جرافانا_تزامن_ابي_موديلس_سيرتش_داشبوردس_ريسبونس_عنصر": "grafana_sync.api.models.SearchDashboardsResponseItem",
    "جرافانا_تزامن_باكوب_جرافانا_باكوب": "grafana_sync.backup.GrafanaBackup",
    "جرافانا_تزامن_باكوب_جرافانا_باكوب_باكوب_داشبورد": "grafana_sync.backup.GrafanaBackup.backup_dashboard",
    "جرافانا_تزامن_باكوب_جرافانا_باكوب_باكوب_ريبورت": "grafana_sync.backup.GrafanaBackup.backup_report",
    "جرافانا_تزامن_باكوب_جرافانا_باكوب_باكوب_ريكورسيف": "grafana_sync.backup.GrafanaBackup.backup_recursive",
    "جرافانا_تزامن_باكوب_جرافانا_باكوب_باكوب_فولدير": "grafana_sync.backup.GrafanaBackup.backup_folder",
    "جرافانا_تزامن_باكوب_جرافانا_باكوب_والك_باكوب": "grafana_sync.backup.GrafanaBackup.walk_backup",
    "جرافانا_تزامن_تزامن_جرافانا_تزامن": "grafana_sync.sync.GrafanaSync",
    "جرافانا_تزامن_تزامن_جرافانا_تزامن_احذف_داشبورد": "grafana_sync.sync.GrafanaSync.delete_dashboard",
    "جرافانا_تزامن_تزامن_جرافانا_تزامن_تزامن": "grafana_sync.sync.GrafanaSync.sync",
    "جرافانا_تزامن_تزامن_جرافانا_تزامن_تزامن_داشبورد": "grafana_sync.sync.GrafanaSync.sync_dashboard",
    "جرافانا_تزامن_تزامن_جرافانا_تزامن_تزامن_فولدير": "grafana_sync.sync.GrafanaSync.sync_folder",
    "جرافانا_تزامن_تزامن_جرافانا_تزامن_جلب_داتاساورك_مابينج_كلي_تابل": "grafana_sync.sync.GrafanaSync.get_datasource_mapping_cli_table",
    "جرافانا_تزامن_تزامن_جرافانا_تزامن_جلب_دس_طبّق": "grafana_sync.sync.GrafanaSync.get_ds_map",
    "جرافانا_تزامن_تزامن_جرافانا_تزامن_جلب_دست_داتاساورسيس": "grafana_sync.sync.GrafanaSync.get_dst_datasources",
    "جرافانا_تزامن_تزامن_جرافانا_تزامن_جلب_سرك_داتاساورسيس": "grafana_sync.sync.GrafanaSync.get_src_datasources",
    "جرافانا_تزامن_تزامن_جرافانا_تزامن_جلب_سرك_دس_إعداد": "grafana_sync.sync.GrafanaSync.get_src_ds_config",
    "جرافانا_تزامن_تزامن_جرافانا_تزامن_جلب_فولدير_داشبوردس": "grafana_sync.sync.GrafanaSync.get_folder_dashboards",
    "جرافانا_تزامن_تزامن_جرافانا_تزامن_موف_فولديرس_إلى_جديد_بارينتس": "grafana_sync.sync.GrafanaSync.move_folders_to_new_parents",
    "جرافانا_تزامن_تزامن_جرافانا_تزامن_ينسور_دست_بارينت_يكسيستس": "grafana_sync.sync.GrafanaSync.ensure_dst_parent_exists",
    "جرافانا_تزامن_داتاساورك_مابير_دس_مطابقات": "grafana_sync.datasource_mapper.ds_matches",
    "جرافانا_تزامن_داتاساورك_مابير_طبّق_داتاساورسيس": "grafana_sync.datasource_mapper.map_datasources",
    "جرافانا_تزامن_داشبوردس_موديلس_DS_ريف": "grafana_sync.dashboards.models.DSRef",
    "جرافانا_تزامن_داشبوردس_موديلس_بانيل": "grafana_sync.dashboards.models.Panel",
    "جرافانا_تزامن_داشبوردس_موديلس_بانيل_حدّث_داتاساورسيس": "grafana_sync.dashboards.models.Panel.update_datasources",
    "جرافانا_تزامن_داشبوردس_موديلس_بانيل_وبجراد_داتاساورك": "grafana_sync.dashboards.models.Panel.upgrade_datasource",
    "جرافانا_تزامن_داشبوردس_موديلس_بيانات_ساورك": "grafana_sync.dashboards.models.DataSource",
    "جرافانا_تزامن_داشبوردس_موديلس_بيانات_ساورك_حدّث": "grafana_sync.dashboards.models.DataSource.update",
    "جرافانا_تزامن_داشبوردس_موديلس_تارجيت": "grafana_sync.dashboards.models.Target",
    "جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج": "grafana_sync.dashboards.models.Templating",
    "جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_حدّث_داتاساورسيس": "grafana_sync.dashboards.models.Templating.update_datasources",
    "جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_عنصر": "grafana_sync.dashboards.models.TemplatingItem",
    "جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_عنصر_حدّث_داتاساورسيس": "grafana_sync.dashboards.models.TemplatingItem.update_datasources",
    "جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_عنصر_كورينت": "grafana_sync.dashboards.models.TemplatingItemCurrent",
    "جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_عنصر_كورينت_حدّث_داتاساورك": "grafana_sync.dashboards.models.TemplatingItemCurrent.update_datasource",
    "جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_عنصر_كورينت_وبجراد_داتاساورك": "grafana_sync.dashboards.models.TemplatingItemCurrent.upgrade_datasource",
    "جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_عنصر_كويري": "grafana_sync.dashboards.models.TemplatingItemQuery",
    "جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_عنصر_وبجراد_داتاساورسيس": "grafana_sync.dashboards.models.TemplatingItem.upgrade_datasources",
    "جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_وبجراد_داتاساورسيس": "grafana_sync.dashboards.models.Templating.upgrade_datasources",
    "جرافانا_تزامن_داشبوردس_موديلس_داشبورد_بيانات": "grafana_sync.dashboards.models.DashboardData",
    "جرافانا_تزامن_داشبوردس_موديلس_داشبورد_بيانات_حدّث_داتاساورسيس": "grafana_sync.dashboards.models.DashboardData.update_datasources",
    "جرافانا_تزامن_داشبوردس_موديلس_داشبورد_بيانات_وبجراد_داتاساورسيس": "grafana_sync.dashboards.models.DashboardData.upgrade_datasources",
    "جرافانا_تزامن_ريستور_جرافانا_ريستور": "grafana_sync.restore.GrafanaRestore",
    "جرافانا_تزامن_ريستور_جرافانا_ريستور_ريستور_داشبورد": "grafana_sync.restore.GrafanaRestore.restore_dashboard",
    "جرافانا_تزامن_ريستور_جرافانا_ريستور_ريستور_ريبورت": "grafana_sync.restore.GrafanaRestore.restore_report",
    "جرافانا_تزامن_ريستور_جرافانا_ريستور_ريستور_ريكورسيف": "grafana_sync.restore.GrafanaRestore.restore_recursive",
    "جرافانا_تزامن_ريستور_جرافانا_ريستور_ريستور_فولدير": "grafana_sync.restore.GrafanaRestore.restore_folder",
    "جرافانا_تزامن_يكسيبتيونس_باكوب_نوت_فاوند_خطأ": "grafana_sync.exceptions.BackupNotFoundError",
    "جرافانا_تزامن_يكسيبتيونس_جرافانا_ابي_خطأ": "grafana_sync.exceptions.GrafanaApiError",
    "جرافانا_تزامن_يكسيبتيونس_جرافانا_خطأ_ريسبونس": "grafana_sync.exceptions.GrafanaErrorResponse",
    "جرافانا_تزامن_يكسيبتيونس_جرافانا_ريستور_خطأ": "grafana_sync.exceptions.GrafanaRestoreError",
    "جرافانا_تزامن_يكسيبتيونس_جرافانا_نوت_بريستين_خطأ": "grafana_sync.exceptions.GrafanaNotPristineError",
    "جرافانا_تزامن_يكسيبتيونس_داشبورد_نوت_فاوند_خطأ": "grafana_sync.exceptions.DashboardNotFoundError",
    "جرافانا_تزامن_يكسيبتيونس_ديستيناتيون_بارينت_نوت_فاوند_خطأ": "grafana_sync.exceptions.DestinationParentNotFoundError",
    "جرافانا_تزامن_يكسيبتيونس_ونسوبورتيد_داتاساورك_نوع_خطأ": "grafana_sync.exceptions.UnsupportedDatasourceTypeError",
    "جرافانا_تزامن_يكسيبتيونس_ونمابيد_داتاساورك_خطأ": "grafana_sync.exceptions.UnmappedDatasourceError",
    "جرافانا_تزامن_يكسيبتيونس_يكسيستينج_داتاساورسيس_خطأ": "grafana_sync.exceptions.ExistingDatasourcesError",
    "جرافانا_تزامن_يكسيبتيونس_يكسيستينج_داشبوردس_خطأ": "grafana_sync.exceptions.ExistingDashboardsError",
    "جرافانا_تزامن_يكسيبتيونس_يكسيستينج_فولديرس_خطأ": "grafana_sync.exceptions.ExistingFoldersError",
}

GRAFANA_SYNC_CONSTS = {
    "جرافانا_تزامن_ابي_كلينت_فولدير_جينيرال": "grafana_sync.api.client.FOLDER_GENERAL",
    "جرافانا_تزامن_ابي_كلينت_فولدير_شاريدويثم": "grafana_sync.api.client.FOLDER_SHAREDWITHME",
    "جرافانا_تزامن_باكوب_TYPE_تشيكينج": "grafana_sync.backup.TYPE_CHECKING",
    "جرافانا_تزامن_باكوب_فولدير_جينيرال": "grafana_sync.backup.FOLDER_GENERAL",
    "جرافانا_تزامن_باكوب_فولدير_شاريدويثم": "grafana_sync.backup.FOLDER_SHAREDWITHME",
    "جرافانا_تزامن_تزامن_TYPE_تشيكينج": "grafana_sync.sync.TYPE_CHECKING",
    "جرافانا_تزامن_تزامن_فولدير_جينيرال": "grafana_sync.sync.FOLDER_GENERAL",
    "جرافانا_تزامن_تزامن_فولدير_شاريدويثم": "grafana_sync.sync.FOLDER_SHAREDWITHME",
    "جرافانا_تزامن_ريستور_TYPE_تشيكينج": "grafana_sync.restore.TYPE_CHECKING",
    "جرافانا_تزامن_ريستور_فولدير_جينيرال": "grafana_sync.restore.FOLDER_GENERAL",
    "جرافانا_تزامن_ريستور_فولدير_شاريدويثم": "grafana_sync.restore.FOLDER_SHAREDWITHME",
    "جرافانا_تزامن_كلي_TYPE_تشيكينج": "grafana_sync.cli.TYPE_CHECKING",
    "جرافانا_تزامن_كلي_فولدير_جينيرال": "grafana_sync.cli.FOLDER_GENERAL",
    "جرافانا_تزامن_يكسيبتيونس_TYPE_تشيكينج": "grafana_sync.exceptions.TYPE_CHECKING",
}

IMPORT_MODULES = ['grafana_sync', 'grafana_sync.api.client', 'grafana_sync.api.models', 'grafana_sync.backup', 'grafana_sync.cli', 'grafana_sync.dashboards.models', 'grafana_sync.datasource_mapper', 'grafana_sync.exceptions', 'grafana_sync.restore', 'grafana_sync.sync']
IMPORT_CHECK = r"(?<![\w.])(?:grafana_sync)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRAFANA_SYNC_HELP = [
    "# grafana_sync - مكتبة grafana_sync للغة APL",
]

_GRAFANA_SYNC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _grafana_sync_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRAFANA_SYNC_CONSTS:
        return GRAFANA_SYNC_CONSTS[word]
    if word in GRAFANA_SYNC_FUNCS:
        return GRAFANA_SYNC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRAFANA_SYNC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRAFANA_SYNC_TOKEN.sub(_grafana_sync_replace, text)
