import argparse, os, re, json
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, classification_report, confusion_matrix, ConfusionMatrixDisplay
from sklearn.pipeline import Pipeline
import joblib

def clean_text(s):
    s = str(s).lower()
    s = re.sub(r"https?://\S+|www\.\S+", " URL ", s)
    s = re.sub(r"@\w+", " USER ", s)
    s = re.sub(r"#", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--headerless", action="store_true")
    p.add_argument("--text-col", default="text")
    p.add_argument("--label-col", default="target")
    p.add_argument("--test-size", type=float, default=.2)
    p.add_argument("--sample", type=int, default=0, help="Optional maximum rows for a quick run")
    a=p.parse_args()
    if a.headerless:
        df=pd.read_csv(a.input, header=None, encoding="latin-1",
                       names=["target","ids","date","flag","user","text"])
        text_col,label_col="text","target"
    else:
        df=pd.read_csv(a.input, encoding="utf-8", on_bad_lines="skip")
        text_col,label_col=a.text_col,a.label_col
    df=df[[text_col,label_col]].dropna()
    if a.sample and len(df)>a.sample:
        df=df.sample(a.sample, random_state=42)
    df["text_clean"]=df[text_col].astype(str).map(clean_text)
    # Sentiment140 original polarity values: 0 negative, 2 neutral, 4 positive.
    mapping={0:"negative",2:"neutral",4:"positive","0":"negative","2":"neutral","4":"positive"}
    df["label"]=df[label_col].map(mapping).fillna(df[label_col].astype(str))
    X_train,X_test,y_train,y_test=train_test_split(
        df["text_clean"],df["label"],test_size=a.test_size,random_state=42,stratify=df["label"])
    model=Pipeline([
        ("tfidf",TfidfVectorizer(max_features=200000,ngram_range=(1,2),min_df=2,sublinear_tf=True)),
        ("clf",LogisticRegression(max_iter=1000,class_weight="balanced",n_jobs=None))
    ])
    model.fit(X_train,y_train)
    pred=model.predict(X_test)
    precision,recall,f1,_=precision_recall_fscore_support(y_test,pred,average="weighted",zero_division=0)
    metrics={"rows_used":int(len(df)),"train_rows":int(len(X_train)),"test_rows":int(len(X_test)),
             "accuracy":float(accuracy_score(y_test,pred)),"weighted_precision":float(precision),
             "weighted_recall":float(recall),"weighted_f1":float(f1),
             "labels":sorted(df["label"].unique().tolist())}
    os.makedirs("results",exist_ok=True); os.makedirs("models",exist_ok=True)
    with open("results/metrics.json","w") as f: json.dump(metrics,f,indent=2)
    with open("results/classification_report.txt","w") as f: f.write(classification_report(y_test,pred,zero_division=0))
    joblib.dump(model,"models/tfidf_logreg.joblib")
    disp=ConfusionMatrixDisplay(confusion_matrix(y_test,pred,labels=model.classes_),display_labels=model.classes_)
    disp.plot(xticks_rotation=30); plt.tight_layout(); plt.savefig("results/confusion_matrix.png",dpi=180); plt.close()
    pd.Series(pred).value_counts().rename_axis("sentiment").reset_index(name="count").to_csv("results/predicted_sentiment_counts.csv",index=False)
    print(json.dumps(metrics,indent=2))
if __name__=="__main__": main()
