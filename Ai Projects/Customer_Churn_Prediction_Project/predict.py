import joblib

model=joblib.load('customer_churn_model.pkl')

def predict(data):
    return model.predict(data)
