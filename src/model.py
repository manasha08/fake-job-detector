import pickle
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

from src.preprocessing import TextPreprocessor
from src.pipeline import build_pipeline

class FakeJobDetector:

    def __init__(self):
        self.preprocessor = TextPreprocessor()
        self.pipeline = build_pipeline()
        self.is_trained = False

    def train(self, texts, labels):

        cleaned = [self.preprocessor.clean(t) for t in texts]

        X_train, X_test, y_train, y_test = train_test_split(
            cleaned, labels, test_size=0.5, random_state=42
        )

        self.pipeline.fit(X_train, y_train)

        preds = self.pipeline.predict(X_test)
        acc = accuracy_score(y_test, preds)

        self.is_trained = True
        return acc

    def predict(self, text):

        if not self.is_trained:
            raise Exception("Model not trained")

        cleaned = self.preprocessor.clean(text)
        pred = self.pipeline.predict([cleaned])[0]
        return pred

    def save(self):
        pickle.dump(self.pipeline, open("model.pkl", "wb"))

    def load(self):
        self.pipeline = pickle.load(open("model.pkl", "rb"))
        self.is_trained = True