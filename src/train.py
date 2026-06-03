import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score

df = pd.read_csv(
    "data/twitter_sentiment.csv",
    encoding="latin-1",
    header=None
)

df = df[[0, 5]]
df.columns = ["sentiment", "tweet"]

df["sentiment"] = df["sentiment"].replace({
    0: "Negative",
    4: "Positive"
})

X = df["tweet"]
y = df["sentiment"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print(f"Accuracy: {accuracy:.4f}")

with open("model/sentiment_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model saved!")