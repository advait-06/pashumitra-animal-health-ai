import joblib

# Load model
model = joblib.load("disease_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")


def predict_disease(symptoms):

    symptoms_vector = vectorizer.transform([symptoms])

    prediction = model.predict(symptoms_vector)

    return prediction[0]