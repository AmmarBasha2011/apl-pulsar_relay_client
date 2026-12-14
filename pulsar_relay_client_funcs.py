"""مولّد تلقائياً — مكتبة pulsar_relay_client لـ APL.

مكتبة pulsar_relay_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pulsar_relay_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PULSAR_RELAY_CLIENT_FUNCS = {
    "بولسار_ريلي_كلينت_اوث_باسورد_اوثينتيكاتور": "pulsar_relay_client.auth.PasswordAuthenticator",
    "بولسار_ريلي_كلينت_اوث_باسورد_اوثينتيكاتور_اوثينتيكات": "pulsar_relay_client.auth.PasswordAuthenticator.authenticate",
    "بولسار_ريلي_كلينت_اوث_بويلد_اوث_ماناجير": "pulsar_relay_client.auth.build_auth_manager",
    "بولسار_ريلي_كلينت_اوث_ريفريش_توكين_اوثينتيكاتور": "pulsar_relay_client.auth.RefreshTokenAuthenticator",
    "بولسار_ريلي_كلينت_اوث_ريفريش_توكين_اوثينتيكاتور_اوثينتيكات": "pulsar_relay_client.auth.RefreshTokenAuthenticator.authenticate",
    "بولسار_ريلي_كلينت_اوث_ريلي_اوث_خطأ": "pulsar_relay_client.auth.RelayAuthError",
    "بولسار_ريلي_كلينت_اوث_ريلي_اوث_ماناجير": "pulsar_relay_client.auth.RelayAuthManager",
    "بولسار_ريلي_كلينت_اوث_ريلي_اوث_ماناجير_جلب_توكين": "pulsar_relay_client.auth.RelayAuthManager.get_token",
    "بولسار_ريلي_كلينت_اوث_ريلي_اوث_ماناجير_ينفاليدات": "pulsar_relay_client.auth.RelayAuthManager.invalidate",
    "بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت": "pulsar_relay_client.transport.RelayTransport",
    "بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_أغلق": "pulsar_relay_client.transport.RelayTransport.close",
    "بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_امسح_تراكيد_ميساج_يدس": "pulsar_relay_client.transport.RelayTransport.clear_tracked_message_ids",
    "بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_بوست_بولك_ميساجيس": "pulsar_relay_client.transport.RelayTransport.post_bulk_messages",
    "بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_بوست_ميساج": "pulsar_relay_client.transport.RelayTransport.post_message",
    "بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_جلب_آخر_ميساج_يد": "pulsar_relay_client.transport.RelayTransport.get_last_message_id",
    "بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_جلب_كل_تراكيد_ميساج_يدس": "pulsar_relay_client.transport.RelayTransport.get_all_tracked_message_ids",
    "بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_خطأ": "pulsar_relay_client.transport.RelayTransportError",
    "بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_ضبط_آخر_ميساج_يد": "pulsar_relay_client.transport.RelayTransport.set_last_message_id",
    "بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_لونج_بول": "pulsar_relay_client.transport.RelayTransport.long_poll",
    "بولسار_ريلي_كلينت_توبيكس_افتراضي_ريلي_كلينت_فاكتوري": "pulsar_relay_client.topics.default_relay_client_factory",
    "بولسار_ريلي_كلينت_توبيكس_توبيك_ونيرشيب_كونفليكت_خطأ": "pulsar_relay_client.topics.TopicOwnershipConflictError",
    "بولسار_ريلي_كلينت_توبيكس_ريفريش_توكين_ريجيكتيد_خطأ": "pulsar_relay_client.topics.RefreshTokenRejectedError",
    "بولسار_ريلي_كلينت_توبيكس_ريلي_كلينت": "pulsar_relay_client.topics.RelayClient",
    "بولسار_ريلي_كلينت_توبيكس_ريلي_كلينت_إنشاء_ور_فيريفي_توبيك": "pulsar_relay_client.topics.RelayClient.create_or_verify_topic",
    "بولسار_ريلي_كلينت_توبيكس_ريلي_كلينت_خطأ": "pulsar_relay_client.topics.RelayClientError",
    "بولسار_ريلي_كلينت_توبيكس_ريلي_كلينت_فيتش_ميساجيس": "pulsar_relay_client.topics.RelayClient.fetch_messages",
    "بولسار_ريلي_كلينت_توبيكس_ريلي_كلينت_وهومي": "pulsar_relay_client.topics.RelayClient.whoami",
    "بولسار_ريلي_كلينت_توبيكس_ريلي_كلينت_يكستشانج_ريفريش_توكين": "pulsar_relay_client.topics.RelayClient.exchange_refresh_token",
    "بولسار_ريلي_كلينت_توبيكس_هتب_ريلي_كلينت": "pulsar_relay_client.topics.HttpRelayClient",
    "بولسار_ريلي_كلينت_توبيكس_هتب_ريلي_كلينت_إنشاء_ور_فيريفي_توبيك": "pulsar_relay_client.topics.HttpRelayClient.create_or_verify_topic",
    "بولسار_ريلي_كلينت_توبيكس_هتب_ريلي_كلينت_فيتش_ميساجيس": "pulsar_relay_client.topics.HttpRelayClient.fetch_messages",
    "بولسار_ريلي_كلينت_توبيكس_هتب_ريلي_كلينت_وهومي": "pulsar_relay_client.topics.HttpRelayClient.whoami",
    "بولسار_ريلي_كلينت_توبيكس_هتب_ريلي_كلينت_يكستشانج_ريفريش_توكين": "pulsar_relay_client.topics.HttpRelayClient.exchange_refresh_token",
    "بولسار_ريلي_كلينت_ديفيك_فلو_ديفيك_فلو_خطأ": "pulsar_relay_client.device_flow.DeviceFlowError",
    "بولسار_ريلي_كلينت_ديفيك_فلو_ريلي_ديفيك_فلو_اوثينتيكاتور": "pulsar_relay_client.device_flow.RelayDeviceFlowAuthenticator",
    "بولسار_ريلي_كلينت_ديفيك_فلو_ريلي_ديفيك_فلو_اوثينتيكاتور_شغّل": "pulsar_relay_client.device_flow.RelayDeviceFlowAuthenticator.run",
    "بولسار_ريلي_كلينت_كريدينتيالس_كريدينتيالس_ستور": "pulsar_relay_client.credentials.CredentialsStore",
    "بولسار_ريلي_كلينت_كريدينتيالس_كريدينتيالس_ستور_حمّل": "pulsar_relay_client.credentials.CredentialsStore.load",
    "بولسار_ريلي_كلينت_كريدينتيالس_كريدينتيالس_ستور_ساف": "pulsar_relay_client.credentials.CredentialsStore.save",
    "بولسار_ريلي_كلينت_كريدينتيالس_كريدينتيالس_ستور_يكسيستس": "pulsar_relay_client.credentials.CredentialsStore.exists",
    "بولسار_ريلي_كلينت_كريدينتيالس_كريدينتيالس_ملف": "pulsar_relay_client.credentials.CredentialsFile",
    "بولسار_ريلي_كلينت_كريدينتيالس_كريدينتيالس_ملف_حمّل": "pulsar_relay_client.credentials.CredentialsFile.load",
    "بولسار_ريلي_كلينت_كريدينتيالس_كريدينتيالس_ملف_ساف": "pulsar_relay_client.credentials.CredentialsFile.save",
    "بولسار_ريلي_كلينت_كريدينتيالس_كريدينتيالس_ملف_يكسيستس": "pulsar_relay_client.credentials.CredentialsFile.exists",
    "بولسار_ريلي_كلينت_كريدينتيالس_وتكنو_يسو": "pulsar_relay_client.credentials.utcnow_iso",
    "بولسار_ريلي_كلينت_كريدينتيالس_ين_ميموري_كريدينتيالس_ستور": "pulsar_relay_client.credentials.InMemoryCredentialsStore",
    "بولسار_ريلي_كلينت_كريدينتيالس_ين_ميموري_كريدينتيالس_ستور_حمّل": "pulsar_relay_client.credentials.InMemoryCredentialsStore.load",
    "بولسار_ريلي_كلينت_كريدينتيالس_ين_ميموري_كريدينتيالس_ستور_ساف": "pulsar_relay_client.credentials.InMemoryCredentialsStore.save",
    "بولسار_ريلي_كلينت_كريدينتيالس_ين_ميموري_كريدينتيالس_ستور_يكسيستس": "pulsar_relay_client.credentials.InMemoryCredentialsStore.exists",
}

PULSAR_RELAY_CLIENT_CONSTS = {
    "بولسار_ريلي_كلينت_كريدينتيالس_SAFE_MODE": "pulsar_relay_client.credentials.SAFE_MODE",
}

IMPORT_MODULES = ['pulsar_relay_client', 'pulsar_relay_client.auth', 'pulsar_relay_client.credentials', 'pulsar_relay_client.device_flow', 'pulsar_relay_client.topics', 'pulsar_relay_client.transport']
IMPORT_CHECK = r"(?<![\w.])(?:pulsar_relay_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PULSAR_RELAY_CLIENT_HELP = [
    "# pulsar_relay_client - مكتبة pulsar_relay_client للغة APL",
]

_PULSAR_RELAY_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pulsar_relay_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PULSAR_RELAY_CLIENT_CONSTS:
        return PULSAR_RELAY_CLIENT_CONSTS[word]
    if word in PULSAR_RELAY_CLIENT_FUNCS:
        return PULSAR_RELAY_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PULSAR_RELAY_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PULSAR_RELAY_CLIENT_TOKEN.sub(_pulsar_relay_client_replace, text)
