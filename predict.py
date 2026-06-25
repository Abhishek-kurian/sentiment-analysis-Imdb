from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="saved_model",
    tokenizer="saved_model"
)

def predict_sentiment(text):
    return classifier(text)[0]
