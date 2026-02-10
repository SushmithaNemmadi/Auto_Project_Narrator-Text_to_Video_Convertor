import os
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report

# -----------------------------------
# 1. LOAD DATASET
# -----------------------------------
import os

dataset_path = "text_dataset/text_dataset"

texts = []
labels = []

for file in os.listdir(dataset_path):
    if file.endswith(".txt"):
        label = file.replace(".txt", "")  # class name from file
        file_path = os.path.join(dataset_path, file)

        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                line = line.strip()
                if line:  # ignore empty lines
                    texts.append(line)
                    labels.append(label)

print("✅ Total documents:", len(texts))
print("✅ Total classes:", len(set(labels)))

# -----------------------------------
# 2. FEATURE EXTRACTION (TF-IDF)
# -----------------------------------
vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=20000,
    ngram_range=(1, 2),
    min_df=3
)

X = vectorizer.fit_transform(texts)
y = labels

print("✅ TF-IDF matrix shape:", X.shape)

# -----------------------------------
# 3. TRAIN–TEST SPLIT
# -----------------------------------
# -----------------------------------
# 3. TRAIN–TEST SPLIT (FIXED)
# -----------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training samples:", X_train.shape[0])
print("Testing samples:", X_test.shape[0])


# -----------------------------------
# 4. TRAIN LINEAR SVM
# -----------------------------------
svm_model = LinearSVC(
    C=1.0,
    max_iter=3000
)

print("🚀 Training Linear SVM (this may take time)...")
svm_model.fit(X_train, y_train)

# -----------------------------------
# 5. EVALUATION
# -----------------------------------
y_pred = svm_model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print("\n✅ Linear SVM Accuracy:", accuracy)

print("\n📊 Classification Report:\n")
print(classification_report(y_test, y_pred))

# -----------------------------------
# 6. SAVE MODEL FOR LAYER 2
# -----------------------------------
joblib.dump(svm_model, "svm_model.pkl")
joblib.dump(vectorizer, "tfidf_vectorizer.pkl")

print("\n💾 Model and vectorizer saved successfully")