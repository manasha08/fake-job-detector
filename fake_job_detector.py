from src.model import FakeJobDetector

# Small dataset
DATASET = [
    {"text": "Software Engineer needed with Python and SQL experience. Salary 10 LPA.", "label": "REAL"},
    {"text": "Work from home earn 5000 daily no experience needed contact on whatsapp", "label": "FAKE"},
    {"text": "Data Analyst role, must know Excel and Power BI, full time job", "label": "REAL"},
    {"text": "Urgent hiring earn 2000 per day no interview instant joining", "label": "FAKE"},
     {"text": "Software Engineer Python job salary 10 LPA", "label": "REAL"},
    {"text": "Data analyst role SQL Excel job", "label": "REAL"},
    {"text": "Marketing manager full time job company benefits", "label": "REAL"},
    {"text": "Work from home earn money daily no experience whatsapp", "label": "FAKE"},
    {"text": "Earn 5000 per day urgent hiring no interview", "label": "FAKE"},
    {"text": "Send bank details earn money quickly online job", "label": "FAKE"},
]

def main():

    detector = FakeJobDetector()

    texts = [d["text"] for d in DATASET]
    labels = [d["label"] for d in DATASET]

    print("Training model...")
    acc = detector.train(texts, labels)
    print("Model Accuracy:", acc)

    while True:
        text = input("\nEnter job description (or 'exit'): ")

        if text.lower() == "exit":
            break

        result = detector.predict(text)
        print("Prediction:", result)

if __name__ == "__main__":
    main()