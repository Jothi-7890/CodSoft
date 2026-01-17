# ============================
# Movie Genre Classification
# TF-IDF + Logistic Regression
# ============================

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# 1. Load Dataset
# Replace 'movies.csv' with your dataset file name
df = pd.read_csv("movies.csv")

# 2. Check columns
print(df.columns)

# 3. Select features and target
# Replace 'plot' and 'genre' with your column names
X = df["plot"]
y = df["genre"]

# 4. Split data into train and test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 5. Convert text to TF-IDF features
tfidf = TfidfVectorizer(stop_words="english", max_features=5000)
X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

# 6. Train Logistic Regression Model
model = LogisticRegression(max_iter=500)
model.fit(X_train_tfidf, y_train)

# 7. Predict
y_pred = model.predict(X_test_tfidf)

# 8. Evaluation
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# 9. Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
print("\nConfusion Matrix:\n", cm)
