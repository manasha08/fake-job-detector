from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

def build_pipeline():

    vectorizer = TfidfVectorizer(
        max_features=5000,
        ngram_range=(1, 2),
        sublinear_tf=True
    )

    model = LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    )

    return Pipeline([
        ("tfidf", vectorizer),
        ("clf", model)
    ])