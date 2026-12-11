"""مولّد تلقائياً — مكتبة aws_stuff_doer لـ APL.

مكتبة aws_stuff_doer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aws_stuff_doer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AWS_STUFF_DOER_FUNCS = {
    "اوس_ستوف_دوير_كمد_إعداد_AWS_إعداد_ماناجير": "aws_stuff_doer.cmd.config.AWSConfigManager",
    "اوس_ستوف_دوير_كمد_إعداد_AWS_إعداد_ماناجير_افتح_إعداد_ملف": "aws_stuff_doer.cmd.config.AWSConfigManager.open_config_file",
    "اوس_ستوف_دوير_كمد_إعداد_AWS_إعداد_ماناجير_فمت": "aws_stuff_doer.cmd.config.AWSConfigManager.fmt",
    "اوس_ستوف_دوير_كمد_إعداد_AWS_إعداد_ماناجير_كونفيجور_سو": "aws_stuff_doer.cmd.config.AWSConfigManager.configure_sso",
    "اوس_ستوف_دوير_كمد_إعداد_AWS_إعداد_ماناجير_كونفيجور_سيسيون": "aws_stuff_doer.cmd.config.AWSConfigManager.configure_session",
    "اوس_ستوف_دوير_كمد_اوس_اوث_AWS_اوثينتيكاتور": "aws_stuff_doer.cmd.aws_auth.AWSAuthenticator",
    "اوس_ستوف_دوير_كمد_اوس_اوث_AWS_اوثينتيكاتور_افتح_اوس_اكاونت_كونسول": "aws_stuff_doer.cmd.aws_auth.AWSAuthenticator.open_aws_account_console",
    "اوس_ستوف_دوير_كمد_اوس_اوث_AWS_اوثينتيكاتور_افتح_اوس_سو_كونسول": "aws_stuff_doer.cmd.aws_auth.AWSAuthenticator.open_aws_sso_console",
    "اوس_ستوف_دوير_كمد_اوس_اوث_AWS_اوثينتيكاتور_افتح_اوس_سيرفيك_كونسول": "aws_stuff_doer.cmd.aws_auth.AWSAuthenticator.open_aws_service_console",
    "اوس_ستوف_دوير_كمد_اوس_اوث_AWS_اوثينتيكاتور_اوثينتيكات_سو": "aws_stuff_doer.cmd.aws_auth.AWSAuthenticator.authenticate_sso",
    "اوس_ستوف_دوير_كمد_اوس_اوث_AWS_اوثينتيكاتور_جلب_اكاونت_ورل_فروم_بروفيل": "aws_stuff_doer.cmd.aws_auth.AWSAuthenticator.get_account_url_from_profile",
    "اوس_ستوف_دوير_كمد_اوس_اوث_AWS_اوثينتيكاتور_جلب_سو_ورل_فروم_بروفيل": "aws_stuff_doer.cmd.aws_auth.AWSAuthenticator.get_sso_url_from_profile",
    "اوس_ستوف_دوير_كمد_اوس_اوث_AWS_اوثينتيكاتور_جلب_فاليد_سيرفيك_اسم": "aws_stuff_doer.cmd.aws_auth.AWSAuthenticator.get_valid_service_name",
    "اوس_ستوف_دوير_كمد_اوس_اوث_AWS_اوثينتيكاتور_سو_كريدينتيالس_يكسيست": "aws_stuff_doer.cmd.aws_auth.AWSAuthenticator.sso_credentials_exist",
    "اوس_ستوف_دوير_كمد_اوس_اوث_AWS_اوثينتيكاتور_قائمة_بروفيليس": "aws_stuff_doer.cmd.aws_auth.AWSAuthenticator.list_profiles",
    "اوس_ستوف_دوير_كمد_اوس_اوث_AWS_اوثينتيكاتور_يكسبورت_تيمبوراري_اوس_كريدينتيالس": "aws_stuff_doer.cmd.aws_auth.AWSAuthenticator.export_temporary_aws_credentials",
    "اوس_ستوف_دوير_كمد_اوس_اوث_AWS_اوثينتيكاتور_ينستال_اوس_كلي_ف_2": "aws_stuff_doer.cmd.aws_auth.AWSAuthenticator.install_aws_cli_v2",
    "اوس_ستوف_دوير_كمد_س_3_ستوف_س_3_ستوف_S_3_اب": "aws_stuff_doer.cmd.s3stuff.s3stuff.S3App",
    "اوس_ستوف_دوير_كمد_س_3_ستوف_س_3_ستوف_S_3_اب_احذف_بوكيت": "aws_stuff_doer.cmd.s3stuff.s3stuff.S3App.delete_bucket",
    "اوس_ستوف_دوير_كمد_س_3_ستوف_س_3_ستوف_S_3_اب_اكتيون_احذف_بوكيت": "aws_stuff_doer.cmd.s3stuff.s3stuff.S3App.action_delete_bucket",
    "اوس_ستوف_دوير_كمد_س_3_ستوف_س_3_ستوف_S_3_اب_اكتيون_سيليكت_كورسور": "aws_stuff_doer.cmd.s3stuff.s3stuff.S3App.action_select_cursor",
    "اوس_ستوف_دوير_كمد_س_3_ستوف_س_3_ستوف_S_3_اب_عند_ماونت": "aws_stuff_doer.cmd.s3stuff.s3stuff.S3App.on_mount",
    "اوس_ستوف_دوير_كمد_س_3_ستوف_س_3_ستوف_S_3_اب_عند_ينبوت_سوبميتيد": "aws_stuff_doer.cmd.s3stuff.s3stuff.S3App.on_input_submitted",
    "اوس_ستوف_دوير_كمد_س_3_ستوف_س_3_ستوف_S_3_اب_قائمة_بوكيتس": "aws_stuff_doer.cmd.s3stuff.s3stuff.S3App.list_buckets",
    "اوس_ستوف_دوير_كمد_س_3_ستوف_س_3_ستوف_S_3_اب_قائمة_وبجيكتس": "aws_stuff_doer.cmd.s3stuff.s3stuff.S3App.list_objects",
    "اوس_ستوف_دوير_كمد_س_3_ستوف_س_3_ستوف_S_3_اب_كومبوس": "aws_stuff_doer.cmd.s3stuff.s3stuff.S3App.compose",
    "اوس_ستوف_دوير_كمد_س_3_ستوف_س_3_ستوف_S_3_اب_يمبتي_بوكيت": "aws_stuff_doer.cmd.s3stuff.s3stuff.S3App.empty_bucket",
    "اوس_ستوف_دوير_كمد_س_3_ستوف_س_3_ستوف_ريتش_لوجير": "aws_stuff_doer.cmd.s3stuff.s3stuff.RichLogger",
    "اوس_ستوف_دوير_كمد_س_3_ستوف_س_3_ستوف_ريتش_لوجير_خطأ": "aws_stuff_doer.cmd.s3stuff.s3stuff.RichLogger.error",
    "اوس_ستوف_دوير_كمد_س_3_ستوف_س_3_ستوف_ريتش_لوجير_معلومات": "aws_stuff_doer.cmd.s3stuff.s3stuff.RichLogger.info",
    "اوس_ستوف_دوير_كمد_س_3_ستوف_س_3_ستوف_ريتش_لوجير_وارنينج": "aws_stuff_doer.cmd.s3stuff.s3stuff.RichLogger.warning",
    "اوس_ستوف_دوير_مين_اوثينتيكات": "aws_stuff_doer.main.authenticate",
    "اوس_ستوف_دوير_مين_جلب_فيرسيون": "aws_stuff_doer.main.get_version",
    "اوس_ستوف_دوير_مين_س_3_وبيراتيونس": "aws_stuff_doer.main.s3_operations",
    "اوس_ستوف_دوير_مين_سيتوب_تسجيل": "aws_stuff_doer.main.setup_logging",
    "اوس_ستوف_دوير_مين_قائمة_بروفيليس": "aws_stuff_doer.main.list_profiles",
    "اوس_ستوف_دوير_مين_قائمة_سيرفيسيس": "aws_stuff_doer.main.list_services",
    "اوس_ستوف_دوير_مين_كونفيجور": "aws_stuff_doer.main.configure",
    "اوس_ستوف_دوير_مين_مين": "aws_stuff_doer.main.main",
}

AWS_STUFF_DOER_CONSTS = {
    "اوس_ستوف_دوير_كمد_س_3_ستوف_س_3_ستوف_S_3_اب_CSS_PATH": "aws_stuff_doer.cmd.s3stuff.s3stuff.S3App.CSS_PATH",
}

IMPORT_MODULES = ['aws_stuff_doer', 'aws_stuff_doer.cmd.aws_auth', 'aws_stuff_doer.cmd.config', 'aws_stuff_doer.cmd.s3stuff.s3stuff', 'aws_stuff_doer.main']
IMPORT_CHECK = r"(?<![\w.])(?:aws_stuff_doer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AWS_STUFF_DOER_HELP = [
    "# aws_stuff_doer - مكتبة aws_stuff_doer للغة APL",
]

_AWS_STUFF_DOER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aws_stuff_doer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AWS_STUFF_DOER_CONSTS:
        return AWS_STUFF_DOER_CONSTS[word]
    if word in AWS_STUFF_DOER_FUNCS:
        return AWS_STUFF_DOER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AWS_STUFF_DOER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AWS_STUFF_DOER_TOKEN.sub(_aws_stuff_doer_replace, text)
