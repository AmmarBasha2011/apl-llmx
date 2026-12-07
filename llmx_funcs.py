"""مولّد تلقائياً — مكتبة llmx لـ APL.

مكتبة llmx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية llmx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LLMX_FUNCS = {
    "لمكس_جينيراتورس_نص_أساس_تيكستجين_نص_جينيراتور": "llmx.generators.text.base_textgen.TextGenerator",
    "لمكس_جينيراتورس_نص_أساس_تيكستجين_نص_جينيراتور_جينيرات": "llmx.generators.text.base_textgen.TextGenerator.generate",
    "لمكس_جينيراتورس_نص_أساس_تيكستجين_نص_جينيراتور_عدد_توكينس": "llmx.generators.text.base_textgen.TextGenerator.count_tokens",
    "لمكس_جينيراتورس_نص_بالم_تيكستجين_بالم_نص_جينيراتور": "llmx.generators.text.palm_textgen.PalmTextGenerator",
    "لمكس_جينيراتورس_نص_بالم_تيكستجين_بالم_نص_جينيراتور_جينيرات": "llmx.generators.text.palm_textgen.PalmTextGenerator.generate",
    "لمكس_جينيراتورس_نص_بالم_تيكستجين_بالم_نص_جينيراتور_عدد_توكينس": "llmx.generators.text.palm_textgen.PalmTextGenerator.count_tokens",
    "لمكس_جينيراتورس_نص_بالم_تيكستجين_بالم_نص_جينيراتور_فورمات_ميساجيس": "llmx.generators.text.palm_textgen.PalmTextGenerator.format_messages",
    "لمكس_جينيراتورس_نص_تيكستجين_سانيتيز_بروفيدير": "llmx.generators.text.textgen.sanitize_provider",
    "لمكس_جينيراتورس_نص_تيكستجين_لم": "llmx.generators.text.textgen.llm",
    "لمكس_جينيراتورس_نص_كوهير_تيكستجين_كوهير_نص_جينيراتور": "llmx.generators.text.cohere_textgen.CohereTextGenerator",
    "لمكس_جينيراتورس_نص_كوهير_تيكستجين_كوهير_نص_جينيراتور_جينيرات": "llmx.generators.text.cohere_textgen.CohereTextGenerator.generate",
    "لمكس_جينيراتورس_نص_كوهير_تيكستجين_كوهير_نص_جينيراتور_عدد_توكينس": "llmx.generators.text.cohere_textgen.CohereTextGenerator.count_tokens",
    "لمكس_جينيراتورس_نص_كوهير_تيكستجين_كوهير_نص_جينيراتور_فورمات_ميساجيس": "llmx.generators.text.cohere_textgen.CohereTextGenerator.format_messages",
    "لمكس_جينيراتورس_نص_هف_تيكستجين_HF_نص_جينيراتور": "llmx.generators.text.hf_textgen.HFTextGenerator",
    "لمكس_جينيراتورس_نص_هف_تيكستجين_HF_نص_جينيراتور_بوست_بروسيس_ريسبونس": "llmx.generators.text.hf_textgen.HFTextGenerator.post_process_response",
    "لمكس_جينيراتورس_نص_هف_تيكستجين_HF_نص_جينيراتور_جلب_افتراضي_ديفيك": "llmx.generators.text.hf_textgen.HFTextGenerator.get_default_device",
    "لمكس_جينيراتورس_نص_هف_تيكستجين_HF_نص_جينيراتور_جينيرات": "llmx.generators.text.hf_textgen.HFTextGenerator.generate",
    "لمكس_جينيراتورس_نص_هف_تيكستجين_HF_نص_جينيراتور_عدد_توكينس": "llmx.generators.text.hf_textgen.HFTextGenerator.count_tokens",
    "لمكس_جينيراتورس_نص_هف_تيكستجين_HF_نص_جينيراتور_ميساجيس_إلى_ينستروكتيون": "llmx.generators.text.hf_textgen.HFTextGenerator.messages_to_instruction",
    "لمكس_جينيراتورس_نص_هف_تيكستجين_ديالوجوي_تيمبلات": "llmx.generators.text.hf_textgen.DialogueTemplate",
    "لمكس_جينيراتورس_نص_هف_تيكستجين_ديالوجوي_تيمبلات_جلب_ينفيرينك_برومبت": "llmx.generators.text.hf_textgen.DialogueTemplate.get_inference_prompt",
    "لمكس_جينيراتورس_نص_وبيني_تيكستجين_افتح_AI_نص_جينيراتور": "llmx.generators.text.openai_textgen.OpenAITextGenerator",
    "لمكس_جينيراتورس_نص_وبيني_تيكستجين_افتح_AI_نص_جينيراتور_جينيرات": "llmx.generators.text.openai_textgen.OpenAITextGenerator.generate",
    "لمكس_جينيراتورس_نص_وبيني_تيكستجين_افتح_AI_نص_جينيراتور_عدد_توكينس": "llmx.generators.text.openai_textgen.OpenAITextGenerator.count_tokens",
    "لمكس_داتاموديل_ميساج": "llmx.datamodel.Message",
    "لمكس_داتاموديل_ميساج_إلى_قاموس": "llmx.datamodel.Message.to_dict",
    "لمكس_داتاموديل_نص_جينيراتيون_إعداد": "llmx.datamodel.TextGenerationConfig",
    "لمكس_داتاموديل_نص_جينيراتيون_ريسبونس": "llmx.datamodel.TextGenerationResponse",
    "لمكس_داتاموديل_نص_جينيراتيون_ريسبونس_إلى_قاموس": "llmx.datamodel.TextGenerationResponse.to_dict",
    "لمكس_كلي_شغّل": "llmx.cli.run",
    "لمكس_كلي_قائمة": "llmx.cli.list",
    "لمكس_كلي_موديلس": "llmx.cli.models",
    "لمكس_وتيلس_جكب_ريكويست": "llmx.utils.gcp_request",
    "لمكس_وتيلس_جلب_جكب_كريدينتيالس": "llmx.utils.get_gcp_credentials",
    "لمكس_وتيلس_جلب_موديلس_ماكستوكين_قاموس": "llmx.utils.get_models_maxtoken_dict",
    "لمكس_وتيلس_جلب_وسير_ذاكرة_مؤقتة_دير": "llmx.utils.get_user_cache_dir",
    "لمكس_وتيلس_حمّل_إعداد": "llmx.utils.load_config",
    "لمكس_وتيلس_ذاكرة_مؤقتة_ريكويست": "llmx.utils.cache_request",
    "لمكس_وتيلس_نوم_توكينس_فروم_ميساجيس": "llmx.utils.num_tokens_from_messages",
}

LLMX_CONSTS = {
    "لمكس_جينيراتورس_نص_أساس_تيكستجين_APP_NAME": "llmx.generators.text.base_textgen.APP_NAME",
    "لمكس_فيرسيون_APP_NAME": "llmx.version.APP_NAME",
    "لمكس_فيرسيون_فيرسيون": "llmx.version.VERSION",
}

IMPORT_MODULES = ['llmx', 'llmx.cli', 'llmx.datamodel', 'llmx.generators.text.base_textgen', 'llmx.generators.text.cohere_textgen', 'llmx.generators.text.hf_textgen', 'llmx.generators.text.openai_textgen', 'llmx.generators.text.palm_textgen', 'llmx.generators.text.textgen', 'llmx.utils', 'llmx.version']
IMPORT_CHECK = r"(?<![\w.])(?:llmx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LLMX_HELP = [
    "# llmx - مكتبة llmx للغة APL",
]

_LLMX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _llmx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LLMX_CONSTS:
        return LLMX_CONSTS[word]
    if word in LLMX_FUNCS:
        return LLMX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LLMX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LLMX_TOKEN.sub(_llmx_replace, text)
