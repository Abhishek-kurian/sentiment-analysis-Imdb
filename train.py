import os
import pandas as pd
from datasets import Dataset
from transformers import AutoTokenizer, AutoModelForSequenceClassification, TrainingArguments, Trainer
import evaluate
import numpy as np

MODEL_NAME = "distilbert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

def load_imdb_data(data_dir):
    texts, labels = [], []
    for label_type in ["pos", "neg"]:
        folder = os.path.join(data_dir, label_type)
        for file_name in os.listdir(folder):
            if file_name.endswith(".txt"):
                with open(os.path.join(folder, file_name), encoding="utf-8") as f:
                    texts.append(f.read())
                    labels.append(1 if label_type == "pos" else 0)
    return pd.DataFrame({"text": texts, "label": labels})
