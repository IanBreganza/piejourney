#!/usr/bin/env python
# coding: utf-8

import subprocess
subprocess.check_call(['pip', 'install', '-q', 'transformers', 'datasets', 'evaluate', 'accelerate'])


# In[3]:


#import dependencies

from datasets import load_dataset
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification,
    TrainingArguments,
    Trainer,
    EarlyStoppingCallback
)
from sklearn.preprocessing import LabelEncoder
import evaluate


# In[4]:


# load the dataset

data_path = "/kaggle/input/for-roberta/for_roberta.csv"
dataset = load_dataset("csv", data_files=data_path)
dataset = dataset["train"].train_test_split(test_size=0.2, seed=42)

train_ds = dataset["train"]
test_ds = dataset["test"]

print("Sample:", train_ds[0])


# In[5]:


# encode the labels
le = LabelEncoder()
train_labels = le.fit_transform(train_ds["polarity_type"])
test_labels = le.transform(test_ds["polarity_type"])

train_ds = train_ds.add_column("labels", train_labels)
test_ds = test_ds.add_column("labels", test_labels)

num_labels = len(le.classes_)
print("Detected labels:", le.classes_)


# In[6]:


from datasets import Dataset
import random

def random_swap(text, n=1):
    words = text.split()
    for _ in range(n):
        if len(words) >= 2:
            idx1, idx2 = random.sample(range(len(words)), 2)
            words[idx1], words[idx2] = words[idx2], words[idx1]
    return ' '.join(words)

def augment_dataset(dataset, aug_per_sample=1):
    augmented = []
    for item in dataset:
        augmented.append(dict(item))  # Keep original

        # Add augmented version
        for _ in range(aug_per_sample):
            aug_item = dict(item)
            aug_item['headline'] = random_swap(item['headline'], n=1)
            augmented.append(aug_item)

    return Dataset.from_list(augmented)

# Apply augmentation
print(f"Original training size: {len(train_ds)}")
train_ds = augment_dataset(train_ds, aug_per_sample=1)
print(f"Augmented training size: {len(train_ds)}")


# In[7]:


# load model and tokenizer
model_name = "jcblaise/roberta-tagalog-base"
tokenizer = AutoTokenizer.from_pretrained(model_name)

model = AutoModelForSequenceClassification.from_pretrained(
    model_name,
    num_labels=num_labels
)


# In[8]:


# tokenize data
def tokenize_fn(batch):
    return tokenizer(batch["headline"], padding="max_length", truncation=True, max_length=64)

train_tokenized = train_ds.map(tokenize_fn, batched=True)
test_tokenized = test_ds.map(tokenize_fn, batched=True)


# In[9]:


#metrics

accuracy = evaluate.load("accuracy")
f1 = evaluate.load("f1")

def compute_metrics(eval_pred):
    logits, labels = eval_pred
    preds = logits.argmax(-1)
    return {
        "accuracy": accuracy.compute(predictions=preds, references=labels)["accuracy"],
        "f1": f1.compute(predictions=preds, references=labels, average="weighted")["f1"],
    }


# In[10]:


training_args = TrainingArguments(
    output_dir="./results",
    eval_strategy="epoch",
    save_strategy="epoch",
    learning_rate=2e-5,
    per_device_train_batch_size=16,
    per_device_eval_batch_size=16,
    num_train_epochs=4,
    weight_decay=0.01,
    load_best_model_at_end=True,
    logging_dir="./logs",
    logging_strategy="steps",
    logging_steps=50,
    report_to="none",  # This disables wandb
    disable_tqdm=False,  # <-- Explicitly enable progress bars
)


# In[11]:


# Trainer

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_tokenized,
    eval_dataset=test_tokenized,
    tokenizer=tokenizer,
    compute_metrics=compute_metrics,
    callbacks=[EarlyStoppingCallback(early_stopping_patience=2)],
)


# In[12]:


#training part

trainer.train()


# In[13]:


# Save the best model
trainer.save_model("./roberta-polarity-best")
tokenizer.save_pretrained("./roberta-polarity-best")

# Save label encoder too
import pickle
with open("./roberta-polarity-best/label_encoder.pkl", "wb") as f:
    pickle.dump(le, f)

print("✅ Model saved!")


# In[ ]:




