from transformers import pipeline

categories = ["sexual", "education", "funny", "violence"]

def classify_text(text):
    # classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")
    print(text)
    classifier = pipeline("zero-shot-classification", model="MoritzLaurer/deberta-v3-large-zeroshot-v2.0")

    result = classifier(text, candidate_labels=categories)
    return result