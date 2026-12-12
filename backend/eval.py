"""Classification accuracy on a labelled CSV (text,label with POSITIVE/NEGATIVE).
Replace eval_data.csv with your own labelled news set and report accuracy/precision/recall/F1."""
import csv
from transformers import pipeline
clf = pipeline("text-classification", model="distilbert-base-uncased-finetuned-sst-2-english")
rows = list(csv.DictReader(open("eval_data.csv", encoding="utf-8")))
tp = fp = fn = tn = 0
for r in rows:
    pred = clf(r["text"], truncation=True)[0]["label"]
    t = r["label"]
    tp += pred == "POSITIVE" and t == "POSITIVE"; fp += pred == "POSITIVE" and t == "NEGATIVE"
    fn += pred == "NEGATIVE" and t == "POSITIVE"; tn += pred == "NEGATIVE" and t == "NEGATIVE"
n = len(rows); p = tp/(tp+fp) if tp+fp else 0; rc = tp/(tp+fn) if tp+fn else 0
f1 = 2*p*rc/(p+rc) if p+rc else 0
print(f"N={n} Accuracy={(tp+tn)/n*100:.1f}% Precision={p:.2f} Recall={rc:.2f} F1={f1:.2f}")
