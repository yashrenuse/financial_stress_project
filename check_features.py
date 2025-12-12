import joblib

model = joblib.load("model.pkl")

try:
    print("\n======= FEATURE ORDER INSIDE MODEL =======\n")
    print(model.feature_names_in_)
except Exception as e:
    print("\nModel does NOT store feature names. Error:\n")
    print(e)
