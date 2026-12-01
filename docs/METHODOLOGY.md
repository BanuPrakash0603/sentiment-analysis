# Methodology

1. Ingest source CSV.
2. Clean URLs, mentions and whitespace; retain negation and emoji where possible.
3. Use Hadoop Streaming to aggregate daily counts by sentiment.
4. Fit TF-IDF (unigrams + bigrams) and Logistic Regression.
5. Evaluate using a stratified holdout split with accuracy, weighted precision, weighted recall, weighted F1 and confusion matrix.
6. For a three-class benchmark, evaluate separately on TweetEval sentiment's provided splits.

Do not compare metrics from different datasets/splits as if they were a controlled model comparison. Sentiment140 labels are distant-supervision labels and contain noise. A random split may leak near-duplicate language patterns; for a stronger study, consider time-based or dataset-separated evaluation.
