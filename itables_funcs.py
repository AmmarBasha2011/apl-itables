"""مولّد تلقائياً — مكتبة itables لـ APL.

مكتبة itables للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية itables، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ITABLES_FUNCS = {
    "يتابليس_إعداد_جلب_إعداد_ملف": "itables.config.get_config_file",
    "يتابليس_إعداد_حمّل_إعداد_ملف": "itables.config.load_config_file",
    "يتابليس_إعداد_ضبط_خيارات_فروم_إعداد_ملف": "itables.config.set_options_from_config_file",
    "يتابليس_تيبينج_DT_فور_I_تابليس_خيارات": "itables.typing.DTForITablesOptions",
    "يتابليس_تيبينج_I_تابل_خيارات": "itables.typing.ITableOptions",
    "يتابليس_تيبينج_بيانات_تابل_خيارات": "itables.typing.DataTableOptions",
    "يتابليس_تيبينج_تشيك_يتابل_ارجومينت_أنواع": "itables.typing.check_itable_argument_types",
    "يتابليس_تيبينج_تشيك_يتابل_ارجومينت_ناميس": "itables.typing.check_itable_argument_names",
    "يتابليس_تيبينج_تشيك_يتابل_ارجومينتس": "itables.typing.check_itable_arguments",
    "يتابليس_تيبينج_جافاسكريبت_فونكتيون": "itables.typing.JavascriptFunction",
    "يتابليس_تيبينج_جافاسكريبت_كود": "itables.typing.JavascriptCode",
    "يتابليس_تيبينج_جلب_داتافرام_مودول_اسم": "itables.typing.get_dataframe_module_name",
    "يتابليس_تيبينج_جلب_داتافرام_مودول_اند_نوع_اسم": "itables.typing.get_dataframe_module_and_type_name",
    "يتابليس_تيبينج_جلب_داتافرام_نوع_ديسكريبتيون": "itables.typing.get_dataframe_type_description",
    "يتابليس_تيبينج_جلب_سيلينك_مسج": "itables.typing.get_silence_msg",
    "يتابليس_تيبينج_هل_تيبيجوارد_افيلابل": "itables.typing.is_typeguard_available",
    "يتابليس_جافاسكريبت_إلى_ماركدون_تابل": "itables.javascript.to_markdown_table",
    "يتابليس_جافاسكريبت_إلى_هتمل_داتاتابل": "itables.javascript.to_html_datatable",
    "يتابليس_جافاسكريبت_إلى_هتمل_ستاتيك_بريفيو": "itables.javascript.to_html_static_preview",
    "يتابليس_جافاسكريبت_تشيك_تابل_يد": "itables.javascript.check_table_id",
    "يتابليس_جافاسكريبت_جلب_انيماتيد_لوجو": "itables.javascript.get_animated_logo",
    "يتابليس_جافاسكريبت_جلب_عشري_كولومنس_إلى_بي_فورماتيد_ين_بيثون": "itables.javascript.get_float_columns_to_be_formatted_in_python",
    "يتابليس_جافاسكريبت_جلب_كاتيجوريكال_كولومنس_إلى_بي_ريبريسينتيد_ثراوغ_ثير_رانك": "itables.javascript.get_categorical_columns_to_be_represented_through_their_rank",
    "يتابليس_جافاسكريبت_جلب_كومباكت_ستيل": "itables.javascript.get_compact_style",
    "يتابليس_جافاسكريبت_جلب_كومباكت_كلاسيس": "itables.javascript.get_compact_classes",
    "يتابليس_جافاسكريبت_جلب_مفاتيح_إلى_بي_يفالواتيد": "itables.javascript.get_keys_to_be_evaluated",
    "يتابليس_جافاسكريبت_جلب_يتابل_ارجومينتس": "itables.javascript.get_itable_arguments",
    "يتابليس_جافاسكريبت_جلب_يتابليس_يكستينسيون_ارجومينتس": "itables.javascript.get_itables_extension_arguments",
    "يتابليس_جافاسكريبت_جلب_يكسبانديد_ستيل": "itables.javascript.get_expanded_style",
    "يتابليس_جافاسكريبت_جلب_يكسبانديد_كلاسيس": "itables.javascript.get_expanded_classes",
    "يتابليس_جافاسكريبت_جينيرات_ينيت_وفلين_يتابليس_هتمل": "itables.javascript.generate_init_offline_itables_html",
    "يتابليس_جافاسكريبت_ريبلاك_قيمة": "itables.javascript.replace_value",
    "يتابليس_جافاسكريبت_ساف_ريسيت_فهرس": "itables.javascript.safe_reset_index",
    "يتابليس_جافاسكريبت_شو": "itables.javascript.show",
    "يتابليس_جافاسكريبت_ضبط_افتراضي_خيارات": "itables.javascript.set_default_options",
    "يتابليس_جافاسكريبت_ضبط_يتابليس_ريبر_هتمل_ميثودس": "itables.javascript.set_itables_repr_html_methods",
    "يتابليس_جافاسكريبت_هتمل_تابل_فروم_تيمبلات": "itables.javascript.html_table_from_template",
    "يتابليس_جافاسكريبت_وارن_يف_سيليكتيد_روس_ار_نوت_فيسيبل": "itables.javascript.warn_if_selected_rows_are_not_visible",
    "يتابليس_جافاسكريبت_ينيت_نوتيبوك_نمط": "itables.javascript.init_notebook_mode",
    "يتابليس_داتاتابليس_فورمات_جينيرات_ينكودير": "itables.datatables_format.generate_encoder",
    "يتابليس_داتاتابليس_فورمات_داتاتابليس_روس": "itables.datatables_format.datatables_rows",
    "يتابليس_داتاتابليس_فورمات_يسكاب_نون_فينيت_عشري": "itables.datatables_format.escape_non_finite_float",
    "يتابليس_داتاتابليس_فورمات_يسكاب_هتمل_تشارس": "itables.datatables_format.escape_html_chars",
    "يتابليس_دونسامبل_اس_نبيتيس": "itables.downsample.as_nbytes",
    "يتابليس_دونسامبل_دونسامبل": "itables.downsample.downsample",
    "يتابليس_دونسامبل_شرينك_تواردس_تارجيت_اسبيكت_راتيو": "itables.downsample.shrink_towards_target_aspect_ratio",
    "يتابليس_دونسامبل_نبيتيس": "itables.downsample.nbytes",
    "يتابليس_ستريمليت_ينتيراكتيف_تابل": "itables.streamlit.interactive_table",
    "يتابليس_شو_إعداد_شو_إعداد": "itables.show_config.show_config",
    "يتابليس_شيني_DT": "itables.shiny.DT",
    "يتابليس_شيني_ينيت_يتابليس": "itables.shiny.init_itables",
    "يتابليس_عينة_بانداس_دفس_جلب_بانداس_ستيلير": "itables.sample_pandas_dfs.get_pandas_styler",
    "يتابليس_عينة_بانداس_دفس_جلب_بوبولاتيون": "itables.sample_pandas_dfs.get_population",
    "يتابليس_عينة_بانداس_دفس_جلب_دف_كومبليكس_فهرس": "itables.sample_pandas_dfs.get_df_complex_index",
    "يتابليس_عينة_بانداس_دفس_جلب_قاموس_من_تيست_دفس": "itables.sample_pandas_dfs.get_dict_of_test_dfs",
    "يتابليس_عينة_بانداس_دفس_جلب_قاموس_من_تيست_سيريس": "itables.sample_pandas_dfs.get_dict_of_test_series",
    "يتابليس_عينة_بانداس_دفس_جلب_كاونتريس": "itables.sample_pandas_dfs.get_countries",
    "يتابليس_عينة_بانداس_دفس_جلب_ينديكاتورس": "itables.sample_pandas_dfs.get_indicators",
    "يتابليس_عينة_بانداس_دفس_جينيرات_عشوائي_دف": "itables.sample_pandas_dfs.generate_random_df",
    "يتابليس_عينة_بانداس_دفس_جينيرات_عشوائي_سيريس": "itables.sample_pandas_dfs.generate_random_series",
    "يتابليس_عينة_بولارس_دفس_جلب_بوبولاتيون": "itables.sample_polars_dfs.get_population",
    "يتابليس_عينة_بولارس_دفس_جلب_قاموس_من_تيست_دفس": "itables.sample_polars_dfs.get_dict_of_test_dfs",
    "يتابليس_عينة_بولارس_دفس_جلب_قاموس_من_تيست_سيريس": "itables.sample_polars_dfs.get_dict_of_test_series",
    "يتابليس_عينة_بولارس_دفس_جلب_كاونتريس": "itables.sample_polars_dfs.get_countries",
    "يتابليس_عينة_بولارس_دفس_جلب_ينديكاتورس": "itables.sample_polars_dfs.get_indicators",
    "يتابليس_عينة_دفس_جلب_قاموس_من_تيست_دفس": "itables.sample_dfs.get_dict_of_test_dfs",
    "يتابليس_عينة_دفس_جلب_كاونتريس": "itables.sample_dfs.get_countries",
    "يتابليس_وتيلس_اقرأ_باكاج_ملف": "itables.utils.read_package_file",
    "يتابليس_وتيلس_جد_باكاج_ملف": "itables.utils.find_package_file",
    "يتابليس_ويدجيت_I_تابل": "itables.widget.ITable",
    "يتابليس_ويدجيت_I_تابل_حدّث": "itables.widget.ITable.update",
}

ITABLES_CONSTS = {
    "يتابليس_تيبينج_TYPE_تشيكينج": "itables.typing.TYPE_CHECKING",
    "يتابليس_جافاسكريبت_UNPKG_DT_بوندل_CSS_NO_فيرسيون": "itables.javascript.UNPKG_DT_BUNDLE_CSS_NO_VERSION",
    "يتابليس_جافاسكريبت_UNPKG_DT_بوندل_URL_NO_فيرسيون": "itables.javascript.UNPKG_DT_BUNDLE_URL_NO_VERSION",
    "يتابليس_جافاسكريبت_جوجل_COLAB": "itables.javascript.GOOGLE_COLAB",
    "يتابليس_وتيلس_UNPKG_DT_بوندل_CSS": "itables.utils.UNPKG_DT_BUNDLE_CSS",
    "يتابليس_وتيلس_UNPKG_DT_بوندل_CSS_NO_فيرسيون": "itables.utils.UNPKG_DT_BUNDLE_CSS_NO_VERSION",
    "يتابليس_وتيلس_UNPKG_DT_بوندل_URL": "itables.utils.UNPKG_DT_BUNDLE_URL",
    "يتابليس_وتيلس_UNPKG_DT_بوندل_URL_NO_فيرسيون": "itables.utils.UNPKG_DT_BUNDLE_URL_NO_VERSION",
}

IMPORT_MODULES = ['itables', 'itables.config', 'itables.datatables_format', 'itables.downsample', 'itables.javascript', 'itables.sample_dfs', 'itables.sample_pandas_dfs', 'itables.sample_polars_dfs', 'itables.shiny', 'itables.show_config', 'itables.streamlit', 'itables.typing', 'itables.utils', 'itables.widget']
IMPORT_CHECK = r"(?<![\w.])(?:itables)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ITABLES_HELP = [
    "# itables - مكتبة itables للغة APL",
]

_ITABLES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _itables_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ITABLES_CONSTS:
        return ITABLES_CONSTS[word]
    if word in ITABLES_FUNCS:
        return ITABLES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ITABLES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ITABLES_TOKEN.sub(_itables_replace, text)
