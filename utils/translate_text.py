from translate import Translator
# from config import SOURCE_LANG, TARGET_LANG

def translate_text(text, source_lang, target_lang):
    print(f"🌍 Translating from {source_lang} → {target_lang}")
    translator = Translator(from_lang=source_lang, to_lang=target_lang)
    translated = translator.translate(text)
    print(f"💬 Translated: {translated}")
    return translated

# from translate import Translator
# import os

# def translate_text(text, source_lang, target_lang):
#     translator = Translator(
#         provider="libretranslate",
#         from_lang=source_lang,
#         to_lang=target_lang,
#         base_url="https://libretranslate.com/",
#         secret_access_key=os.environ.get("LIBRETRANSLATE_API_KEY")  # if you have one
#     )
#     return translator.translate(text)