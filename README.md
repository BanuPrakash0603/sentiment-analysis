# Social Media Sentiment Analysis Framework

A Big Data project for processing social-media text, classifying sentiment, and summarizing public-opinion trends.

## Project status
Starter implementation. The code and workflow are provided; **no model has been trained and no project-specific metrics are claimed yet**.

## Dataset
Recommended primary dataset: [Sentiment140](https://huggingface.co/datasets/stanfordnlp/sentiment140) (1.6M tweets, binary polarity labels).
Independent three-class evaluation: [TweetEval sentiment](https://github.com/cardiffnlp/tweeteval).

Download the CSV from Kaggle or Hugging Face and place it at `data/raw/sentiment140.csv`.
Expected columns in the original Sentiment140 CSV (headerless): `target,ids,date,flag,user,text`.
Some mirrors have named columns. Adjust `--header` as needed.

## Pipeline
1. Ingest tweet CSV.
2. Clean URLs, mentions, whitespace and tokenize text.
3. Use Hadoop Streaming to count positive/negative posts by date.
4. Train TF-IDF + Logistic Regression.
5. Evaluate with accuracy, precision, recall, F1 and confusion matrix.
6. Visualize sentiment distribution and model metrics.

## Setup (Windows)
Install Python 3.10+ and optionally Hadoop/WSL for the distributed stage.

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run locally
For the common headerless Sentiment140 CSV:
```powershell
python src\train_model.py --input data\raw\sentiment140.csv --headerless --text-col text --label-col target
```
The script maps target 0 -> negative and 4 -> positive. It creates a stratified train/test split and saves metrics and plots under `results/`.

If your CSV has named columns, omit `--headerless` and set the matching column names.

## Hadoop Streaming stage
The mapper/reducer scripts aggregate tweet counts by date and polarity. They expect normalized tab-separated records:
`date<TAB>label<TAB>text`
See `scripts\prepare_hadoop_input.py` and `scripts\run_hadoop_streaming.ps1`.
Hadoop Streaming requires a working Hadoop installation and the Streaming JAR.

## Suggested report sections
- Dataset and data quality
- Distributed architecture and MapReduce workflow
- Text preprocessing and TF-IDF features
- Logistic Regression methodology
- Evaluation protocol and measured results
- Sentiment trends and limitations

## Important limitations
Sentiment140 is English-language, historical Twitter data and uses distant-supervision labels. Results may not generalize to current platforms, languages, sarcasm, or neutral sentiment. Do not describe binary Sentiment140 results as a three-class evaluation.
