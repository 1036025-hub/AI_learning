import joblib
from sklearn.ensemble import RandomForestClassifier

model=RandomForestClassifier()
# train model here
joblib.dump(model,'customer_churn_model.pkl')
