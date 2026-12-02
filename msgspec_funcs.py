"""مولّد تلقائياً — مكتبة msgspec لـ APL.

تسلسل JSON سريع جدا.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية msgspec، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MSGSPEC_FUNCS = {
    "مسج_سبيك_تومل_ديكود": "msgspec.toml.decode",
    "مسج_سبيك_تومل_ينكود": "msgspec.toml.encode",
    "مسج_سبيك_جسون_ديكودير": "msgspec.json.Decoder",
    "مسج_سبيك_جسون_ديكودير_ديكود": "msgspec.json.Decoder.decode",
    "مسج_سبيك_جسون_ديكودير_ديكود_أسطر": "msgspec.json.Decoder.decode_lines",
    "مسج_سبيك_جسون_ينكودير": "msgspec.json.Encoder",
    "مسج_سبيك_جسون_ينكودير_ينكود": "msgspec.json.Encoder.encode",
    "مسج_سبيك_جسون_ينكودير_ينكود_أسطر": "msgspec.json.Encoder.encode_lines",
    "مسج_سبيك_جسون_ينكودير_ينكود_ينتو": "msgspec.json.Encoder.encode_into",
    "مسج_سبيك_ديكود_خطأ": "msgspec.DecodeError",
    "مسج_سبيك_راو": "msgspec.Raw",
    "مسج_سبيك_راو_انسخ": "msgspec.Raw.copy",
    "مسج_سبيك_ستروكت": "msgspec.Struct",
    "مسج_سبيك_ستروكتس_ستروكت_إعداد": "msgspec.structs.StructConfig",
    "مسج_سبيك_ستروكتس_فيلد_معلومات": "msgspec.structs.FieldInfo",
    "مسج_سبيك_ستروكتس_فيلدس": "msgspec.structs.fields",
    "مسج_سبيك_فاليداتيون_خطأ": "msgspec.ValidationError",
    "مسج_سبيك_فيلد": "msgspec.field",
    "مسج_سبيك_مسجباك_ديكودير": "msgspec.msgpack.Decoder",
    "مسج_سبيك_مسجباك_ديكودير_ديكود": "msgspec.msgpack.Decoder.decode",
    "مسج_سبيك_مسجباك_يكست": "msgspec.msgpack.Ext",
    "مسج_سبيك_مسجباك_ينكودير": "msgspec.msgpack.Encoder",
    "مسج_سبيك_مسجباك_ينكودير_ينكود": "msgspec.msgpack.Encoder.encode",
    "مسج_سبيك_مسجباك_ينكودير_ينكود_ينتو": "msgspec.msgpack.Encoder.encode_into",
    "مسج_سبيك_مسجسبيك_خطأ": "msgspec.MsgspecError",
    "مسج_سبيك_ميتا": "msgspec.Meta",
    "مسج_سبيك_ونسيت_نوع": "msgspec.UnsetType",
    "مسج_سبيك_يامل_ديكود": "msgspec.yaml.decode",
    "مسج_سبيك_يامل_ينكود": "msgspec.yaml.encode",
    "مسج_سبيك_ينسبيكت_UUID_نوع": "msgspec.inspect.UUIDType",
    "مسج_سبيك_ينسبيكت_أي_نوع": "msgspec.inspect.AnyType",
    "مسج_سبيك_ينسبيكت_اتحاد_نوع": "msgspec.inspect.UnionType",
    "مسج_سبيك_ينسبيكت_بايتات_نوع": "msgspec.inspect.BytesType",
    "مسج_سبيك_ينسبيكت_بيت_اري_نوع": "msgspec.inspect.ByteArrayType",
    "مسج_سبيك_ينسبيكت_تاريخ_نوع": "msgspec.inspect.DateType",
    "مسج_سبيك_ينسبيكت_تاريخ_وقت_نوع": "msgspec.inspect.DateTimeType",
    "مسج_سبيك_ينسبيكت_تيبيد_قاموس_نوع": "msgspec.inspect.TypedDictType",
    "مسج_سبيك_ينسبيكت_داتاكلاس_نوع": "msgspec.inspect.DataclassType",
    "مسج_سبيك_ينسبيكت_ديسيمال_نوع": "msgspec.inspect.DecimalType",
    "مسج_سبيك_ينسبيكت_راو_نوع": "msgspec.inspect.RawType",
    "مسج_سبيك_ينسبيكت_ستروكت_نوع": "msgspec.inspect.StructType",
    "مسج_سبيك_ينسبيكت_صحيح_نوع": "msgspec.inspect.IntType",
    "مسج_سبيك_ينسبيكت_صف_نوع": "msgspec.inspect.TupleType",
    "مسج_سبيك_ينسبيكت_ضبط_نوع": "msgspec.inspect.SetType",
    "مسج_سبيك_ينسبيكت_عشري_نوع": "msgspec.inspect.FloatType",
    "مسج_سبيك_ينسبيكت_فار_صف_نوع": "msgspec.inspect.VarTupleType",
    "مسج_سبيك_ينسبيكت_فروزين_ضبط_نوع": "msgspec.inspect.FrozenSetType",
    "مسج_سبيك_ينسبيكت_فروزين_قاموس_نوع": "msgspec.inspect.FrozenDictType",
    "مسج_سبيك_ينسبيكت_فيلد": "msgspec.inspect.Field",
    "مسج_سبيك_ينسبيكت_قائمة_نوع": "msgspec.inspect.ListType",
    "مسج_سبيك_ينسبيكت_قاموس_نوع": "msgspec.inspect.DictType",
    "مسج_سبيك_ينسبيكت_كوستوم_نوع": "msgspec.inspect.CustomType",
    "مسج_سبيك_ينسبيكت_كوليكتيون_نوع": "msgspec.inspect.CollectionType",
    "مسج_سبيك_ينسبيكت_لاشيء_نوع": "msgspec.inspect.NoneType",
    "مسج_سبيك_ينسبيكت_ليتيرال_نوع": "msgspec.inspect.LiteralType",
    "مسج_سبيك_ينسبيكت_منطقي_نوع": "msgspec.inspect.BoolType",
    "مسج_سبيك_ينسبيكت_مولتي_نوع_معلومات": "msgspec.inspect.multi_type_info",
    "مسج_سبيك_ينسبيكت_ميتاداتا": "msgspec.inspect.Metadata",
    "مسج_سبيك_ينسبيكت_ميموري_عرض_نوع": "msgspec.inspect.MemoryViewType",
    "مسج_سبيك_ينسبيكت_ناميد_صف_نوع": "msgspec.inspect.NamedTupleType",
    "مسج_سبيك_ينسبيكت_نص_نوع": "msgspec.inspect.StrType",
    "مسج_سبيك_ينسبيكت_نوع": "msgspec.inspect.Type",
    "مسج_سبيك_ينسبيكت_نوع_معلومات": "msgspec.inspect.type_info",
    "مسج_سبيك_ينسبيكت_وقت_فرق_نوع": "msgspec.inspect.TimeDeltaType",
    "مسج_سبيك_ينسبيكت_وقت_نوع": "msgspec.inspect.TimeType",
    "مسج_سبيك_ينسبيكت_يكست_نوع": "msgspec.inspect.ExtType",
    "مسج_سبيك_ينسبيكت_ينوم_نوع": "msgspec.inspect.EnumType",
    "مسج_سبيك_ينكود_خطأ": "msgspec.EncodeError",
}

MSGSPEC_CONSTS = {
    "مسج_سبيك_تومل_TYPE_تشيكينج": "msgspec.toml.TYPE_CHECKING",
    "مسج_سبيك_يامل_TYPE_تشيكينج": "msgspec.yaml.TYPE_CHECKING",
}

IMPORT_MODULES = ['msgspec', 'msgspec.inspect', 'msgspec.json', 'msgspec.msgpack', 'msgspec.structs', 'msgspec.toml', 'msgspec.yaml']
IMPORT_CHECK = r"(?<![\w.])(?:msgspec)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MSGSPEC_HELP = [
    "# msgspec - تسلسل JSON سريع جدا",
]

_MSGSPEC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _msgspec_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MSGSPEC_CONSTS:
        return MSGSPEC_CONSTS[word]
    if word in MSGSPEC_FUNCS:
        return MSGSPEC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MSGSPEC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MSGSPEC_TOKEN.sub(_msgspec_replace, text)
