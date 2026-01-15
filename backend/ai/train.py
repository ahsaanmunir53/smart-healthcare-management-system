import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib
import os

# Simple synthetic dataset for demonstration
# features: age, fever(0/1), cough(0/1), shortness_of_breath(0/1), lab_marker
np.random.seed(0)
N = 1000
age = np.random.randint(1, 100, N)
fever = np.random.binomial(1, 0.3, N)
cough = np.random.binomial(1, 0.4, N)
short_breath = np.random.binomial(1, 0.1, N)
lab_marker = np.random.normal(loc=0.0, scale=1.0, size=N)

X = np.vstack([age, fever, cough, short_breath, lab_marker]).T
# target: 1 if likely condition present (synthetic rule)
y = ((age > 60) & (fever == 1)) | (short_breath == 1) & (lab_marker > 0)
y = y.astype(int)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

preds = model.predict(X_test)
acc = accuracy_score(y_test, preds)
print(f"Trained model accuracy: {acc:.3f}")

os.makedirs(os.path.dirname(__file__) or '.', exist_ok=True)
model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
joblib.dump(model, model_path)
print(f"Saved model to {model_path}")
