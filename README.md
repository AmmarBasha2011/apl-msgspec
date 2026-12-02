# مكتبة msgspec للغة APL

تسلسل JSON سريع جدا. كلمات عربية للغة APL تلف حزمة Python الحقيقية `msgspec`.

## التثبيت

```
عمار مكتبة تحميل msgspec
```

أو من داخل مشروعك:

```apl
استورد msgspec
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `msgspec`، فلازم تكون متسطبة:

```
pip install msgspec
```

## الكلمات اللي بتضيفها

**70 عنصراً عربياً** (الدوال: 68، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مسج_سبيك_تومل_ديكود` | `msgspec.toml.decode` | دالة |
| `مسج_سبيك_تومل_ينكود` | `msgspec.toml.encode` | دالة |
| `مسج_سبيك_جسون_ديكودير` | `msgspec.json.Decoder` | دالة |
| `مسج_سبيك_جسون_ديكودير_ديكود` | `msgspec.json.Decoder.decode` | دالة |
| `مسج_سبيك_جسون_ديكودير_ديكود_أسطر` | `msgspec.json.Decoder.decode_lines` | دالة |
| `مسج_سبيك_جسون_ينكودير` | `msgspec.json.Encoder` | دالة |
| `مسج_سبيك_جسون_ينكودير_ينكود` | `msgspec.json.Encoder.encode` | دالة |
| `مسج_سبيك_جسون_ينكودير_ينكود_أسطر` | `msgspec.json.Encoder.encode_lines` | دالة |
| `مسج_سبيك_جسون_ينكودير_ينكود_ينتو` | `msgspec.json.Encoder.encode_into` | دالة |
| `مسج_سبيك_ديكود_خطأ` | `msgspec.DecodeError` | دالة |
| `مسج_سبيك_راو` | `msgspec.Raw` | دالة |
| `مسج_سبيك_راو_انسخ` | `msgspec.Raw.copy` | دالة |
| `مسج_سبيك_ستروكت` | `msgspec.Struct` | دالة |
| `مسج_سبيك_ستروكتس_ستروكت_إعداد` | `msgspec.structs.StructConfig` | دالة |
| `مسج_سبيك_ستروكتس_فيلد_معلومات` | `msgspec.structs.FieldInfo` | دالة |
| `مسج_سبيك_ستروكتس_فيلدس` | `msgspec.structs.fields` | دالة |
| `مسج_سبيك_فاليداتيون_خطأ` | `msgspec.ValidationError` | دالة |
| `مسج_سبيك_فيلد` | `msgspec.field` | دالة |
| `مسج_سبيك_مسجباك_ديكودير` | `msgspec.msgpack.Decoder` | دالة |
| `مسج_سبيك_مسجباك_ديكودير_ديكود` | `msgspec.msgpack.Decoder.decode` | دالة |
| `مسج_سبيك_مسجباك_يكست` | `msgspec.msgpack.Ext` | دالة |
| `مسج_سبيك_مسجباك_ينكودير` | `msgspec.msgpack.Encoder` | دالة |
| `مسج_سبيك_مسجباك_ينكودير_ينكود` | `msgspec.msgpack.Encoder.encode` | دالة |
| `مسج_سبيك_مسجباك_ينكودير_ينكود_ينتو` | `msgspec.msgpack.Encoder.encode_into` | دالة |
| `مسج_سبيك_مسجسبيك_خطأ` | `msgspec.MsgspecError` | دالة |
| `مسج_سبيك_ميتا` | `msgspec.Meta` | دالة |
| `مسج_سبيك_ونسيت_نوع` | `msgspec.UnsetType` | دالة |
| `مسج_سبيك_يامل_ديكود` | `msgspec.yaml.decode` | دالة |
| `مسج_سبيك_يامل_ينكود` | `msgspec.yaml.encode` | دالة |
| `مسج_سبيك_ينسبيكت_UUID_نوع` | `msgspec.inspect.UUIDType` | دالة |
| `مسج_سبيك_ينسبيكت_أي_نوع` | `msgspec.inspect.AnyType` | دالة |
| `مسج_سبيك_ينسبيكت_اتحاد_نوع` | `msgspec.inspect.UnionType` | دالة |
| `مسج_سبيك_ينسبيكت_بايتات_نوع` | `msgspec.inspect.BytesType` | دالة |
| `مسج_سبيك_ينسبيكت_بيت_اري_نوع` | `msgspec.inspect.ByteArrayType` | دالة |
| `مسج_سبيك_ينسبيكت_تاريخ_نوع` | `msgspec.inspect.DateType` | دالة |
| `مسج_سبيك_ينسبيكت_تاريخ_وقت_نوع` | `msgspec.inspect.DateTimeType` | دالة |
| `مسج_سبيك_ينسبيكت_تيبيد_قاموس_نوع` | `msgspec.inspect.TypedDictType` | دالة |
| `مسج_سبيك_ينسبيكت_داتاكلاس_نوع` | `msgspec.inspect.DataclassType` | دالة |
| `مسج_سبيك_ينسبيكت_ديسيمال_نوع` | `msgspec.inspect.DecimalType` | دالة |
| `مسج_سبيك_ينسبيكت_راو_نوع` | `msgspec.inspect.RawType` | دالة |
| `مسج_سبيك_ينسبيكت_ستروكت_نوع` | `msgspec.inspect.StructType` | دالة |
| `مسج_سبيك_ينسبيكت_صحيح_نوع` | `msgspec.inspect.IntType` | دالة |
| `مسج_سبيك_ينسبيكت_صف_نوع` | `msgspec.inspect.TupleType` | دالة |
| `مسج_سبيك_ينسبيكت_ضبط_نوع` | `msgspec.inspect.SetType` | دالة |
| `مسج_سبيك_ينسبيكت_عشري_نوع` | `msgspec.inspect.FloatType` | دالة |
| `مسج_سبيك_ينسبيكت_فار_صف_نوع` | `msgspec.inspect.VarTupleType` | دالة |
| `مسج_سبيك_ينسبيكت_فروزين_ضبط_نوع` | `msgspec.inspect.FrozenSetType` | دالة |
| `مسج_سبيك_ينسبيكت_فروزين_قاموس_نوع` | `msgspec.inspect.FrozenDictType` | دالة |
| `مسج_سبيك_ينسبيكت_فيلد` | `msgspec.inspect.Field` | دالة |
| `مسج_سبيك_ينسبيكت_قائمة_نوع` | `msgspec.inspect.ListType` | دالة |
| `مسج_سبيك_ينسبيكت_قاموس_نوع` | `msgspec.inspect.DictType` | دالة |
| `مسج_سبيك_ينسبيكت_كوستوم_نوع` | `msgspec.inspect.CustomType` | دالة |
| `مسج_سبيك_ينسبيكت_كوليكتيون_نوع` | `msgspec.inspect.CollectionType` | دالة |
| `مسج_سبيك_ينسبيكت_لاشيء_نوع` | `msgspec.inspect.NoneType` | دالة |
| `مسج_سبيك_ينسبيكت_ليتيرال_نوع` | `msgspec.inspect.LiteralType` | دالة |
| `مسج_سبيك_ينسبيكت_منطقي_نوع` | `msgspec.inspect.BoolType` | دالة |
| `مسج_سبيك_ينسبيكت_مولتي_نوع_معلومات` | `msgspec.inspect.multi_type_info` | دالة |
| `مسج_سبيك_ينسبيكت_ميتاداتا` | `msgspec.inspect.Metadata` | دالة |
| `مسج_سبيك_ينسبيكت_ميموري_عرض_نوع` | `msgspec.inspect.MemoryViewType` | دالة |
| `مسج_سبيك_ينسبيكت_ناميد_صف_نوع` | `msgspec.inspect.NamedTupleType` | دالة |
| `مسج_سبيك_ينسبيكت_نص_نوع` | `msgspec.inspect.StrType` | دالة |
| `مسج_سبيك_ينسبيكت_نوع` | `msgspec.inspect.Type` | دالة |
| `مسج_سبيك_ينسبيكت_نوع_معلومات` | `msgspec.inspect.type_info` | دالة |
| `مسج_سبيك_ينسبيكت_وقت_فرق_نوع` | `msgspec.inspect.TimeDeltaType` | دالة |
| `مسج_سبيك_ينسبيكت_وقت_نوع` | `msgspec.inspect.TimeType` | دالة |
| `مسج_سبيك_ينسبيكت_يكست_نوع` | `msgspec.inspect.ExtType` | دالة |
| `مسج_سبيك_ينسبيكت_ينوم_نوع` | `msgspec.inspect.EnumType` | دالة |
| `مسج_سبيك_ينكود_خطأ` | `msgspec.EncodeError` | دالة |
| `مسج_سبيك_تومل_TYPE_تشيكينج` | `msgspec.toml.TYPE_CHECKING` | ثابت |
| `مسج_سبيك_يامل_TYPE_تشيكينج` | `msgspec.yaml.TYPE_CHECKING` | ثابت |
