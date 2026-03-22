from translate import Translator
from transformers import pipeline, AutoModelForSeq2SeqLM
from parser import get_all
from transformers import AutoModelForCausalLM, AutoTokenizer


# def translate_to_en(text):
#     translator = Translator(from_lang="ru", to_lang="en")
#     translated_text = translator.translate(text)
#     return translated_text

def translate_ru_to_en(ru_text):
    model_name = 'Helsinki-NLP/opus-mt-ru-en'
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
    input_ids = tokenizer.encode(ru_text, return_tensors="pt")
    output_ids = model.generate(input_ids, max_new_tokens=100)
    en_text = tokenizer.decode(output_ids[0], skip_special_tokens=True)
    return en_text


def sentiment_analysis(data):
    specific_model = pipeline(model="finiteautomata/bertweet-base-sentiment-analysis",
                              HF_HUB_DISABLE_SYMLINKS_WARNING="False",
                              HF_TOKEN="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")
    sentiment_analysis_title = []
    i = 0
    for dicti in data:
        for title in dicti:
            if i < 10:
                i += 1
            else:
                break
            sentiment_analysis_title.append(translate_ru_to_en(title))
    sentiment_analysis_result = specific_model(sentiment_analysis_title)
    return sentiment_analysis_result

