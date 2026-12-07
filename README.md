# مكتبة grafana_sync للغة APL

مكتبة grafana_sync للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `grafana_sync`.

## التثبيت

```
عمار مكتبة تحميل grafana_sync
```

أو من داخل مشروعك:

```apl
استورد grafana_sync
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `grafana_sync`، فلازم تكون متسطبة:

```
pip install grafana-sync
```

## الكلمات اللي بتضيفها

**112 عنصراً عربياً** (الدوال: 98، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت` | `grafana_sync.api.client.GrafanaClient` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_إنشاء_داتاساورك` | `grafana_sync.api.client.GrafanaClient.create_datasource` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_إنشاء_ريبورت` | `grafana_sync.api.client.GrafanaClient.create_report` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_إنشاء_فولدير` | `grafana_sync.api.client.GrafanaClient.create_folder` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_احذف_داتاساورك` | `grafana_sync.api.client.GrafanaClient.delete_datasource` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_احذف_داشبورد` | `grafana_sync.api.client.GrafanaClient.delete_dashboard` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_احذف_ريبورت` | `grafana_sync.api.client.GrafanaClient.delete_report` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_احذف_فولدير` | `grafana_sync.api.client.GrafanaClient.delete_folder` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_احذف_كل_فولديرس_اند_داشبوردس_اند_داتاساورسيس` | `grafana_sync.api.client.GrafanaClient.delete_all_folders_and_dashboards_and_datasources` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_تشيك_بريستين` | `grafana_sync.api.client.GrafanaClient.check_pristine` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_جلب_داتاساورسيس` | `grafana_sync.api.client.GrafanaClient.get_datasources` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_جلب_داشبورد` | `grafana_sync.api.client.GrafanaClient.get_dashboard` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_جلب_ريبورت` | `grafana_sync.api.client.GrafanaClient.get_report` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_جلب_ريبورتس` | `grafana_sync.api.client.GrafanaClient.get_reports` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_جلب_فولدير` | `grafana_sync.api.client.GrafanaClient.get_folder` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_جلب_فولديرس` | `grafana_sync.api.client.GrafanaClient.get_folders` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_جينيرات_تيست_بيانات` | `grafana_sync.api.client.GrafanaClient.generate_test_data` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_حدّث_داشبورد` | `grafana_sync.api.client.GrafanaClient.update_dashboard` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_حدّث_فولدير` | `grafana_sync.api.client.GrafanaClient.update_folder` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_سيرتش_داشبوردس` | `grafana_sync.api.client.GrafanaClient.search_dashboards` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_لوجاوت_كل_وسيرس` | `grafana_sync.api.client.GrafanaClient.logout_all_users` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_موف_فولدير` | `grafana_sync.api.client.GrafanaClient.move_folder` | دالة |
| `جرافانا_تزامن_ابي_كلينت_جرافانا_كلينت_والك` | `grafana_sync.api.client.GrafanaClient.walk` | دالة |
| `جرافانا_تزامن_ابي_موديلس_إنشاء_داتاساورك_ريسبونس` | `grafana_sync.api.models.CreateDatasourceResponse` | دالة |
| `جرافانا_تزامن_ابي_موديلس_إنشاء_ريبورت_ريسبونس` | `grafana_sync.api.models.CreateReportResponse` | دالة |
| `جرافانا_تزامن_ابي_موديلس_إنشاء_فولدير_ريسبونس` | `grafana_sync.api.models.CreateFolderResponse` | دالة |
| `جرافانا_تزامن_ابي_موديلس_جلب_داتاساورسيس_ريسبونس` | `grafana_sync.api.models.GetDatasourcesResponse` | دالة |
| `جرافانا_تزامن_ابي_موديلس_جلب_داشبورد_ريسبونس` | `grafana_sync.api.models.GetDashboardResponse` | دالة |
| `جرافانا_تزامن_ابي_موديلس_جلب_ريبورت_ريسبونس` | `grafana_sync.api.models.GetReportResponse` | دالة |
| `جرافانا_تزامن_ابي_موديلس_جلب_ريبورتس_ريسبونس` | `grafana_sync.api.models.GetReportsResponse` | دالة |
| `جرافانا_تزامن_ابي_موديلس_جلب_فولدير_ريسبونس` | `grafana_sync.api.models.GetFolderResponse` | دالة |
| `جرافانا_تزامن_ابي_موديلس_جلب_فولديرس_ريسبونس` | `grafana_sync.api.models.GetFoldersResponse` | دالة |
| `جرافانا_تزامن_ابي_موديلس_جلب_فولديرس_ريسبونس_عنصر` | `grafana_sync.api.models.GetFoldersResponseItem` | دالة |
| `جرافانا_تزامن_ابي_موديلس_حدّث_داشبورد_ريسبونس` | `grafana_sync.api.models.UpdateDashboardResponse` | دالة |
| `جرافانا_تزامن_ابي_موديلس_حدّث_داشبورد_ريكويست` | `grafana_sync.api.models.UpdateDashboardRequest` | دالة |
| `جرافانا_تزامن_ابي_موديلس_حدّث_فولدير_ريسبونس` | `grafana_sync.api.models.UpdateFolderResponse` | دالة |
| `جرافانا_تزامن_ابي_موديلس_داتاساورك_ديفينيتيون` | `grafana_sync.api.models.DatasourceDefinition` | دالة |
| `جرافانا_تزامن_ابي_موديلس_داشبورد_ميتا` | `grafana_sync.api.models.DashboardMeta` | دالة |
| `جرافانا_تزامن_ابي_موديلس_سيرتش_داشبوردس_ريسبونس` | `grafana_sync.api.models.SearchDashboardsResponse` | دالة |
| `جرافانا_تزامن_ابي_موديلس_سيرتش_داشبوردس_ريسبونس_عنصر` | `grafana_sync.api.models.SearchDashboardsResponseItem` | دالة |
| `جرافانا_تزامن_باكوب_جرافانا_باكوب` | `grafana_sync.backup.GrafanaBackup` | دالة |
| `جرافانا_تزامن_باكوب_جرافانا_باكوب_باكوب_داشبورد` | `grafana_sync.backup.GrafanaBackup.backup_dashboard` | دالة |
| `جرافانا_تزامن_باكوب_جرافانا_باكوب_باكوب_ريبورت` | `grafana_sync.backup.GrafanaBackup.backup_report` | دالة |
| `جرافانا_تزامن_باكوب_جرافانا_باكوب_باكوب_ريكورسيف` | `grafana_sync.backup.GrafanaBackup.backup_recursive` | دالة |
| `جرافانا_تزامن_باكوب_جرافانا_باكوب_باكوب_فولدير` | `grafana_sync.backup.GrafanaBackup.backup_folder` | دالة |
| `جرافانا_تزامن_باكوب_جرافانا_باكوب_والك_باكوب` | `grafana_sync.backup.GrafanaBackup.walk_backup` | دالة |
| `جرافانا_تزامن_تزامن_جرافانا_تزامن` | `grafana_sync.sync.GrafanaSync` | دالة |
| `جرافانا_تزامن_تزامن_جرافانا_تزامن_احذف_داشبورد` | `grafana_sync.sync.GrafanaSync.delete_dashboard` | دالة |
| `جرافانا_تزامن_تزامن_جرافانا_تزامن_تزامن` | `grafana_sync.sync.GrafanaSync.sync` | دالة |
| `جرافانا_تزامن_تزامن_جرافانا_تزامن_تزامن_داشبورد` | `grafana_sync.sync.GrafanaSync.sync_dashboard` | دالة |
| `جرافانا_تزامن_تزامن_جرافانا_تزامن_تزامن_فولدير` | `grafana_sync.sync.GrafanaSync.sync_folder` | دالة |
| `جرافانا_تزامن_تزامن_جرافانا_تزامن_جلب_داتاساورك_مابينج_كلي_تابل` | `grafana_sync.sync.GrafanaSync.get_datasource_mapping_cli_table` | دالة |
| `جرافانا_تزامن_تزامن_جرافانا_تزامن_جلب_دس_طبّق` | `grafana_sync.sync.GrafanaSync.get_ds_map` | دالة |
| `جرافانا_تزامن_تزامن_جرافانا_تزامن_جلب_دست_داتاساورسيس` | `grafana_sync.sync.GrafanaSync.get_dst_datasources` | دالة |
| `جرافانا_تزامن_تزامن_جرافانا_تزامن_جلب_سرك_داتاساورسيس` | `grafana_sync.sync.GrafanaSync.get_src_datasources` | دالة |
| `جرافانا_تزامن_تزامن_جرافانا_تزامن_جلب_سرك_دس_إعداد` | `grafana_sync.sync.GrafanaSync.get_src_ds_config` | دالة |
| `جرافانا_تزامن_تزامن_جرافانا_تزامن_جلب_فولدير_داشبوردس` | `grafana_sync.sync.GrafanaSync.get_folder_dashboards` | دالة |
| `جرافانا_تزامن_تزامن_جرافانا_تزامن_موف_فولديرس_إلى_جديد_بارينتس` | `grafana_sync.sync.GrafanaSync.move_folders_to_new_parents` | دالة |
| `جرافانا_تزامن_تزامن_جرافانا_تزامن_ينسور_دست_بارينت_يكسيستس` | `grafana_sync.sync.GrafanaSync.ensure_dst_parent_exists` | دالة |
| `جرافانا_تزامن_داتاساورك_مابير_دس_مطابقات` | `grafana_sync.datasource_mapper.ds_matches` | دالة |
| `جرافانا_تزامن_داتاساورك_مابير_طبّق_داتاساورسيس` | `grafana_sync.datasource_mapper.map_datasources` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_DS_ريف` | `grafana_sync.dashboards.models.DSRef` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_بانيل` | `grafana_sync.dashboards.models.Panel` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_بانيل_حدّث_داتاساورسيس` | `grafana_sync.dashboards.models.Panel.update_datasources` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_بانيل_وبجراد_داتاساورك` | `grafana_sync.dashboards.models.Panel.upgrade_datasource` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_بيانات_ساورك` | `grafana_sync.dashboards.models.DataSource` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_بيانات_ساورك_حدّث` | `grafana_sync.dashboards.models.DataSource.update` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_تارجيت` | `grafana_sync.dashboards.models.Target` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج` | `grafana_sync.dashboards.models.Templating` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_حدّث_داتاساورسيس` | `grafana_sync.dashboards.models.Templating.update_datasources` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_عنصر` | `grafana_sync.dashboards.models.TemplatingItem` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_عنصر_حدّث_داتاساورسيس` | `grafana_sync.dashboards.models.TemplatingItem.update_datasources` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_عنصر_كورينت` | `grafana_sync.dashboards.models.TemplatingItemCurrent` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_عنصر_كورينت_حدّث_داتاساورك` | `grafana_sync.dashboards.models.TemplatingItemCurrent.update_datasource` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_عنصر_كورينت_وبجراد_داتاساورك` | `grafana_sync.dashboards.models.TemplatingItemCurrent.upgrade_datasource` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_عنصر_كويري` | `grafana_sync.dashboards.models.TemplatingItemQuery` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_عنصر_وبجراد_داتاساورسيس` | `grafana_sync.dashboards.models.TemplatingItem.upgrade_datasources` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_تيمبلاتينج_وبجراد_داتاساورسيس` | `grafana_sync.dashboards.models.Templating.upgrade_datasources` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_داشبورد_بيانات` | `grafana_sync.dashboards.models.DashboardData` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_داشبورد_بيانات_حدّث_داتاساورسيس` | `grafana_sync.dashboards.models.DashboardData.update_datasources` | دالة |
| `جرافانا_تزامن_داشبوردس_موديلس_داشبورد_بيانات_وبجراد_داتاساورسيس` | `grafana_sync.dashboards.models.DashboardData.upgrade_datasources` | دالة |
| `جرافانا_تزامن_ريستور_جرافانا_ريستور` | `grafana_sync.restore.GrafanaRestore` | دالة |
| `جرافانا_تزامن_ريستور_جرافانا_ريستور_ريستور_داشبورد` | `grafana_sync.restore.GrafanaRestore.restore_dashboard` | دالة |
| `جرافانا_تزامن_ريستور_جرافانا_ريستور_ريستور_ريبورت` | `grafana_sync.restore.GrafanaRestore.restore_report` | دالة |
| `جرافانا_تزامن_ريستور_جرافانا_ريستور_ريستور_ريكورسيف` | `grafana_sync.restore.GrafanaRestore.restore_recursive` | دالة |
| `جرافانا_تزامن_ريستور_جرافانا_ريستور_ريستور_فولدير` | `grafana_sync.restore.GrafanaRestore.restore_folder` | دالة |
| `جرافانا_تزامن_يكسيبتيونس_باكوب_نوت_فاوند_خطأ` | `grafana_sync.exceptions.BackupNotFoundError` | دالة |
| `جرافانا_تزامن_يكسيبتيونس_جرافانا_ابي_خطأ` | `grafana_sync.exceptions.GrafanaApiError` | دالة |
| `جرافانا_تزامن_يكسيبتيونس_جرافانا_خطأ_ريسبونس` | `grafana_sync.exceptions.GrafanaErrorResponse` | دالة |
| `جرافانا_تزامن_يكسيبتيونس_جرافانا_ريستور_خطأ` | `grafana_sync.exceptions.GrafanaRestoreError` | دالة |
| `جرافانا_تزامن_يكسيبتيونس_جرافانا_نوت_بريستين_خطأ` | `grafana_sync.exceptions.GrafanaNotPristineError` | دالة |
| `جرافانا_تزامن_يكسيبتيونس_داشبورد_نوت_فاوند_خطأ` | `grafana_sync.exceptions.DashboardNotFoundError` | دالة |
| `جرافانا_تزامن_يكسيبتيونس_ديستيناتيون_بارينت_نوت_فاوند_خطأ` | `grafana_sync.exceptions.DestinationParentNotFoundError` | دالة |
| `جرافانا_تزامن_يكسيبتيونس_ونسوبورتيد_داتاساورك_نوع_خطأ` | `grafana_sync.exceptions.UnsupportedDatasourceTypeError` | دالة |
| `جرافانا_تزامن_يكسيبتيونس_ونمابيد_داتاساورك_خطأ` | `grafana_sync.exceptions.UnmappedDatasourceError` | دالة |
| `جرافانا_تزامن_يكسيبتيونس_يكسيستينج_داتاساورسيس_خطأ` | `grafana_sync.exceptions.ExistingDatasourcesError` | دالة |
| `جرافانا_تزامن_يكسيبتيونس_يكسيستينج_داشبوردس_خطأ` | `grafana_sync.exceptions.ExistingDashboardsError` | دالة |
| `جرافانا_تزامن_يكسيبتيونس_يكسيستينج_فولديرس_خطأ` | `grafana_sync.exceptions.ExistingFoldersError` | دالة |
| `جرافانا_تزامن_ابي_كلينت_فولدير_جينيرال` | `grafana_sync.api.client.FOLDER_GENERAL` | ثابت |
| `جرافانا_تزامن_ابي_كلينت_فولدير_شاريدويثم` | `grafana_sync.api.client.FOLDER_SHAREDWITHME` | ثابت |
| `جرافانا_تزامن_باكوب_TYPE_تشيكينج` | `grafana_sync.backup.TYPE_CHECKING` | ثابت |
| `جرافانا_تزامن_باكوب_فولدير_جينيرال` | `grafana_sync.backup.FOLDER_GENERAL` | ثابت |
| `جرافانا_تزامن_باكوب_فولدير_شاريدويثم` | `grafana_sync.backup.FOLDER_SHAREDWITHME` | ثابت |
| `جرافانا_تزامن_تزامن_TYPE_تشيكينج` | `grafana_sync.sync.TYPE_CHECKING` | ثابت |
| `جرافانا_تزامن_تزامن_فولدير_جينيرال` | `grafana_sync.sync.FOLDER_GENERAL` | ثابت |
| `جرافانا_تزامن_تزامن_فولدير_شاريدويثم` | `grafana_sync.sync.FOLDER_SHAREDWITHME` | ثابت |
| `جرافانا_تزامن_ريستور_TYPE_تشيكينج` | `grafana_sync.restore.TYPE_CHECKING` | ثابت |
| `جرافانا_تزامن_ريستور_فولدير_جينيرال` | `grafana_sync.restore.FOLDER_GENERAL` | ثابت |
| `جرافانا_تزامن_ريستور_فولدير_شاريدويثم` | `grafana_sync.restore.FOLDER_SHAREDWITHME` | ثابت |
| `جرافانا_تزامن_كلي_TYPE_تشيكينج` | `grafana_sync.cli.TYPE_CHECKING` | ثابت |
| `جرافانا_تزامن_كلي_فولدير_جينيرال` | `grafana_sync.cli.FOLDER_GENERAL` | ثابت |
| `جرافانا_تزامن_يكسيبتيونس_TYPE_تشيكينج` | `grafana_sync.exceptions.TYPE_CHECKING` | ثابت |
