"""مولّد تلقائياً — مكتبة visa لـ APL.

مكتبة visa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية visa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VISA_FUNCS = {
    "مكتبة_ابي_ريكويستور_API_ريكويستور": "visa.api_requestor.APIRequestor",
    "مكتبة_ابي_ريكويستور_API_ريكويستور_ريكويست": "visa.api_requestor.APIRequestor.request",
    "مكتبة_ابي_ريكويستور_API_ريكويستور_ريكويست_راو": "visa.api_requestor.APIRequestor.request_raw",
    "مكتبة_ابي_ريكويستور_API_ريكويستور_ريكويست_هيديرس": "visa.api_requestor.APIRequestor.request_headers",
    "مكتبة_ابي_ريكويستور_API_ريكويستور_سبيسيفيك_ابي_خطأ": "visa.api_requestor.APIRequestor.specific_api_error",
    "مكتبة_ابي_ريكويستور_API_ريكويستور_سبيسيفيك_وث_خطأ": "visa.api_requestor.APIRequestor.specific_oauth_error",
    "مكتبة_ابي_ريكويستور_API_ريكويستور_فورمات_اب_معلومات": "visa.api_requestor.APIRequestor.format_app_info",
    "مكتبة_ابي_ريكويستور_API_ريكويستور_هاندل_خطأ_ريسبونس": "visa.api_requestor.APIRequestor.handle_error_response",
    "مكتبة_ابي_ريكويستور_API_ريكويستور_ينتيربريت_ريسبونس": "visa.api_requestor.APIRequestor.interpret_response",
    "مكتبة_خطأ_API_خطأ": "visa.error.APIError",
    "مكتبة_خطأ_API_كونيكتيون_خطأ": "visa.error.APIConnectionError",
    "مكتبة_خطأ_VISA_خطأ": "visa.error.VISAError",
    "مكتبة_خطأ_VISA_خطأ_ويث_بارام_كود": "visa.error.VISAErrorWithParamCode",
    "مكتبة_خطأ_اوثينتيكاتيون_خطأ": "visa.error.AuthenticationError",
    "مكتبة_خطأ_بيرميسيون_خطأ": "visa.error.PermissionError",
    "مكتبة_خطأ_سيجناتور_فيريفيكاتيون_خطأ": "visa.error.SignatureVerificationError",
    "مكتبة_خطأ_كارد_خطأ": "visa.error.CardError",
    "مكتبة_خطأ_معدل_حد_خطأ": "visa.error.RateLimitError",
    "مكتبة_خطأ_يديمبوتينسي_خطأ": "visa.error.IdempotencyError",
    "مكتبة_خطأ_ينفاليد_ريكويست_خطأ": "visa.error.InvalidRequestError",
    "مكتبة_ريكويست_ميتريكس_ريكويست_ميتريكس": "visa.request_metrics.RequestMetrics",
    "مكتبة_ريكويست_ميتريكس_ريكويست_ميتريكس_بيلود": "visa.request_metrics.RequestMetrics.payload",
    "مكتبة_سيكس_أضف_موف": "visa.six.add_move",
    "مكتبة_سيكس_أضف_ميتاكلاس": "visa.six.add_metaclass",
    "مكتبة_سيكس_إنشاء_ونباوند_ميثود": "visa.six.create_unbound_method",
    "مكتبة_سيكس_احذف_موف": "visa.six.remove_move",
    "مكتبة_سيكس_اسيرت_ريجيكس": "visa.six.assertRegex",
    "مكتبة_سيكس_اسيرت_ريسيس_ريجيكس": "visa.six.assertRaisesRegex",
    "مكتبة_سيكس_اسيرت_عدد_يكوال": "visa.six.assertCountEqual",
    "مكتبة_سيكس_ب": "visa.six.b",
    "مكتبة_سيكس_بيثون_2_ونيكود_كومباتيبل": "visa.six.python_2_unicode_compatible",
    "مكتبة_سيكس_جلب_ونباوند_فونكتيون": "visa.six.get_unbound_function",
    "مكتبة_سيكس_ريريس": "visa.six.reraise",
    "مكتبة_سيكس_ريس_فروم": "visa.six.raise_from",
    "مكتبة_سيكس_مودول_سيكس_موفيس_ورليب": "visa.six.Module_six_moves_urllib",
    "مكتبة_سيكس_مودول_سيكس_موفيس_ورليب_بارس": "visa.six.Module_six_moves_urllib_parse",
    "مكتبة_سيكس_مودول_سيكس_موفيس_ورليب_خطأ": "visa.six.Module_six_moves_urllib_error",
    "مكتبة_سيكس_مودول_سيكس_موفيس_ورليب_روبوتبارسير": "visa.six.Module_six_moves_urllib_robotparser",
    "مكتبة_سيكس_مودول_سيكس_موفيس_ورليب_ريسبونس": "visa.six.Module_six_moves_urllib_response",
    "مكتبة_سيكس_مودول_سيكس_موفيس_ورليب_ريكويست": "visa.six.Module_six_moves_urllib_request",
    "مكتبة_سيكس_موفيد_اتريبوت": "visa.six.MovedAttribute",
    "مكتبة_سيكس_موفيد_مودول": "visa.six.MovedModule",
    "مكتبة_سيكس_و": "visa.six.u",
    "مكتبة_سيكس_ويث_ميتاكلاس": "visa.six.with_metaclass",
    "مكتبة_سيكس_يتيرفالويس": "visa.six.itervalues",
    "مكتبة_سيكس_يتيركيس": "visa.six.iterkeys",
    "مكتبة_سيكس_يتيرليستس": "visa.six.iterlists",
    "مكتبة_سيكس_يتيريتيمس": "visa.six.iteritems",
    "مكتبة_ضبط_اب_معلومات": "visa.set_app_info",
    "مكتبة_فيسا_ريسبونس_VISA_ريسبونس": "visa.visa_response.VISAResponse",
    "مكتبة_مولتيبارت_بيانات_جينيراتور_مولتيبارت_بيانات_جينيراتور": "visa.multipart_data_generator.MultipartDataGenerator",
    "مكتبة_مولتيبارت_بيانات_جينيراتور_مولتيبارت_بيانات_جينيراتور_أضف_بارامس": "visa.multipart_data_generator.MultipartDataGenerator.add_params",
    "مكتبة_مولتيبارت_بيانات_جينيراتور_مولتيبارت_بيانات_جينيراتور_بارام_هيدير": "visa.multipart_data_generator.MultipartDataGenerator.param_header",
    "مكتبة_مولتيبارت_بيانات_جينيراتور_مولتيبارت_بيانات_جينيراتور_جلب_بوست_بيانات": "visa.multipart_data_generator.MultipartDataGenerator.get_post_data",
    "مكتبة_هتب_كلينت_HTTP_كلينت": "visa.http_client.HTTPClient",
    "مكتبة_هتب_كلينت_HTTP_كلينت_أغلق": "visa.http_client.HTTPClient.close",
    "مكتبة_هتب_كلينت_HTTP_كلينت_ريكويست": "visa.http_client.HTTPClient.request",
    "مكتبة_هتب_كلينت_HTTP_كلينت_ريكويست_ويث_ريتريس": "visa.http_client.HTTPClient.request_with_retries",
    "مكتبة_هتب_كلينت_بيكورل_كلينت": "visa.http_client.PycurlClient",
    "مكتبة_هتب_كلينت_بيكورل_كلينت_أغلق": "visa.http_client.PycurlClient.close",
    "مكتبة_هتب_كلينت_بيكورل_كلينت_بارس_هيديرس": "visa.http_client.PycurlClient.parse_headers",
    "مكتبة_هتب_كلينت_بيكورل_كلينت_ريكويست": "visa.http_client.PycurlClient.request",
    "مكتبة_هتب_كلينت_جديد_افتراضي_هتب_كلينت": "visa.http_client.new_default_http_client",
    "مكتبة_هتب_كلينت_ريكويستس_كلينت": "visa.http_client.RequestsClient",
    "مكتبة_هتب_كلينت_ريكويستس_كلينت_أغلق": "visa.http_client.RequestsClient.close",
    "مكتبة_هتب_كلينت_ريكويستس_كلينت_ريكويست": "visa.http_client.RequestsClient.request",
    "مكتبة_هتب_كلينت_ورل_فيتش_كلينت": "visa.http_client.UrlFetchClient",
    "مكتبة_هتب_كلينت_ورل_فيتش_كلينت_أغلق": "visa.http_client.UrlFetchClient.close",
    "مكتبة_هتب_كلينت_ورل_فيتش_كلينت_ريكويست": "visa.http_client.UrlFetchClient.request",
    "مكتبة_هتب_كلينت_ورليب_2_كلينت": "visa.http_client.Urllib2Client",
    "مكتبة_هتب_كلينت_ورليب_2_كلينت_أغلق": "visa.http_client.Urllib2Client.close",
    "مكتبة_هتب_كلينت_ورليب_2_كلينت_ريكويست": "visa.http_client.Urllib2Client.request",
    "مكتبة_وتيل_بوبولات_هيديرس": "visa.util.populate_headers",
    "مكتبة_وتيل_داشبورد_لينك": "visa.util.dashboard_link",
    "مكتبة_وتيل_سجل_ديبوج": "visa.util.log_debug",
    "مكتبة_وتيل_سجل_معلومات": "visa.util.log_info",
    "مكتبة_وتيل_سيكور_كومبار": "visa.util.secure_compare",
    "مكتبة_وتيل_لوجفمت": "visa.util.logfmt",
    "مكتبة_وتيل_هل_ابينجين_ديف": "visa.util.is_appengine_dev",
    "مكتبة_وتيل_وتف_8": "visa.util.utf8",
    "مكتبة_وث_O_اوث": "visa.oauth.OAuth",
    "مكتبة_وث_O_اوث_اوثوريز_ورل": "visa.oauth.OAuth.authorize_url",
    "مكتبة_وث_O_اوث_توكين": "visa.oauth.OAuth.token",
    "مكتبة_وث_O_اوث_ديوثوريز": "visa.oauth.OAuth.deauthorize",
    "مكتبة_وث_خطأ_O_اوث_خطأ": "visa.oauth_error.OAuthError",
    "مكتبة_وث_خطأ_ونسوبورتيد_جرانت_نوع_خطأ": "visa.oauth_error.UnsupportedGrantTypeError",
    "مكتبة_وث_خطأ_ونسوبورتيد_ريسبونس_نوع_خطأ": "visa.oauth_error.UnsupportedResponseTypeError",
    "مكتبة_وث_خطأ_ينفاليد_جرانت_خطأ": "visa.oauth_error.InvalidGrantError",
    "مكتبة_وث_خطأ_ينفاليد_ريكويست_خطأ": "visa.oauth_error.InvalidRequestError",
    "مكتبة_وث_خطأ_ينفاليد_سكوب_خطأ": "visa.oauth_error.InvalidScopeError",
    "مكتبة_وث_خطأ_ينفاليد_كلينت_خطأ": "visa.oauth_error.InvalidClientError",
}

VISA_CONSTS = {
    "مكتبة_سيكس_PY2": "visa.six.PY2",
    "مكتبة_سيكس_PY3": "visa.six.PY3",
    "مكتبة_سيكس_PY34": "visa.six.PY34",
    "مكتبة_سيكس_أقصى_حجم": "visa.six.MAXSIZE",
    "مكتبة_فيرسيون_فيرسيون": "visa.version.VERSION",
    "مكتبة_هتب_كلينت_HTTP_كلينت_MAX_DELAY": "visa.http_client.HTTPClient.MAX_DELAY",
    "مكتبة_هتب_كلينت_HTTP_كلينت_ينيتيال_DELAY": "visa.http_client.HTTPClient.INITIAL_DELAY",
}

IMPORT_MODULES = ['visa', 'visa.api_requestor', 'visa.error', 'visa.http_client', 'visa.multipart_data_generator', 'visa.oauth', 'visa.oauth_error', 'visa.request_metrics', 'visa.six', 'visa.util', 'visa.version', 'visa.visa_response']
IMPORT_CHECK = r"(?<![\w.])(?:visa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VISA_HELP = [
    "# visa - مكتبة visa للغة APL",
]

_VISA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _visa_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VISA_CONSTS:
        return VISA_CONSTS[word]
    if word in VISA_FUNCS:
        return VISA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VISA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VISA_TOKEN.sub(_visa_replace, text)
