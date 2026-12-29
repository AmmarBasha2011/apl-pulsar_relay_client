Last updated: 2026-12-14

# مكتبة pulsar_relay_client للغة APL

مكتبة pulsar_relay_client للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pulsar_relay_client`.

## التثبيت

```
عمار مكتبة تحميل pulsar_relay_client
```

أو من داخل مشروعك:

```apl
استورد pulsar_relay_client
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pulsar_relay_client`، فلازم تكون متسطبة:

```
pip install pulsar-relay-client
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 49، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بولسار_ريلي_كلينت_اوث_باسورد_اوثينتيكاتور` | `pulsar_relay_client.auth.PasswordAuthenticator` | دالة |
| `بولسار_ريلي_كلينت_اوث_باسورد_اوثينتيكاتور_اوثينتيكات` | `pulsar_relay_client.auth.PasswordAuthenticator.authenticate` | دالة |
| `بولسار_ريلي_كلينت_اوث_بويلد_اوث_ماناجير` | `pulsar_relay_client.auth.build_auth_manager` | دالة |
| `بولسار_ريلي_كلينت_اوث_ريفريش_توكين_اوثينتيكاتور` | `pulsar_relay_client.auth.RefreshTokenAuthenticator` | دالة |
| `بولسار_ريلي_كلينت_اوث_ريفريش_توكين_اوثينتيكاتور_اوثينتيكات` | `pulsar_relay_client.auth.RefreshTokenAuthenticator.authenticate` | دالة |
| `بولسار_ريلي_كلينت_اوث_ريلي_اوث_خطأ` | `pulsar_relay_client.auth.RelayAuthError` | دالة |
| `بولسار_ريلي_كلينت_اوث_ريلي_اوث_ماناجير` | `pulsar_relay_client.auth.RelayAuthManager` | دالة |
| `بولسار_ريلي_كلينت_اوث_ريلي_اوث_ماناجير_جلب_توكين` | `pulsar_relay_client.auth.RelayAuthManager.get_token` | دالة |
| `بولسار_ريلي_كلينت_اوث_ريلي_اوث_ماناجير_ينفاليدات` | `pulsar_relay_client.auth.RelayAuthManager.invalidate` | دالة |
| `بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت` | `pulsar_relay_client.transport.RelayTransport` | دالة |
| `بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_أغلق` | `pulsar_relay_client.transport.RelayTransport.close` | دالة |
| `بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_امسح_تراكيد_ميساج_يدس` | `pulsar_relay_client.transport.RelayTransport.clear_tracked_message_ids` | دالة |
| `بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_بوست_بولك_ميساجيس` | `pulsar_relay_client.transport.RelayTransport.post_bulk_messages` | دالة |
| `بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_بوست_ميساج` | `pulsar_relay_client.transport.RelayTransport.post_message` | دالة |
| `بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_جلب_آخر_ميساج_يد` | `pulsar_relay_client.transport.RelayTransport.get_last_message_id` | دالة |
| `بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_جلب_كل_تراكيد_ميساج_يدس` | `pulsar_relay_client.transport.RelayTransport.get_all_tracked_message_ids` | دالة |
| `بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_خطأ` | `pulsar_relay_client.transport.RelayTransportError` | دالة |
| `بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_ضبط_آخر_ميساج_يد` | `pulsar_relay_client.transport.RelayTransport.set_last_message_id` | دالة |
| `بولسار_ريلي_كلينت_ترانسبورت_ريلي_ترانسبورت_لونج_بول` | `pulsar_relay_client.transport.RelayTransport.long_poll` | دالة |
| `بولسار_ريلي_كلينت_توبيكس_افتراضي_ريلي_كلينت_فاكتوري` | `pulsar_relay_client.topics.default_relay_client_factory` | دالة |
| `بولسار_ريلي_كلينت_توبيكس_توبيك_ونيرشيب_كونفليكت_خطأ` | `pulsar_relay_client.topics.TopicOwnershipConflictError` | دالة |
| `بولسار_ريلي_كلينت_توبيكس_ريفريش_توكين_ريجيكتيد_خطأ` | `pulsar_relay_client.topics.RefreshTokenRejectedError` | دالة |
| `بولسار_ريلي_كلينت_توبيكس_ريلي_كلينت` | `pulsar_relay_client.topics.RelayClient` | دالة |
| `بولسار_ريلي_كلينت_توبيكس_ريلي_كلينت_إنشاء_ور_فيريفي_توبيك` | `pulsar_relay_client.topics.RelayClient.create_or_verify_topic` | دالة |
| `بولسار_ريلي_كلينت_توبيكس_ريلي_كلينت_خطأ` | `pulsar_relay_client.topics.RelayClientError` | دالة |
| `بولسار_ريلي_كلينت_توبيكس_ريلي_كلينت_فيتش_ميساجيس` | `pulsar_relay_client.topics.RelayClient.fetch_messages` | دالة |
| `بولسار_ريلي_كلينت_توبيكس_ريلي_كلينت_وهومي` | `pulsar_relay_client.topics.RelayClient.whoami` | دالة |
| `بولسار_ريلي_كلينت_توبيكس_ريلي_كلينت_يكستشانج_ريفريش_توكين` | `pulsar_relay_client.topics.RelayClient.exchange_refresh_token` | دالة |
| `بولسار_ريلي_كلينت_توبيكس_هتب_ريلي_كلينت` | `pulsar_relay_client.topics.HttpRelayClient` | دالة |
| `بولسار_ريلي_كلينت_توبيكس_هتب_ريلي_كلينت_إنشاء_ور_فيريفي_توبيك` | `pulsar_relay_client.topics.HttpRelayClient.create_or_verify_topic` | دالة |
| `بولسار_ريلي_كلينت_توبيكس_هتب_ريلي_كلينت_فيتش_ميساجيس` | `pulsar_relay_client.topics.HttpRelayClient.fetch_messages` | دالة |
| `بولسار_ريلي_كلينت_توبيكس_هتب_ريلي_كلينت_وهومي` | `pulsar_relay_client.topics.HttpRelayClient.whoami` | دالة |
| `بولسار_ريلي_كلينت_توبيكس_هتب_ريلي_كلينت_يكستشانج_ريفريش_توكين` | `pulsar_relay_client.topics.HttpRelayClient.exchange_refresh_token` | دالة |
| `بولسار_ريلي_كلينت_ديفيك_فلو_ديفيك_فلو_خطأ` | `pulsar_relay_client.device_flow.DeviceFlowError` | دالة |
| `بولسار_ريلي_كلينت_ديفيك_فلو_ريلي_ديفيك_فلو_اوثينتيكاتور` | `pulsar_relay_client.device_flow.RelayDeviceFlowAuthenticator` | دالة |
| `بولسار_ريلي_كلينت_ديفيك_فلو_ريلي_ديفيك_فلو_اوثينتيكاتور_شغّل` | `pulsar_relay_client.device_flow.RelayDeviceFlowAuthenticator.run` | دالة |
| `بولسار_ريلي_كلينت_كريدينتيالس_كريدينتيالس_ستور` | `pulsar_relay_client.credentials.CredentialsStore` | دالة |
| `بولسار_ريلي_كلينت_كريدينتيالس_كريدينتيالس_ستور_حمّل` | `pulsar_relay_client.credentials.CredentialsStore.load` | دالة |
| `بولسار_ريلي_كلينت_كريدينتيالس_كريدينتيالس_ستور_ساف` | `pulsar_relay_client.credentials.CredentialsStore.save` | دالة |
| `بولسار_ريلي_كلينت_كريدينتيالس_كريدينتيالس_ستور_يكسيستس` | `pulsar_relay_client.credentials.CredentialsStore.exists` | دالة |
| `بولسار_ريلي_كلينت_كريدينتيالس_كريدينتيالس_ملف` | `pulsar_relay_client.credentials.CredentialsFile` | دالة |
| `بولسار_ريلي_كلينت_كريدينتيالس_كريدينتيالس_ملف_حمّل` | `pulsar_relay_client.credentials.CredentialsFile.load` | دالة |
| `بولسار_ريلي_كلينت_كريدينتيالس_كريدينتيالس_ملف_ساف` | `pulsar_relay_client.credentials.CredentialsFile.save` | دالة |
| `بولسار_ريلي_كلينت_كريدينتيالس_كريدينتيالس_ملف_يكسيستس` | `pulsar_relay_client.credentials.CredentialsFile.exists` | دالة |
| `بولسار_ريلي_كلينت_كريدينتيالس_وتكنو_يسو` | `pulsar_relay_client.credentials.utcnow_iso` | دالة |
| `بولسار_ريلي_كلينت_كريدينتيالس_ين_ميموري_كريدينتيالس_ستور` | `pulsar_relay_client.credentials.InMemoryCredentialsStore` | دالة |
| `بولسار_ريلي_كلينت_كريدينتيالس_ين_ميموري_كريدينتيالس_ستور_حمّل` | `pulsar_relay_client.credentials.InMemoryCredentialsStore.load` | دالة |
| `بولسار_ريلي_كلينت_كريدينتيالس_ين_ميموري_كريدينتيالس_ستور_ساف` | `pulsar_relay_client.credentials.InMemoryCredentialsStore.save` | دالة |
| `بولسار_ريلي_كلينت_كريدينتيالس_ين_ميموري_كريدينتيالس_ستور_يكسيستس` | `pulsar_relay_client.credentials.InMemoryCredentialsStore.exists` | دالة |
| `بولسار_ريلي_كلينت_كريدينتيالس_SAFE_MODE` | `pulsar_relay_client.credentials.SAFE_MODE` | ثابت |
