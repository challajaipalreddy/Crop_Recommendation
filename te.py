import joblib

model = joblib.load('model.pkl')
print("Scikit-learn version used to create the model:", model.get_params(deep=False))
