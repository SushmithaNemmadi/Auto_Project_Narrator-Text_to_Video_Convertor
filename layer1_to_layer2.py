# layer1_to_layer2.py

import joblib
from layer2_semantic import semantic_expansion

# Load trained Layer 1 model & vectorizer
svm_model = joblib.load("svm_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

# New input text
new_project_text = """
This project focuses on image processing and computer graphics.
"""

# Layer 1 prediction
X_new = vectorizer.transform([new_project_text])
predicted_label = svm_model.predict(X_new)[0]

print("🔹 Layer 1 Output:", predicted_label)

# Layer 2 semantic expansion
result = semantic_expansion(predicted_label)

print("\n🔹 Layer 2 Output:")
print("Project Type:", result["project_type"])
print("Modules:", result["modules"])
print("Workflow:", result["workflow"])
print("Architecture:", result["architecture"])