Last updated: 2026-12-14

# مكتبة oxrdflib للغة APL

مكتبة oxrdflib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oxrdflib`.

## التثبيت

```
عمار مكتبة تحميل oxrdflib
```

أو من داخل مشروعك:

```apl
استورد oxrdflib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `oxrdflib`، فلازم تكون متسطبة:

```
pip install oxrdflib
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 35، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وكسردفليب_بارسير_وكسيجراف_N_3_بارسير` | `oxrdflib.parser.OxigraphN3Parser` | دالة |
| `وكسردفليب_بارسير_وكسيجراف_N_تريبليس_بارسير` | `oxrdflib.parser.OxigraphNTriplesParser` | دالة |
| `وكسردفليب_بارسير_وكسيجراف_N_كوادس_بارسير` | `oxrdflib.parser.OxigraphNQuadsParser` | دالة |
| `وكسردفليب_بارسير_وكسيجراف_تري_G_بارسير` | `oxrdflib.parser.OxigraphTriGParser` | دالة |
| `وكسردفليب_بارسير_وكسيجراف_تورتل_بارسير` | `oxrdflib.parser.OxigraphTurtleParser` | دالة |
| `وكسردفليب_بارسير_وكسيجراف_جسون_لد_بارسير` | `oxrdflib.parser.OxigraphJsonLdParser` | دالة |
| `وكسردفليب_بارسير_وكسيجراف_ردف_كسمل_بارسير` | `oxrdflib.parser.OxigraphRdfXmlParser` | دالة |
| `وكسردفليب_بارسير_وكسيجراف_ستريمينج_جسون_لد_بارسير` | `oxrdflib.parser.OxigraphStreamingJsonLdParser` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور` | `oxrdflib.store.OxigraphStore` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_أضف` | `oxrdflib.store.OxigraphStore.add` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_أضف_N` | `oxrdflib.store.OxigraphStore.addN` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_أضف_جراف` | `oxrdflib.store.OxigraphStore.add_graph` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_أغلق` | `oxrdflib.store.OxigraphStore.close` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_احذف` | `oxrdflib.store.OxigraphStore.remove` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_احذف_جراف` | `oxrdflib.store.OxigraphStore.remove_graph` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_افتح` | `oxrdflib.store.OxigraphStore.open` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_بريفيكس` | `oxrdflib.store.OxigraphStore.prefix` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_بيند` | `oxrdflib.store.OxigraphStore.bind` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_تريبليس` | `oxrdflib.store.OxigraphStore.triples` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_جك` | `oxrdflib.store.OxigraphStore.gc` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_حدّث` | `oxrdflib.store.OxigraphStore.update` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_ديستروي` | `oxrdflib.store.OxigraphStore.destroy` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_رولباك` | `oxrdflib.store.OxigraphStore.rollback` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_كوميت` | `oxrdflib.store.OxigraphStore.commit` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_كونتيكستس` | `oxrdflib.store.OxigraphStore.contexts` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_كويري` | `oxrdflib.store.OxigraphStore.query` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_ناميسباسيس` | `oxrdflib.store.OxigraphStore.namespaces` | دالة |
| `وكسردفليب_ستور_وكسيجراف_ستور_ناميسباك` | `oxrdflib.store.OxigraphStore.namespace` | دالة |
| `وكسردفليب_سيرياليزير_وكسيجراف_N_3_سيرياليزير` | `oxrdflib.serializer.OxigraphN3Serializer` | دالة |
| `وكسردفليب_سيرياليزير_وكسيجراف_N_تريبليس_سيرياليزير` | `oxrdflib.serializer.OxigraphNTriplesSerializer` | دالة |
| `وكسردفليب_سيرياليزير_وكسيجراف_N_كوادس_سيرياليزير` | `oxrdflib.serializer.OxigraphNQuadsSerializer` | دالة |
| `وكسردفليب_سيرياليزير_وكسيجراف_تري_G_سيرياليزير` | `oxrdflib.serializer.OxigraphTriGSerializer` | دالة |
| `وكسردفليب_سيرياليزير_وكسيجراف_تورتل_سيرياليزير` | `oxrdflib.serializer.OxigraphTurtleSerializer` | دالة |
| `وكسردفليب_سيرياليزير_وكسيجراف_جسون_لد_سيرياليزير` | `oxrdflib.serializer.OxigraphJsonLdSerializer` | دالة |
| `وكسردفليب_سيرياليزير_وكسيجراف_ردف_كسمل_سيرياليزير` | `oxrdflib.serializer.OxigraphRdfXmlSerializer` | دالة |
| `وكسردفليب_ستور_VALID_STORE` | `oxrdflib.store.VALID_STORE` | ثابت |
| `وكسردفليب_ستور_داتاسيت_افتراضي_GRAPH_ID` | `oxrdflib.store.DATASET_DEFAULT_GRAPH_ID` | ثابت |
