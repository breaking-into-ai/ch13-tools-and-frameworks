"""Hugging Face in practice - fine-tune a classifier in ~10 lines."""
from datasets import load_dataset
from transformers import (AutoModelForSequenceClassification, AutoTokenizer,
                          Trainer, TrainingArguments)

model_name = "distilbert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name, num_labels=2)
dataset = load_dataset("imdb")
tokenized = dataset.map(lambda x: tokenizer(x["text"], truncation=True, padding=True),
                        batched=True)
trainer = Trainer(model=model,
                  args=TrainingArguments(output_dir="./out", num_train_epochs=1),
                  train_dataset=tokenized["train"])
trainer.train()
