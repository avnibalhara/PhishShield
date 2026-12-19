
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, accuracy_score


# 1. Load dataset

data = pd.read_csv(
    "data/SMSSpamCollection",
    sep="\t",
    header=None,
    names=["label", "message"],
    encoding="latin-1"
)


# 2. Convert labels into numbers

data["label"] = data["label"].map({
    "ham": 0,
    "spam": 1
})


# 3. Separate messages and labels

X = data["message"]
y = data["label"]


# 4. Split dataset

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# 5. Create machine learning pipeline

model = Pipeline([

    ("tfidf", TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )),

    ("classifier", LogisticRegression(
        max_iter=1000
    ))

])


# 6. Train model

model.fit(X_train, y_train)


# 7. Test model

predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions
)

print("Model Accuracy:", accuracy)

print("\nClassification Report:")

print(classification_report(
    y_test,
    predictions,
    target_names=["Legitimate", "Spam"]
))


# 8. Save trained model

joblib.dump(
    model,
    "models/phishshield_model.pkl"
)

print("\nModel saved successfully!")

