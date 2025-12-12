import joblib

model = joblib.load("model.pkl")

try:
    print("FEATURE ORDER:", model.feature_names_in_)
except:
    print("Model does not store feature names. It was trained on a numpy array only.")
