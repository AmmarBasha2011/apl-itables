Last updated: 2026-12-04

# مكتبة itables للغة APL

مكتبة itables للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `itables`.

## التثبيت

```
عمار مكتبة تحميل itables
```

أو من داخل مشروعك:

```apl
استورد itables
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `itables`، فلازم تكون متسطبة:

```
pip install itables
```

## الكلمات اللي بتضيفها

**79 عنصراً عربياً** (الدوال: 71، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يتابليس_إعداد_جلب_إعداد_ملف` | `itables.config.get_config_file` | دالة |
| `يتابليس_إعداد_حمّل_إعداد_ملف` | `itables.config.load_config_file` | دالة |
| `يتابليس_إعداد_ضبط_خيارات_فروم_إعداد_ملف` | `itables.config.set_options_from_config_file` | دالة |
| `يتابليس_تيبينج_DT_فور_I_تابليس_خيارات` | `itables.typing.DTForITablesOptions` | دالة |
| `يتابليس_تيبينج_I_تابل_خيارات` | `itables.typing.ITableOptions` | دالة |
| `يتابليس_تيبينج_بيانات_تابل_خيارات` | `itables.typing.DataTableOptions` | دالة |
| `يتابليس_تيبينج_تشيك_يتابل_ارجومينت_أنواع` | `itables.typing.check_itable_argument_types` | دالة |
| `يتابليس_تيبينج_تشيك_يتابل_ارجومينت_ناميس` | `itables.typing.check_itable_argument_names` | دالة |
| `يتابليس_تيبينج_تشيك_يتابل_ارجومينتس` | `itables.typing.check_itable_arguments` | دالة |
| `يتابليس_تيبينج_جافاسكريبت_فونكتيون` | `itables.typing.JavascriptFunction` | دالة |
| `يتابليس_تيبينج_جافاسكريبت_كود` | `itables.typing.JavascriptCode` | دالة |
| `يتابليس_تيبينج_جلب_داتافرام_مودول_اسم` | `itables.typing.get_dataframe_module_name` | دالة |
| `يتابليس_تيبينج_جلب_داتافرام_مودول_اند_نوع_اسم` | `itables.typing.get_dataframe_module_and_type_name` | دالة |
| `يتابليس_تيبينج_جلب_داتافرام_نوع_ديسكريبتيون` | `itables.typing.get_dataframe_type_description` | دالة |
| `يتابليس_تيبينج_جلب_سيلينك_مسج` | `itables.typing.get_silence_msg` | دالة |
| `يتابليس_تيبينج_هل_تيبيجوارد_افيلابل` | `itables.typing.is_typeguard_available` | دالة |
| `يتابليس_جافاسكريبت_إلى_ماركدون_تابل` | `itables.javascript.to_markdown_table` | دالة |
| `يتابليس_جافاسكريبت_إلى_هتمل_داتاتابل` | `itables.javascript.to_html_datatable` | دالة |
| `يتابليس_جافاسكريبت_إلى_هتمل_ستاتيك_بريفيو` | `itables.javascript.to_html_static_preview` | دالة |
| `يتابليس_جافاسكريبت_تشيك_تابل_يد` | `itables.javascript.check_table_id` | دالة |
| `يتابليس_جافاسكريبت_جلب_انيماتيد_لوجو` | `itables.javascript.get_animated_logo` | دالة |
| `يتابليس_جافاسكريبت_جلب_عشري_كولومنس_إلى_بي_فورماتيد_ين_بيثون` | `itables.javascript.get_float_columns_to_be_formatted_in_python` | دالة |
| `يتابليس_جافاسكريبت_جلب_كاتيجوريكال_كولومنس_إلى_بي_ريبريسينتيد_ثراوغ_ثير_رانك` | `itables.javascript.get_categorical_columns_to_be_represented_through_their_rank` | دالة |
| `يتابليس_جافاسكريبت_جلب_كومباكت_ستيل` | `itables.javascript.get_compact_style` | دالة |
| `يتابليس_جافاسكريبت_جلب_كومباكت_كلاسيس` | `itables.javascript.get_compact_classes` | دالة |
| `يتابليس_جافاسكريبت_جلب_مفاتيح_إلى_بي_يفالواتيد` | `itables.javascript.get_keys_to_be_evaluated` | دالة |
| `يتابليس_جافاسكريبت_جلب_يتابل_ارجومينتس` | `itables.javascript.get_itable_arguments` | دالة |
| `يتابليس_جافاسكريبت_جلب_يتابليس_يكستينسيون_ارجومينتس` | `itables.javascript.get_itables_extension_arguments` | دالة |
| `يتابليس_جافاسكريبت_جلب_يكسبانديد_ستيل` | `itables.javascript.get_expanded_style` | دالة |
| `يتابليس_جافاسكريبت_جلب_يكسبانديد_كلاسيس` | `itables.javascript.get_expanded_classes` | دالة |
| `يتابليس_جافاسكريبت_جينيرات_ينيت_وفلين_يتابليس_هتمل` | `itables.javascript.generate_init_offline_itables_html` | دالة |
| `يتابليس_جافاسكريبت_ريبلاك_قيمة` | `itables.javascript.replace_value` | دالة |
| `يتابليس_جافاسكريبت_ساف_ريسيت_فهرس` | `itables.javascript.safe_reset_index` | دالة |
| `يتابليس_جافاسكريبت_شو` | `itables.javascript.show` | دالة |
| `يتابليس_جافاسكريبت_ضبط_افتراضي_خيارات` | `itables.javascript.set_default_options` | دالة |
| `يتابليس_جافاسكريبت_ضبط_يتابليس_ريبر_هتمل_ميثودس` | `itables.javascript.set_itables_repr_html_methods` | دالة |
| `يتابليس_جافاسكريبت_هتمل_تابل_فروم_تيمبلات` | `itables.javascript.html_table_from_template` | دالة |
| `يتابليس_جافاسكريبت_وارن_يف_سيليكتيد_روس_ار_نوت_فيسيبل` | `itables.javascript.warn_if_selected_rows_are_not_visible` | دالة |
| `يتابليس_جافاسكريبت_ينيت_نوتيبوك_نمط` | `itables.javascript.init_notebook_mode` | دالة |
| `يتابليس_داتاتابليس_فورمات_جينيرات_ينكودير` | `itables.datatables_format.generate_encoder` | دالة |
| `يتابليس_داتاتابليس_فورمات_داتاتابليس_روس` | `itables.datatables_format.datatables_rows` | دالة |
| `يتابليس_داتاتابليس_فورمات_يسكاب_نون_فينيت_عشري` | `itables.datatables_format.escape_non_finite_float` | دالة |
| `يتابليس_داتاتابليس_فورمات_يسكاب_هتمل_تشارس` | `itables.datatables_format.escape_html_chars` | دالة |
| `يتابليس_دونسامبل_اس_نبيتيس` | `itables.downsample.as_nbytes` | دالة |
| `يتابليس_دونسامبل_دونسامبل` | `itables.downsample.downsample` | دالة |
| `يتابليس_دونسامبل_شرينك_تواردس_تارجيت_اسبيكت_راتيو` | `itables.downsample.shrink_towards_target_aspect_ratio` | دالة |
| `يتابليس_دونسامبل_نبيتيس` | `itables.downsample.nbytes` | دالة |
| `يتابليس_ستريمليت_ينتيراكتيف_تابل` | `itables.streamlit.interactive_table` | دالة |
| `يتابليس_شو_إعداد_شو_إعداد` | `itables.show_config.show_config` | دالة |
| `يتابليس_شيني_DT` | `itables.shiny.DT` | دالة |
| `يتابليس_شيني_ينيت_يتابليس` | `itables.shiny.init_itables` | دالة |
| `يتابليس_عينة_بانداس_دفس_جلب_بانداس_ستيلير` | `itables.sample_pandas_dfs.get_pandas_styler` | دالة |
| `يتابليس_عينة_بانداس_دفس_جلب_بوبولاتيون` | `itables.sample_pandas_dfs.get_population` | دالة |
| `يتابليس_عينة_بانداس_دفس_جلب_دف_كومبليكس_فهرس` | `itables.sample_pandas_dfs.get_df_complex_index` | دالة |
| `يتابليس_عينة_بانداس_دفس_جلب_قاموس_من_تيست_دفس` | `itables.sample_pandas_dfs.get_dict_of_test_dfs` | دالة |
| `يتابليس_عينة_بانداس_دفس_جلب_قاموس_من_تيست_سيريس` | `itables.sample_pandas_dfs.get_dict_of_test_series` | دالة |
| `يتابليس_عينة_بانداس_دفس_جلب_كاونتريس` | `itables.sample_pandas_dfs.get_countries` | دالة |
| `يتابليس_عينة_بانداس_دفس_جلب_ينديكاتورس` | `itables.sample_pandas_dfs.get_indicators` | دالة |
| `يتابليس_عينة_بانداس_دفس_جينيرات_عشوائي_دف` | `itables.sample_pandas_dfs.generate_random_df` | دالة |
| `يتابليس_عينة_بانداس_دفس_جينيرات_عشوائي_سيريس` | `itables.sample_pandas_dfs.generate_random_series` | دالة |
| `يتابليس_عينة_بولارس_دفس_جلب_بوبولاتيون` | `itables.sample_polars_dfs.get_population` | دالة |
| `يتابليس_عينة_بولارس_دفس_جلب_قاموس_من_تيست_دفس` | `itables.sample_polars_dfs.get_dict_of_test_dfs` | دالة |
| `يتابليس_عينة_بولارس_دفس_جلب_قاموس_من_تيست_سيريس` | `itables.sample_polars_dfs.get_dict_of_test_series` | دالة |
| `يتابليس_عينة_بولارس_دفس_جلب_كاونتريس` | `itables.sample_polars_dfs.get_countries` | دالة |
| `يتابليس_عينة_بولارس_دفس_جلب_ينديكاتورس` | `itables.sample_polars_dfs.get_indicators` | دالة |
| `يتابليس_عينة_دفس_جلب_قاموس_من_تيست_دفس` | `itables.sample_dfs.get_dict_of_test_dfs` | دالة |
| `يتابليس_عينة_دفس_جلب_كاونتريس` | `itables.sample_dfs.get_countries` | دالة |
| `يتابليس_وتيلس_اقرأ_باكاج_ملف` | `itables.utils.read_package_file` | دالة |
| `يتابليس_وتيلس_جد_باكاج_ملف` | `itables.utils.find_package_file` | دالة |
| `يتابليس_ويدجيت_I_تابل` | `itables.widget.ITable` | دالة |
| `يتابليس_ويدجيت_I_تابل_حدّث` | `itables.widget.ITable.update` | دالة |
| `يتابليس_تيبينج_TYPE_تشيكينج` | `itables.typing.TYPE_CHECKING` | ثابت |
| `يتابليس_جافاسكريبت_UNPKG_DT_بوندل_CSS_NO_فيرسيون` | `itables.javascript.UNPKG_DT_BUNDLE_CSS_NO_VERSION` | ثابت |
| `يتابليس_جافاسكريبت_UNPKG_DT_بوندل_URL_NO_فيرسيون` | `itables.javascript.UNPKG_DT_BUNDLE_URL_NO_VERSION` | ثابت |
| `يتابليس_جافاسكريبت_جوجل_COLAB` | `itables.javascript.GOOGLE_COLAB` | ثابت |
| `يتابليس_وتيلس_UNPKG_DT_بوندل_CSS` | `itables.utils.UNPKG_DT_BUNDLE_CSS` | ثابت |
| `يتابليس_وتيلس_UNPKG_DT_بوندل_CSS_NO_فيرسيون` | `itables.utils.UNPKG_DT_BUNDLE_CSS_NO_VERSION` | ثابت |
| `يتابليس_وتيلس_UNPKG_DT_بوندل_URL` | `itables.utils.UNPKG_DT_BUNDLE_URL` | ثابت |
| `يتابليس_وتيلس_UNPKG_DT_بوندل_URL_NO_فيرسيون` | `itables.utils.UNPKG_DT_BUNDLE_URL_NO_VERSION` | ثابت |
