# مكتبة llmx للغة APL

مكتبة llmx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `llmx`.

## التثبيت

```
عمار مكتبة تحميل llmx
```

أو من داخل مشروعك:

```apl
استورد llmx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `llmx`، فلازم تكون متسطبة:

```
pip install llmx
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 39، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لمكس_جينيراتورس_نص_أساس_تيكستجين_نص_جينيراتور` | `llmx.generators.text.base_textgen.TextGenerator` | دالة |
| `لمكس_جينيراتورس_نص_أساس_تيكستجين_نص_جينيراتور_جينيرات` | `llmx.generators.text.base_textgen.TextGenerator.generate` | دالة |
| `لمكس_جينيراتورس_نص_أساس_تيكستجين_نص_جينيراتور_عدد_توكينس` | `llmx.generators.text.base_textgen.TextGenerator.count_tokens` | دالة |
| `لمكس_جينيراتورس_نص_بالم_تيكستجين_بالم_نص_جينيراتور` | `llmx.generators.text.palm_textgen.PalmTextGenerator` | دالة |
| `لمكس_جينيراتورس_نص_بالم_تيكستجين_بالم_نص_جينيراتور_جينيرات` | `llmx.generators.text.palm_textgen.PalmTextGenerator.generate` | دالة |
| `لمكس_جينيراتورس_نص_بالم_تيكستجين_بالم_نص_جينيراتور_عدد_توكينس` | `llmx.generators.text.palm_textgen.PalmTextGenerator.count_tokens` | دالة |
| `لمكس_جينيراتورس_نص_بالم_تيكستجين_بالم_نص_جينيراتور_فورمات_ميساجيس` | `llmx.generators.text.palm_textgen.PalmTextGenerator.format_messages` | دالة |
| `لمكس_جينيراتورس_نص_تيكستجين_سانيتيز_بروفيدير` | `llmx.generators.text.textgen.sanitize_provider` | دالة |
| `لمكس_جينيراتورس_نص_تيكستجين_لم` | `llmx.generators.text.textgen.llm` | دالة |
| `لمكس_جينيراتورس_نص_كوهير_تيكستجين_كوهير_نص_جينيراتور` | `llmx.generators.text.cohere_textgen.CohereTextGenerator` | دالة |
| `لمكس_جينيراتورس_نص_كوهير_تيكستجين_كوهير_نص_جينيراتور_جينيرات` | `llmx.generators.text.cohere_textgen.CohereTextGenerator.generate` | دالة |
| `لمكس_جينيراتورس_نص_كوهير_تيكستجين_كوهير_نص_جينيراتور_عدد_توكينس` | `llmx.generators.text.cohere_textgen.CohereTextGenerator.count_tokens` | دالة |
| `لمكس_جينيراتورس_نص_كوهير_تيكستجين_كوهير_نص_جينيراتور_فورمات_ميساجيس` | `llmx.generators.text.cohere_textgen.CohereTextGenerator.format_messages` | دالة |
| `لمكس_جينيراتورس_نص_هف_تيكستجين_HF_نص_جينيراتور` | `llmx.generators.text.hf_textgen.HFTextGenerator` | دالة |
| `لمكس_جينيراتورس_نص_هف_تيكستجين_HF_نص_جينيراتور_بوست_بروسيس_ريسبونس` | `llmx.generators.text.hf_textgen.HFTextGenerator.post_process_response` | دالة |
| `لمكس_جينيراتورس_نص_هف_تيكستجين_HF_نص_جينيراتور_جلب_افتراضي_ديفيك` | `llmx.generators.text.hf_textgen.HFTextGenerator.get_default_device` | دالة |
| `لمكس_جينيراتورس_نص_هف_تيكستجين_HF_نص_جينيراتور_جينيرات` | `llmx.generators.text.hf_textgen.HFTextGenerator.generate` | دالة |
| `لمكس_جينيراتورس_نص_هف_تيكستجين_HF_نص_جينيراتور_عدد_توكينس` | `llmx.generators.text.hf_textgen.HFTextGenerator.count_tokens` | دالة |
| `لمكس_جينيراتورس_نص_هف_تيكستجين_HF_نص_جينيراتور_ميساجيس_إلى_ينستروكتيون` | `llmx.generators.text.hf_textgen.HFTextGenerator.messages_to_instruction` | دالة |
| `لمكس_جينيراتورس_نص_هف_تيكستجين_ديالوجوي_تيمبلات` | `llmx.generators.text.hf_textgen.DialogueTemplate` | دالة |
| `لمكس_جينيراتورس_نص_هف_تيكستجين_ديالوجوي_تيمبلات_جلب_ينفيرينك_برومبت` | `llmx.generators.text.hf_textgen.DialogueTemplate.get_inference_prompt` | دالة |
| `لمكس_جينيراتورس_نص_وبيني_تيكستجين_افتح_AI_نص_جينيراتور` | `llmx.generators.text.openai_textgen.OpenAITextGenerator` | دالة |
| `لمكس_جينيراتورس_نص_وبيني_تيكستجين_افتح_AI_نص_جينيراتور_جينيرات` | `llmx.generators.text.openai_textgen.OpenAITextGenerator.generate` | دالة |
| `لمكس_جينيراتورس_نص_وبيني_تيكستجين_افتح_AI_نص_جينيراتور_عدد_توكينس` | `llmx.generators.text.openai_textgen.OpenAITextGenerator.count_tokens` | دالة |
| `لمكس_داتاموديل_ميساج` | `llmx.datamodel.Message` | دالة |
| `لمكس_داتاموديل_ميساج_إلى_قاموس` | `llmx.datamodel.Message.to_dict` | دالة |
| `لمكس_داتاموديل_نص_جينيراتيون_إعداد` | `llmx.datamodel.TextGenerationConfig` | دالة |
| `لمكس_داتاموديل_نص_جينيراتيون_ريسبونس` | `llmx.datamodel.TextGenerationResponse` | دالة |
| `لمكس_داتاموديل_نص_جينيراتيون_ريسبونس_إلى_قاموس` | `llmx.datamodel.TextGenerationResponse.to_dict` | دالة |
| `لمكس_كلي_شغّل` | `llmx.cli.run` | دالة |
| `لمكس_كلي_قائمة` | `llmx.cli.list` | دالة |
| `لمكس_كلي_موديلس` | `llmx.cli.models` | دالة |
| `لمكس_وتيلس_جكب_ريكويست` | `llmx.utils.gcp_request` | دالة |
| `لمكس_وتيلس_جلب_جكب_كريدينتيالس` | `llmx.utils.get_gcp_credentials` | دالة |
| `لمكس_وتيلس_جلب_موديلس_ماكستوكين_قاموس` | `llmx.utils.get_models_maxtoken_dict` | دالة |
| `لمكس_وتيلس_جلب_وسير_ذاكرة_مؤقتة_دير` | `llmx.utils.get_user_cache_dir` | دالة |
| `لمكس_وتيلس_حمّل_إعداد` | `llmx.utils.load_config` | دالة |
| `لمكس_وتيلس_ذاكرة_مؤقتة_ريكويست` | `llmx.utils.cache_request` | دالة |
| `لمكس_وتيلس_نوم_توكينس_فروم_ميساجيس` | `llmx.utils.num_tokens_from_messages` | دالة |
| `لمكس_جينيراتورس_نص_أساس_تيكستجين_APP_NAME` | `llmx.generators.text.base_textgen.APP_NAME` | ثابت |
| `لمكس_فيرسيون_APP_NAME` | `llmx.version.APP_NAME` | ثابت |
| `لمكس_فيرسيون_فيرسيون` | `llmx.version.VERSION` | ثابت |
